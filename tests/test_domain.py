import io,json,sqlite3,zipfile
from unittest.mock import patch
import pandas as pd
import pytest
from pydantic import ValidationError
from accelerator.store import Store,ROOT
from accelerator.models import Discovery,Assessment,ValueAssumptions,MetadataDraft
from accelerator.catalog import profile,deterministic_draft,completeness,atlan_export,safe_csv
from accelerator.quality import evaluate,correction
from accelerator.mdm import candidates,golden_record
from accelerator.consulting import metrics,business_case,roadmap,recommendations,feasibility
from accelerator.deliverables import build_deliverables,zip_deliverables
from accelerator.llm import provider,OllamaProvider

@pytest.fixture
def store(tmp_path):return Store(tmp_path/'engagement.sqlite')
def draft(store,col='email'):
    return deterministic_draft(col,next(p for p in profile(store.frame()) if p['column']==col))

def test_seed_baseline_and_persistence(store):
    assert len(store.frame())==12
    assert len(store.get('catalog'))==9
    assert Store(store.path).get('discovery')['client'].startswith('Atlas')
    assert store.audit_valid()

def test_metrics_are_calculated_not_targets(store):
    m=metrics(store)
    assert m['catalog_adoption']==30
    assert m['discovery_minutes']==30
    assert m['raw_records']==12 and m['approved_merges']==0
    assert m['metadata_completeness']<90
    assert m['quality_score']<100

def test_quality_denominator_and_failures(store):
    report=evaluate(store.frame())
    assert report['checks']==60
    assert report['failed']==5
    assert report['score']==91.67
    assert {x['record_id'] for x in report['issues']}=={'R002','R009','R010','R011'}

def test_classifier_and_critical_elements(store):
    rows={r['column']:r for r in profile(store.frame())}
    assert rows['dob']['classification']=='Restricted'
    assert rows['email']['classification']=='Confidential'
    assert rows['annual_income']['critical_candidate']

def test_metadata_requires_independent_approval(store):
    before=completeness(store.get('catalog'))
    pid=store.propose('metadata','email',draft(store))
    assert completeness(store.get('catalog'))==before
    with pytest.raises(ValueError):store.decide(pid,'Consultant',True,'review')
    store.decide(pid,'Data Steward',True,'Confirmed customer contact definition and ownership')
    assert completeness(store.get('catalog'))>before
    assert next(c for c in store.get('catalog') if c['name']=='email')['status']=='approved'
    assert store.audit_valid()

def test_proposals_idempotent(store):
    one=store.propose('metadata','email',draft(store))
    assert store.propose('metadata','email',draft(store))==one
    assert len(store.proposals())==1

def test_stale_approval_atomic(store):
    pid=store.propose('metadata','email',draft(store))
    store.save_config('discovery',{**store.get('discovery'),'budget':110000})
    before=store.get('catalog');audit=len(store.audit())
    with pytest.raises(ValueError,match='Stale'):store.decide(pid,'Data Steward',True,'review')
    assert store.get('catalog')==before and len(store.audit())==audit
    assert store.proposals()[0]['status']=='pending'

def test_reject_does_not_change_metrics(store):
    before=metrics(store);pid=store.propose('metadata','email',draft(store))
    store.decide(pid,'Data Steward',False,'Insufficient business context')
    assert metrics(store)==before

def test_quality_correction_overlay_and_raw_preserved(store):
    before=evaluate(store.frame())['failed'];raw=store.get('raw')
    pid=store.propose('quality','R002',{'field':'email','value':'avery.stone@example.test'})
    store.decide(pid,'Data Steward',True,'Confirmed normalized contact against synthetic source evidence')
    assert evaluate(store.frame())['failed']==before-1
    assert store.get('raw')==raw
    assert store.audit_valid()

@pytest.mark.parametrize('field,value',[('email','actual@gmail.com'),('email','bad'),('annual_income','-1'),('annual_income','nan'),('annual_income','inf'),('dob','1990-01-01')])
def test_unsafe_corrections_rejected(store,field,value):
    with pytest.raises(ValueError):correction(store.frame(),'R001',field,value)

def test_matching_conflict_and_score(store):
    pairs=candidates(store.frame())
    conflict=next(p for p in pairs if p['left']=='R005' and p['right']=='R006')
    assert conflict['conflict'] and 'blocked' in conflict['recommendation']
    eligible=[p for p in pairs if not p['conflict'] and p['score']>=.85]
    assert len(eligible)==3
    with pytest.raises(ValueError):golden_record(store.frame(),['R005','R006'])

def test_survivorship_is_field_level_and_traceable(store):
    g=golden_record(store.frame(),['R001','R002'])
    assert g['golden']['annual_income']=='82000'
    assert g['golden']['email']=='avery.stone@example.test'
    assert g['provenance']['annual_income']['source']=='CORE'
    assert g['provenance']['email']['source']=='CRM'
    assert g['members']==['R001','R002']

def test_merge_review_and_no_double_use(store):
    pid=store.propose('merge','R001 + R002',{'members':['R001','R002']})
    with pytest.raises(ValueError):store.decide(pid,'Data Steward',True,'review')
    store.decide(pid,'Domain Owner',True,'Verified matching evidence and source precedence')
    assert len(store.frame())==12 and len(store.frame(effective=True))==11
    assert metrics(store)['duplicate_record_reduction_pct']==8.33
    with pytest.raises(ValueError):store.propose('merge','again',{'members':['R001','R002']})
    assert store.audit_valid()

def test_self_approval_and_double_decision_rejected(store):
    pid=store.propose('metadata','email',draft(store),'Data Steward')
    with pytest.raises(ValueError):store.decide(pid,'Data Steward',True,'self')
    other=store.propose('quality','R009',{'field':'email','value':'casey.reed@example.test'})
    store.decide(other,'Data Steward',False,'reject')
    with pytest.raises(ValueError):store.decide(other,'Data Steward',True,'review')

def test_audit_detects_tamper(store):
    with sqlite3.connect(store.path) as db:db.execute("UPDATE audit SET actor='Tampered' WHERE seq=1")
    assert not store.audit_valid()

def test_model_validation(store):
    with pytest.raises(ValidationError):Discovery(budget=-1)
    with pytest.raises(ValidationError):Assessment(scores={'Metadata':3})
    with pytest.raises(ValidationError):ValueAssumptions(adoption_fraction=2)
    with pytest.raises(ValueError):store.save_config('raw',{})

def test_business_case_transparent_negative_and_zero_denominators():
    case=business_case(ValueAssumptions().model_dump())
    assert case['annual_hours_capacity']==360
    assert case['annual_gross_capacity_value']==27000
    assert case['year_one_net_value']==-75000
    assert case['payback_years']==6
    assert not case['cash_savings_claimed']
    assert business_case(ValueAssumptions(implementation_cost=0).model_dump())['roi_percent'] is None
    assert business_case(ValueAssumptions(analysts=0).model_dump())['payback_years'] is None

def test_roadmap_dependencies_raci_and_feasibility(store):
    plan=roadmap(store.get('discovery'),store.get('assessment'))
    ids={r['id'] for r in plan}
    assert {r['day'] for r in plan}=={30,60,90}
    for r in plan:assert set(filter(None,r['dependencies'].split(','))).issubset(ids)
    assert len(feasibility(store.get('discovery'),store.get('assessment'),store.get('value')))==4
    assert recommendations(store.get('discovery'),store.get('assessment'))[0]['mode'].startswith('deterministic')

def test_deliverable_pack_and_export(store):
    docs=build_deliverables(store)
    assert len(docs)==16
    assert all('Synthetic data only' in text for text in docs.values())
    with zipfile.ZipFile(io.BytesIO(zip_deliverables(store))) as z:assert len(z.namelist())==16
    export=atlan_export(store.get('catalog'))
    assert export['mode']=='compatible_export_not_live_integration'
    assert len(export['assets'])==9
    for asset in export['assets']:assert asset['attributes']['qualifiedName'].startswith(asset['attributes']['tableQualifiedName']+'/')
    assert "'=2+2" in safe_csv(pd.DataFrame([{'description':'=2+2'}]))

def test_provider_boundary_and_no_raw_values(store):
    profile_row=next(p for p in profile(store.frame()) if p['column']=='email')
    data=draft(store)
    class Response:
        def __enter__(self):return self
        def __exit__(self,*a):pass
        def read(self,n):return json.dumps({'response':json.dumps(data)}).encode()
    with patch('urllib.request.urlopen',return_value=Response()) as call:
        result=OllamaProvider().draft('email',profile_row)
        prompt=call.call_args[0][0].data.decode()
        assert 'avery.stone' not in prompt and '82000' not in prompt
        assert result['classification']=='Confidential'
    assert provider().name.startswith('Deterministic')
    with pytest.raises(ValueError):provider('Paid vendor')

def test_model_cannot_downgrade_or_inject_schema(store):
    profile_row=next(p for p in profile(store.frame()) if p['column']=='dob')
    invalid={**deterministic_draft('dob',profile_row),'classification':'Internal'}
    class Response:
        def __enter__(self):return self
        def __exit__(self,*a):pass
        def read(self,n):return json.dumps({'response':json.dumps(invalid)}).encode()
    with patch('urllib.request.urlopen',return_value=Response()),pytest.raises(ValueError,match='downgrade'):OllamaProvider().draft('dob',profile_row)

def test_policy_floor_and_post_master_correction_blocked(store):
    with pytest.raises(ValueError,match='policy floor'):store.propose('metadata','email',{**draft(store),'classification':'Internal'})
    pid=store.propose('merge','pair',{'members':['R001','R002']})
    store.decide(pid,'Domain Owner',True,'Verified synthetic evidence')
    with pytest.raises(ValueError,match='Already mastered'):store.propose('quality','R001',{'field':'email','value':'new@example.test'})
