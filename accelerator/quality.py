"""Executable, registered Python rules: no free-form SQL or code execution."""
import re
from datetime import date
import pandas as pd
AS_OF=date(2026,12,7)
EMAIL=re.compile(r'^[^\s@]+@[^\s@]+\.[^\s@]+$')

def valid_email(value):return bool(EMAIL.fullmatch(str(value)))
def valid_date(value):
    try:return date(1900,1,1)<=date.fromisoformat(str(value))<=AS_OF
    except (ValueError,TypeError):return False

def valid_income(value):
    try:return pd.notna(float(value)) and float(value)>=0 and float(value)!=float('inf')
    except (ValueError,TypeError):return False

def evaluate(df):
    checks=[]
    key_counts=df.assign(_key=df['source'].astype(str)+'|'+df['source_customer_id'].astype(str))['_key'].value_counts()
    for row in df.to_dict('records'):
        tests=[('customer_id_present','Completeness',bool(str(row['source_customer_id']).strip()),'Source customer identifier is mandatory'),
               ('source_key_unique','Uniqueness',key_counts[str(row['source'])+'|'+str(row['source_customer_id'])]==1,'Source + customer identifier must be unique'),
               ('email_format','Validity',valid_email(row['email']),'Email must be nonempty and match the registered format'),
               ('dob_valid','Validity',valid_date(row['dob']),'DOB must be an ISO date between 1900 and the fixed assessment date'),
               ('income_nonnegative','Validity',valid_income(row['annual_income']),'Income must be finite and nonnegative; this does not prove accuracy')]
        for rule,dimension,passed,reason in tests:
            checks.append({'record_id':row['record_id'],'rule':rule,'dimension':dimension,'passed':bool(passed),'reason':reason,'severity':'High' if rule in ('dob_valid','source_key_unique') else 'Medium'})
    total=len(checks);failed=sum(not c['passed'] for c in checks)
    return {'score':round(100*(total-failed)/total,2) if total else 0.,'checks':total,'failed':failed,'issues':[c for c in checks if not c['passed']],'rules':pd.DataFrame(checks).groupby('rule')['passed'].agg(['sum','count']).reset_index().to_dict('records') if checks else []}

def correction(df,record_id,field,value):
    if record_id not in set(df.record_id):raise ValueError('Unknown source record')
    if field not in ('email','annual_income'):raise ValueError('Only registered contact/income corrections are allowed')
    if field=='email' and (not valid_email(value) or not str(value).endswith('.test')):raise ValueError('Use a valid synthetic .test email')
    if field=='annual_income' and not valid_income(value):raise ValueError('Income must be finite and nonnegative')
    return {'record_id':record_id,'field':field,'value':str(value)}
