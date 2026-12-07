"""Explainable pair matching and deterministic survivorship, not an MDM product."""
import re
from difflib import SequenceMatcher
from accelerator.quality import valid_email,valid_date,valid_income
FIELDS=['full_name','email','phone','dob','annual_income']

def norm(value):return re.sub(r'\s+',' ',str(value).strip().lower())
def phone(value):return re.sub(r'\D','',str(value))

def candidates(df):
    if len(df)>2000:raise ValueError('Demo matching limited to 2,000 records; production needs blocking/indexing')
    rows=df.to_dict('records');pairs=[]
    for i,a in enumerate(rows):
        for b in rows[i+1:]:
            if a['source']==b['source']:continue
            email=bool(norm(a['email'])) and norm(a['email'])==norm(b['email'])
            same_phone=len(phone(a['phone']))==10 and phone(a['phone'])==phone(b['phone'])
            dob=valid_date(a['dob']) and a['dob']==b['dob']
            conflict=valid_date(a['dob']) and valid_date(b['dob']) and a['dob']!=b['dob']
            name=SequenceMatcher(None,norm(a['full_name']),norm(b['full_name'])).ratio()
            score=min(1.,(.6 if email else .45 if same_phone else 0)+(.25 if dob else 0)+.15*name)
            if score>=.65:
                pairs.append({'left':a['record_id'],'right':b['record_id'],'score':round(score,3),'email_match':email,'phone_match':same_phone,'dob_match':dob,'name_similarity':round(name,3),'conflict':bool(conflict),'recommendation':'blocked: DOB conflict' if conflict else 'steward review' if score>=.85 else 'investigate; insufficient merge evidence'})
    return sorted(pairs,key=lambda p:(-p['score'],p['left'],p['right']))

def golden_record(df,ids):
    if len(ids)!=2 or len(set(ids))!=2:raise ValueError('Exactly two distinct records required for the demo')
    matches=[p for p in candidates(df) if {p['left'],p['right']}==set(ids)]
    if not matches or matches[0]['conflict'] or matches[0]['score']<.85:raise ValueError('Pair fails merge safety gate')
    records=df[df.record_id.isin(ids)].to_dict('records')
    golden={'record_id':'GOLD-'+ '-'.join(sorted(ids)),'source':'MASTER','source_customer_id':'GOLD-'+ '-'.join(sorted(ids)),'updated_at':max(r['updated_at'] for r in records)}
    provenance={}
    for field in FIELDS:
        preferred='CRM' if field in ('email','phone') else 'CORE'
        valid=lambda v: valid_email(str(v).strip()) if field=='email' else valid_date(v) if field=='dob' else valid_income(v) if field=='annual_income' else bool(str(v).strip())
        available=[r for r in records if valid(r[field])]
        available.sort(key=lambda r:(r['source']==preferred,r['updated_at'],r['record_id']),reverse=True)
        if available:
            winner=available[0];value=str(winner[field]).strip()
            golden[field]=value.lower() if field=='email' else phone(value) if field=='phone' else value
            provenance[field]={'record_id':winner['record_id'],'source':winner['source'],'rule':f'valid nonempty value; prefer {preferred}, then latest update, then stable record ID'}
        else:golden[field]='';provenance[field]={'record_id':None,'rule':'no valid evidence; leave missing'}
    return {'members':sorted(ids),'golden':golden,'provenance':provenance,'matching_evidence':matches[0]}
