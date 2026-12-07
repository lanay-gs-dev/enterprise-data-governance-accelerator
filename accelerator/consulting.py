"""Consulting assessments, prioritization, feasibility, roadmap and transparent value math."""
import pandas as pd
from accelerator.catalog import completeness
from accelerator.quality import evaluate
from accelerator.mdm import candidates
from accelerator.store import ROOT
from accelerator.models import Discovery,Assessment,ValueAssumptions

WORK=[
 ('G01','Strategy','Approve customer-domain scope and decision rights',3,1,'CDO sponsor',30,''),
 ('G02','Operating model','Assign owner/stewards and review cadence',3,2,'Domain Owner',30,'G01'),
 ('G03','Metadata','Profile and curate critical customer metadata',4,3,'Data Steward',60,'G02'),
 ('G04','Data quality','Deploy rule suite and issue-review workflow',4,3,'Platform engineer',60,'G02'),
 ('G05','MDM','Validate matches and approve golden-record pilot',4,4,'Domain Owner',90,'G03,G04'),
 ('G06','Adoption','Run catalog champions and discovery-time study',3,2,'Change lead',90,'G03'),
 ('G07','AI readiness','Evaluate metadata-only AI drafts with steward review',3,2,'AI engineer',90,'G03')]

def roadmap(discovery,assessment):
    d=Discovery.model_validate(discovery);a=Assessment.model_validate(assessment);rows=[]
    for ident,cap,title,value,effort,owner,day,deps in WORK:
        gap=max(0,a.targets[cap]-a.scores[cap]);rows.append({'id':ident,'capability':cap,'deliverable':title,'gap':gap,'priority':round(value*(1+gap)/effort,2),'effort_person_weeks':effort,'owner':owner,'day':day,'dependencies':deps,'milestone':'Scoped and accountable' if day==30 else 'Operational pilot' if day==60 else 'Measured handover','status':'proposed'})
    return sorted(rows,key=lambda r:(r['day'],-r['priority'],r['id']))

def business_case(value):
    a=ValueAssumptions.model_validate(value)
    minutes=max(0,a.current_minutes-a.target_minutes)
    annual_hours=a.analysts*a.searches_per_week*48*minutes/60*a.adoption_fraction*a.realization_fraction
    gross=annual_hours*a.hourly_cost;net=gross-a.annual_operating_cost
    return {'annual_hours_capacity':round(annual_hours,2),'annual_gross_capacity_value':round(gross,2),'annual_net_capacity_value':round(net,2),'year_one_net_value':round(net-a.implementation_cost,2),'roi_percent':round(100*(net-a.implementation_cost)/a.implementation_cost,2) if a.implementation_cost else None,'payback_years':round(a.implementation_cost/net,2) if net>0 else None,'cash_savings_claimed':False,'basis':'Illustrative capacity value, not realized cash savings. 48 working weeks; no double-counted quality or compliance benefits.'}

def feasibility(discovery,assessment,value):
    d=Discovery.model_validate(discovery);a=Assessment.model_validate(assessment);v=ValueAssumptions.model_validate(value)
    weeks=sum(r['effort_person_weeks'] for r in roadmap(discovery,assessment));capacity=d.available_fte*12;case=business_case(value)
    return [{'dimension':'Technical','status':'Local pilot demonstrated; enterprise integration unvalidated','evidence':'CSV/SQLite prototype and compatible metadata exports; no tenant connectivity'},
            {'dimension':'Operational','status':'Feasible within modeled capacity' if weeks<=capacity and a.readiness>=3 else 'Conditional: capacity/readiness intervention required','evidence':f'{weeks} proposed person-weeks vs {capacity:g} available over 12 weeks; readiness {a.readiness}/5'},
            {'dimension':'Financial','status':'Conditional pilot: validate benefits' if v.implementation_cost<=d.budget else 'Budget gap','evidence':f'Implementation assumption ${v.implementation_cost:,.0f} vs budget ${d.budget:,.0f}; year-one modeled net ${case["year_one_net_value"]:,.0f}'},
            {'dimension':'Risk/dependency','status':'Gate expansion on evidence','evidence':'Source access, steward capacity, tenant privileges, matching false positives, adoption and benefit realization require validation'}]

def recommendations(discovery,assessment):
    rows=roadmap(discovery,assessment)
    return [{'recommendation':r['deliverable'],'priority':r['priority'],'evidence':f'{r["capability"]} maturity {assessment["scores"][r["capability"]]}/5 vs target {assessment["targets"][r["capability"]]}/5; effort {r["effort_person_weeks"]} person-weeks','mode':'deterministic rules; not LLM-generated','success_criterion':'Signed-off deliverable plus KPI measurement','id':r['id']} for r in sorted(rows,key=lambda x:-x['priority'])]

def technology_matrix():
    # Scenario-fit judgments, not vendor benchmark or license quotations.
    return [
      {'platform':'Atlan','pilot_fit':'Primary evaluation candidate','strength_to_validate':'Snowflake context, metadata curation, ownership, glossary and lineage workflows','tradeoff':'Validate tenant schemas, stewardship flow, integration permissions and commercial quote','integration_here':'Atlan-shaped JSON export only; tenant mapping required'},
      {'platform':'Alation','pilot_fit':'Alternative candidate','strength_to_validate':'Discovery, stewardship and data dictionary API workflows','tradeoff':'Validate source coverage, usage signals and implementation effort','integration_here':'Neutral metamodel crosswalk; no live connector'},
      {'platform':'Collibra','pilot_fit':'Alternative candidate','strength_to_validate':'Governance operating model, asset relationships and responsibilities','tradeoff':'Assess configuration complexity and stewardship capacity','integration_here':'Neutral metamodel crosswalk; no Import API execution'},
      {'platform':'Microsoft Purview','pilot_fit':'Existing-estate/transition evaluation only','strength_to_validate':'Existing Data Map/Atlas structures and Microsoft ecosystem context','tradeoff':'Microsoft docs reviewed 2026-12-07 announce data-governance retirement/transition toward Fabric; validate lifecycle before selection','integration_here':'Legacy metamodel crosswalk only; no live connector'}]

def raci():
    return [{'activity':task,'Accountable':acc,'Responsible':resp,'Consulted':cons,'Informed':'CDO sponsor / consumers'} for task,acc,resp,cons in [
      ('Scope and funding','CDO sponsor','Consultant','Finance partner'),('Approve glossary and classifications','Domain Owner','Data Steward','Privacy lead'),('Quality correction','Domain Owner','Data Steward / engineer','Source owner'),('Approve entity merge','Domain Owner','MDM steward','Privacy lead'),('Snowflake architecture','Platform owner','Platform engineer','Security lead'),('Benefit verification','Business sponsor','Finance partner','Change lead')]]

def metrics(store):
    raw=pd.DataFrame(store.get('raw'));current=store.frame(effective=True);catalog=store.get('catalog')
    baseline_catalog=__import__('accelerator.catalog',fromlist=['seed_catalog']).seed_catalog(raw)
    usage=pd.read_csv(ROOT/'data/catalog_usage.csv');eligible=usage[usage.eligible==1]
    approved=len(store.get('goldens'));baseline_pairs=sum(not p['conflict'] and p['score']>=.85 for p in candidates(raw))
    return {'metadata_completeness':completeness(catalog),'baseline_metadata':completeness(baseline_catalog),'quality_score':evaluate(current)['score'],'baseline_quality':evaluate(raw)['score'],'stewardship_coverage':round(100*sum(bool(c['owner'] and c['steward']) for c in catalog)/len(catalog),2),'baseline_stewardship':round(100*sum(bool(c['owner'] and c['steward']) for c in baseline_catalog)/len(baseline_catalog),2),'catalog_adoption':round(100*eligible.active_30d.sum()/len(eligible),2) if len(eligible) else 0.,'discovery_minutes':round(float(eligible.search_minutes.mean()),2) if len(eligible) else None,'raw_records':len(raw),'current_records':len(current),'approved_merges':approved,'eligible_baseline_pairs':baseline_pairs,'duplicate_record_reduction_pct':round(100*(len(raw)-len(current))/len(raw),2) if len(raw) else 0.,'match_resolution_pct':round(100*approved/baseline_pairs,2) if baseline_pairs else 0.,'evidence':'Calculated from synthetic CSV, approved local changes and synthetic usage observations; not production outcomes'}
