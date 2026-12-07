"""Metadata inventory, explainable classification and portable export structures."""
import re
import pandas as pd
from accelerator.models import MetadataDraft

CONNECTION='default/snowflake/portfolio'
TABLE_QN=CONNECTION+'/ATLAS/RAW/CUSTOMER'
SENSITIVE={'email':'Confidential','phone':'Confidential','dob':'Restricted','annual_income':'Restricted','full_name':'Confidential','source_customer_id':'Confidential'}
TERMS={
 'record_id':('Source Record Identifier','Immutable identifier of a source row, not a mastered customer identifier.'),
 'source_customer_id':('Source Customer Identifier','Identifier assigned by the originating application; unique within that source.'),
 'full_name':('Customer Name','Customer name captured by the source; authoritative legal-name verification is outside this demo.'),
 'email':('Customer Email','Contact address used for synthetic customer communication; format validity does not prove ownership.'),
 'phone':('Customer Phone','Synthetic customer contact number; normalization does not validate consent or ownership.'),
 'dob':('Date of Birth','Birth date supplied by the source, used with other evidence for entity resolution.'),
 'annual_income':('Annual Income','Annual income amount recorded by the source in assumed USD; verification is outside scope.'),
 'source':('Source System','Originating application code used for traceability and survivorship priority.'),
 'updated_at':('Source Update Date','Date the source record was most recently updated; freshness is not proof of accuracy.')}
REQUIRED=['description','owner','steward','classification','glossary_term','data_type','qualified_name']

def seed_catalog(df):
    rows=[]
    for i,name in enumerate(df.columns):
        rows.append({'name':name,'qualified_name':TABLE_QN+'/'+name.upper(),'data_type':str(df[name].dtype),
                     'description':TERMS.get(name,(name,''))[1] if i%3==0 else '',
                     'owner':'Customer domain owner' if i%2==0 else '',
                     'steward':'Customer data steward' if i%4==0 else '',
                     'classification':SENSITIVE.get(name,'Internal') if i%3==0 else '',
                     'glossary_term':TERMS.get(name,(name,''))[0] if i%3==0 else '',
                     'critical':name in ('source_customer_id','email','dob','annual_income'),'status':'baseline'} )
    return rows

def completeness(catalog):
    if not catalog:return 0.0
    return round(100*sum(bool(str(c.get(field,'')).strip()) for c in catalog for field in REQUIRED)/(len(catalog)*len(REQUIRED)),2)

def profile(df):
    result=[]
    for name in df:
        s=df[name].fillna('').astype(str)
        name_match=SENSITIVE.get(name)
        patterns=[]
        if s.str.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$').any():patterns.append('email-like value pattern')
        if s.str.match(r'^\d{3}-\d{2}-\d{4}$').any():patterns.append('SSN-shaped value pattern (not identity validation)')
        level='Restricted' if any('SSN' in p for p in patterns) else name_match or ('Confidential' if patterns else 'Internal')
        result.append({'column':name,'inferred_type':str(df[name].dtype),'null_count':int(s.str.strip().eq('').sum()),'distinct_count':int(s.nunique()),'classification':level,'evidence':'; '.join(([f'name policy: {name_match}'] if name_match else [])+patterns) or 'default internal; steward confirmation required','critical_candidate':name in ('source_customer_id','email','dob','annual_income')})
    return result

def deterministic_draft(column,profile_row):
    term,definition=TERMS.get(column,(column.replace('_',' ').title(),'Business attribute requiring steward confirmation.'))
    return MetadataDraft(description=definition,glossary_term=term,classification=profile_row['classification'],critical=profile_row['critical_candidate'],rationale='Deterministic term dictionary and classification policy; '+profile_row['evidence']).model_dump()

def safe_csv(df):
    """Neutralize spreadsheet formulas in user-editable metadata exports."""
    out=df.copy()
    for col in out:
        out[col]=out[col].map(lambda v: "'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')) else v)
    return out.to_csv(index=False)

def atlan_export(catalog):
    """Atlan-shaped metadata export, not a live connector or certified import package."""
    return {'mode':'compatible_export_not_live_integration','connectionQualifiedName':CONNECTION,'requires_tenant_mapping':True,
            'assets':[{'typeName':'Column','attributes':{'name':c['name'],'qualifiedName':c['qualified_name'],'connectionQualifiedName':CONNECTION,'tableQualifiedName':TABLE_QN,'connectorName':'snowflake','dataType':c['data_type'],'description':c['description'],'ownerUsers':[c['owner']] if c['owner'] else []},
                       'portfolioGovernance':{'steward':c['steward'],'classification':c['classification'],'glossaryTerm':c['glossary_term'],'critical':c['critical'],'approvalStatus':c['status']}} for c in catalog]}

def lineage_dot():
    return '''digraph governance {
      rankdir=LR; node [shape=box,style="rounded,filled",fillcolor="#E8F3F1",fontname="Arial"];
      crm [label="CRM customer CSV"]; core [label="Core banking CSV"];
      stage [label="Validated staging\ncontact normalization"];
      master [label="Approved golden records\nfield provenance"];
      report [label="Customer reporting mart\nSnowflake target (design)"];
      crm -> stage [label="record_id, email, dob"];
      core -> stage [label="record_id, income, dob"];
      stage -> master [label="approved corrections + matches"];
      master -> report [style=dashed,label="proposed migration"];
    }'''

def lineage_mapping():
    return [{'source':f'{source}.{field}','target':f'ATLAS.CURATED.CUSTOMER.{field.upper()}','transformation':'approved normalization/survivorship' if field in ('email','phone','full_name','annual_income','dob') else 'traceable mapping','evidence':'authored synthetic mapping; not query-derived Snowflake lineage'} for source in ('CRM','CORE') for field in ('source_customer_id','full_name','email','phone','dob','annual_income')]
