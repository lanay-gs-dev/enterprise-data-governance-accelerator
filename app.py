"""Interactive consulting engagement. Run: streamlit run app.py"""
import json,os
from pathlib import Path
import pandas as pd
import streamlit as st
from accelerator.store import Store
from accelerator.models import Discovery,Assessment,ValueAssumptions,CAPABILITIES,MetadataDraft
from accelerator.catalog import profile,completeness,atlan_export,safe_csv,lineage_dot,lineage_mapping
from accelerator.quality import evaluate
from accelerator.mdm import candidates,golden_record
from accelerator.consulting import metrics,recommendations,roadmap,raci,technology_matrix,feasibility,business_case
from accelerator.deliverables import build_deliverables,zip_deliverables
from accelerator.llm import provider

NAV=['Executive Dashboard','Client Discovery','Current-State Assessment','Future-State Design','Gap and Feasibility Analysis','Data Catalog and Metadata','Data Quality','Master Data Management','AI Governance Recommendations','Implementation Roadmap','Value Realization']
st.set_page_config(page_title='Enterprise Governance Accelerator',page_icon='◈',layout='wide')
st.markdown('''<style>.stApp{background:#f5f7fb}h1,h2,h3{color:#143b4c}section[data-testid="stSidebar"]{background:#e8f0f3}div[data-testid="stMetric"]{background:white;border:1px solid #dce5eb;border-radius:12px;padding:18px}div.stButton>button[kind="primary"]{background:#157a78;border-color:#157a78}div[data-testid="stCaptionContainer"]{color:#506774}</style>''',unsafe_allow_html=True)
store=Store(os.environ.get('ACCELERATOR_DB','runtime/engagement.sqlite'))
with st.sidebar:
    st.markdown('### ◈ Governance Accelerator')
    st.caption('ATLAS HARBOR FINANCIAL · FICTIONAL')
    page=st.radio('Engagement workspace',NAV)
    st.divider()
    role=st.selectbox('Demo role',['Consultant','Data Steward','Domain Owner'])
    mode=st.selectbox('Drafting provider',['Deterministic','Local Ollama'])
    model=st.text_input('Local model','llama3.2') if mode=='Local Ollama' else 'llama3.2'
    st.caption('Role selector simulates duties; no authenticated identity. No paid services or API keys.')
    st.caption(f'Revision {store.get("revision")} · Audit chain '+('valid' if store.audit_valid() else 'FAILED'))
d=store.get('discovery');a=store.get('assessment');v=store.get('value');m=metrics(store)
st.caption('INDEPENDENT PORTFOLIO PROJECT · NOT A PHDATA PRODUCT OR CLIENT ENGAGEMENT')
st.title(page)
st.caption('Business-led governance, working technical evidence and measurable pilot decisions. Synthetic data only.')

def notify(fn):
    try:fn();st.success('Saved. The change and audit event are persisted.');st.rerun()
    except Exception as exc:st.error(str(exc))

def review_inbox():
    with st.expander('Human review inbox and audit trail',expanded=False):
        st.caption('Changes do not apply until approved. Changing engagement state invalidates older pending proposals; reject and recreate stale drafts.')
        pending=[p for p in store.proposals() if p['status']=='pending']
        if not pending:st.info('No pending proposals. Create one above as Consultant, then switch demo role to review.')
        for p in pending:
            st.markdown(f'**{p["kind"].title()} · {p["target"]}** — proposed by {p["proposer"]} at revision {p["revision"]}')
            st.json(p['payload'],expanded=False)
            reason=st.text_input('Review rationale',key='reason_'+p['id'])
            c1,c2=st.columns(2)
            if c1.button('Approve change',key='approve_'+p['id']):notify(lambda:store.decide(p['id'],role,True,reason))
            if c2.button('Reject change',key='reject_'+p['id']):notify(lambda:store.decide(p['id'],role,False,reason))
        st.dataframe(pd.DataFrame(store.audit()),use_container_width=True,hide_index=True)
        st.caption('Hash-linked local audit detects simple tampering. A database administrator could rewrite the chain; this is not an immutable audit service.')

if page=='Executive Dashboard':
    st.markdown('### From fragmented data to a governed customer pilot')
    st.info('Atlas Harbor Financial is migrating toward Snowflake with conflicting definitions, limited stewardship capacity and fragmented CRM/core customer records. Start with a focused domain pilot, prove technical controls, then validate adoption and value before scaling.')
    cols=st.columns(4)
    for col,label,key in zip(cols,['Metadata complete','Data quality checks passed','Ownership + stewardship','Catalog adoption'],['metadata_completeness','quality_score','stewardship_coverage','catalog_adoption']):col.metric(label,f'{m[key]:.1f}%')
    l,r=st.columns([1.4,1])
    with l:
        st.subheader('Eight-stage engagement')
        st.dataframe(pd.DataFrame([{'Stage':i+1,'Outcome':x} for i,x in enumerate(['Aligned scope and value hypotheses','Current-state evidence','Future-state operating model','Gaps, feasibility and viability','Prioritized recommendations','Technical demonstrations and approvals','30/60/90-day implementation plan','KPI review and continuous improvement'])]),hide_index=True,use_container_width=True)
    with r:
        st.subheader('Pilot decision gates')
        st.write('1. Confirm scope, sponsor and source permissions.\n2. Assign decision rights and steward time.\n3. Validate rules and match evidence.\n4. Approve changes independently.\n5. Recalculate metrics and challenge the business case.')
        st.metric('Approved golden-record groups',m['approved_merges'])
        st.caption('All metrics above are calculated from synthetic records and local approvals. Catalog usage is a fixed synthetic observation, not live telemetry.')
    st.subheader('Consulting deliverable pack')
    st.download_button('Download 16 consulting deliverables',zip_deliverables(store),'atlas-governance-deliverables.zip','application/zip')
    docs=build_deliverables(store);selected=st.selectbox('Preview deliverable',list(docs));st.markdown(docs[selected])

elif page=='Client Discovery':
    with st.form('discovery'):
        client=st.text_input('Fictional client',d['client']);priority=st.text_input('Primary business priority',d['priority'])
        objectives=st.text_area('Business objectives (one per line)','\n'.join(d['objectives']))
        scope=st.text_area('Engagement scope and exclusions',d['scope']);constraints=st.text_area('Constraints and impediments',d['constraints'])
        sponsor=st.text_input('Executive sponsor role',d['sponsor']);stakeholders=st.text_area('Stakeholder roles (one per line)','\n'.join(d['stakeholders']))
        l,r=st.columns(2);budget=l.number_input('Pilot budget assumption (USD)',min_value=1.,value=float(d['budget']));fte=r.number_input('Available delivery FTE',min_value=.1,max_value=100.,value=float(d['available_fte']))
        if st.form_submit_button('Save discovery',type='primary'):
            notify(lambda:store.save_config('discovery',Discovery(client=client,priority=priority,objectives=[s.strip() for s in objectives.splitlines() if s.strip()],scope=scope,constraints=constraints,sponsor=sponsor,stakeholders=[s.strip() for s in stakeholders.splitlines() if s.strip()],budget=budget,available_fte=fte).model_dump(),role))
    st.subheader('Discovery prompts')
    st.write('Which business decisions are delayed? What definitions conflict? Who has final decision rights? Which systems are authoritative? What evidence proves a quality issue? What could stop implementation? Who will use the catalog and how will time saved be measured?')

elif page=='Current-State Assessment':
    st.caption('Maturity/readiness inputs are self-assessed judgments. Technical baselines below are calculated separately.')
    with st.form('assessment'):
        scores={cap:st.slider(cap,1,5,int(a['scores'][cap]),key='score_'+cap) for cap in CAPABILITIES}
        readiness=st.slider('Organizational readiness',1,5,int(a['readiness']))
        if st.form_submit_button('Save current-state assessment',type='primary'):notify(lambda:store.save_config('assessment',{**a,'scores':scores,'readiness':readiness},role))
    st.dataframe(pd.DataFrame([{'System':'CRM','Current':'Synthetic CSV, inconsistent contact fields','Target':'Snowflake staging, cataloged data product'},{'System':'Core banking','Current':'Synthetic CSV, conflicting customer attributes','Target':'Authorized ingestion, mastered customer mappings'},{'System':'Catalog','Current':'Incomplete local inventory, low synthetic adoption','Target':'Atlan evaluation with steward workflows'},{'System':'Governance','Current':'Unclear decision rights and constrained capacity','Target':'Federated domain ownership'}]),hide_index=True,use_container_width=True)
    st.json({k:val for k,val in m.items() if k.startswith('baseline')})

elif page=='Future-State Design':
    st.subheader('Federated customer-domain governance')
    st.write('A small central team defines standards and enables delivery. Domain owners decide business meaning and merge disputes; stewards curate and triage; engineers implement controls. Council escalation resolves cross-domain and funding conflicts.')
    with st.form('targets'):
        targets={cap:st.slider('Target '+cap,1,5,int(a['targets'][cap]),key='target_'+cap) for cap in CAPABILITIES}
        met=st.number_input('Metadata target (%)',0.,100.,float(a['target_metadata']));dq=st.number_input('Quality target (%)',0.,100.,float(a['target_quality']));own=st.number_input('Stewardship target (%)',0.,100.,float(a['target_stewardship']));adopt=st.number_input('Adoption target (%)',0.,100.,float(a['target_adoption']))
        if st.form_submit_button('Save target state',type='primary'):notify(lambda:store.save_config('assessment',{**a,'targets':targets,'target_metadata':met,'target_quality':dq,'target_stewardship':own,'target_adoption':adopt},role))
    st.graphviz_chart(lineage_dot())
    st.caption('Solid edges illustrate authored local source-to-target mappings; dashed Snowflake migration is a proposed architecture, not a deployed integration.')
    st.dataframe(pd.DataFrame(raci()),hide_index=True,use_container_width=True)

elif page=='Gap and Feasibility Analysis':
    st.dataframe(pd.DataFrame([{'Capability':c,'Current':a['scores'][c],'Target':a['targets'][c],'Gap':max(0,a['targets'][c]-a['scores'][c])} for c in CAPABILITIES]),hide_index=True,use_container_width=True)
    st.subheader('Can we deliver it, operate it and justify it?')
    st.dataframe(pd.DataFrame(feasibility(d,a,v)),hide_index=True,use_container_width=True)
    st.warning('Do not confuse technical feasibility, operational feasibility and financial viability. A technically working pilot may not justify a full platform investment.')
    st.subheader('Alternative solution evaluation')
    st.dataframe(pd.DataFrame(technology_matrix()),hide_index=True,use_container_width=True)
    st.caption('Scenario-fit judgments and diligence questions; no fabricated license prices, universal rankings or vendor benchmarks. See docs/integrations.md for source references and Microsoft lifecycle caveat.')

elif page=='Data Catalog and Metadata':
    catalog=store.get('catalog');profiles=profile(store.frame());st.metric('Required-field completeness',f'{completeness(catalog)}%')
    st.dataframe(pd.DataFrame(catalog),hide_index=True,use_container_width=True)
    st.subheader('Automated profiling and explainable classification')
    st.dataframe(pd.DataFrame(profiles),hide_index=True,use_container_width=True)
    name=st.selectbox('Column to enrich',[c['name'] for c in catalog]);prof=next(p for p in profiles if p['column']==name)
    if st.button('Generate metadata draft',type='primary'):
        try:
            engine=provider(mode,model);st.session_state['metadata_draft']={'column':name,'provider':engine.name,'payload':engine.draft(name,prof)}
        except Exception as exc:st.error('Draft generation failed: '+str(exc))
    draft=st.session_state.get('metadata_draft')
    if draft and draft['column']==name:
        st.caption(draft['provider'])
        with st.form('metadata_review_draft'):
            content=draft['payload']
            description=st.text_area('Draft business definition',content['description'])
            term=st.text_input('Business glossary term',content['glossary_term'])
            owner=st.text_input('Accountable data owner',content['owner'])
            steward=st.text_input('Assigned data steward',content['steward'])
            levels=['Internal','Confidential','Restricted']
            classification=st.selectbox('Proposed classification',levels,index=levels.index(content['classification']))
            critical=st.checkbox('Critical data element candidate',value=content['critical'])
            rationale=st.text_area('Draft rationale / business evidence',content['rationale'])
            if st.form_submit_button('Submit metadata for approval'):
                notify(lambda:store.propose('metadata',name,MetadataDraft(description=description,glossary_term=term,owner=owner,steward=steward,classification=classification,critical=critical,rationale=rationale).model_dump(),role))
    st.download_button('Export Atlan-shaped JSON (not live integration)',json.dumps(atlan_export(catalog),indent=2),'atlan-compatible-metadata.json','application/json')
    st.download_button('Export neutral data dictionary CSV',safe_csv(pd.DataFrame(catalog)),'data-dictionary.csv','text/csv')
    st.subheader('Source-to-target lineage')
    st.graphviz_chart(lineage_dot());st.dataframe(pd.DataFrame(lineage_mapping()),hide_index=True,use_container_width=True)
    review_inbox()

elif page=='Data Quality':
    current=evaluate(store.frame(effective=True));l,r=st.columns(2);l.metric('Current rule-pass score',f'{current["score"]}%');r.metric('Failed row-rule checks',current['failed'])
    st.caption(f'{current["checks"]} total checks over {m["current_records"]} current records. Missing required values fail. This measures completeness/uniqueness/validity, not proven accuracy.')
    st.dataframe(pd.DataFrame(current['issues']),hide_index=True,use_container_width=True)
    st.dataframe(pd.DataFrame(current['rules']),hide_index=True,use_container_width=True)
    st.subheader('Propose a correction against source evidence')
    record=st.selectbox('Source record',store.frame().record_id.tolist());field=st.selectbox('Correctable field',['email','annual_income'])
    value=st.text_input('Proposed synthetic value',value='avery.stone@example.test' if field=='email' else '0')
    st.caption('Source records remain preserved. Approved corrections are overlays; golden records are snapshots. Correct a member before merging it. Synthetic .test emails only.')
    if st.button('Submit quality correction',type='primary'):notify(lambda:store.propose('quality',record,{'field':field,'value':value},role))
    review_inbox()

elif page=='Master Data Management':
    pairs=candidates(store.frame());st.subheader('Explainable duplicate candidates')
    st.dataframe(pd.DataFrame(pairs),hide_index=True,use_container_width=True)
    st.caption('Heuristic score is not match probability. Conflicting valid DOB blocks merging even when email/phone agree. Pairwise matching is capped at 2,000 records.')
    eligible=[p for p in pairs if p['score']>=.85 and not p['conflict'] and not {p['left'],p['right']} & {x for g in store.get('goldens') for x in g['members']}]
    if eligible:
        pair=st.selectbox('Candidate pair',[p['left']+' + '+p['right'] for p in eligible]);members=pair.split(' + ')
        st.json(golden_record(store.frame(),members))
        if st.button('Submit golden-record merge',type='primary'):notify(lambda:store.propose('merge',pair,{'members':members},role))
    st.subheader('Approved golden records and field provenance')
    st.json(store.get('goldens'))
    review_inbox()

elif page=='AI Governance Recommendations':
    st.info('Recommendations below are deterministic, calculated from maturity gaps, business value weights and effort. They are not LLM-generated. Actual optional LLM drafting is available in Data Catalog and Metadata.')
    st.dataframe(pd.DataFrame(recommendations(d,a)),hide_index=True,use_container_width=True)
    st.subheader('AI delivery safeguards')
    st.write('Metadata-only prompts; validated structured responses; no classification downgrade; independent review before persistence; audit receipts; no production tool execution. Dictionary drafts remain available without a model, subscription or API key.')
    st.subheader('Technology diligence')
    st.dataframe(pd.DataFrame(technology_matrix()),hide_index=True,use_container_width=True)

elif page=='Implementation Roadmap':
    plan=roadmap(d,a);st.dataframe(pd.DataFrame(plan),hide_index=True,use_container_width=True)
    st.bar_chart(pd.DataFrame(plan).groupby('day')['effort_person_weeks'].sum())
    st.caption('Illustrative person-week estimates. Dependencies are prerequisites, not guarantees that all work fits the proposed dates. Validate team availability and sequencing with client leads.')
    st.subheader('Adoption and change management')
    st.write('Recruit champions → curate a narrow customer glossary → train on real discovery tasks → office hours → measure eligible active users and time-to-find → review friction and iterate.')
    st.dataframe(pd.DataFrame(raci()),hide_index=True,use_container_width=True)
    st.download_button('Export prioritized backlog CSV',safe_csv(pd.DataFrame(plan)),'implementation-backlog.csv','text/csv')

elif page=='Value Realization':
    st.subheader('Calculated evidence vs illustrative targets')
    st.dataframe(pd.DataFrame([{'Metric':'Metadata completeness (%)','Baseline':m['baseline_metadata'],'Current':m['metadata_completeness'],'Target':a['target_metadata']},{'Metric':'Rule-pass score (%)','Baseline':m['baseline_quality'],'Current':m['quality_score'],'Target':a['target_quality']},{'Metric':'Ownership + stewardship (%)','Baseline':m['baseline_stewardship'],'Current':m['stewardship_coverage'],'Target':a['target_stewardship']},{'Metric':'Catalog adoption (%)','Baseline':m['catalog_adoption'],'Current':m['catalog_adoption'],'Target':a['target_adoption']}]),hide_index=True,use_container_width=True)
    st.caption('Adoption and discovery-time observations are a fixed synthetic sample. Approving metadata does not manufacture adoption gains. Quality denominators change after mastering; inspect the check counts.')
    l,r,s=st.columns(3);l.metric('Approved duplicate rows consolidated',m['raw_records']-m['current_records']);r.metric('Source-row reduction',f'{m["duplicate_record_reduction_pct"]}%');s.metric('Synthetic mean discovery time',f'{m["discovery_minutes"]} min')
    with st.form('value'):
        st.subheader('Business-case assumptions (not measured savings)')
        updated={}
        for key,val in v.items():
            maximum=1. if key.endswith('fraction') else 10000000.
            updated[key]=st.number_input(key.replace('_',' ').title(),min_value=0.,max_value=maximum,value=float(val),key='value_'+key)
        if st.form_submit_button('Recalculate business case',type='primary'):notify(lambda:store.save_config('value',updated,role))
    case=business_case(v);st.json(case)
    if case['year_one_net_value']<0:st.warning('Modeled year-one value is negative. Narrow the pilot, validate outcomes and compare a lighter operating model before enterprise investment.')
    st.caption(case['basis'])
    st.download_button('Download current consulting deliverables',zip_deliverables(store),'atlas-governance-deliverables.zip','application/zip')
