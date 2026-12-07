"""Repeatable synthetic walkthrough. Review decisions are SIMULATED by this script."""
import argparse,json
from pathlib import Path
from accelerator.store import Store
from accelerator.catalog import profile,deterministic_draft
from accelerator.consulting import metrics
from accelerator.deliverables import build_deliverables
p=argparse.ArgumentParser();p.add_argument('--db',default='runtime/scripted-demo.sqlite');p.add_argument('--output',default='consulting_deliverables');args=p.parse_args()
s=Store(args.db);before=metrics(s)
if s.get('revision')==0:
    for col in ('email','dob','annual_income'):
        pr=next(r for r in profile(s.frame()) if r['column']==col)
        pid=s.propose('metadata',col,deterministic_draft(col,pr));s.decide(pid,'Data Steward',True,'SIMULATED demo review: verified synthetic dictionary and policy')
    for rid,email in [('R002','avery.stone@example.test'),('R009','casey.reed@example.test'),('R010','devon.lane@example.test')]:
        pid=s.propose('quality',rid,{'field':'email','value':email});s.decide(pid,'Data Steward',True,'SIMULATED demo review: synthetic contact evidence')
    pid=s.propose('quality','R009',{'field':'annual_income','value':'71000'});s.decide(pid,'Data Steward',True,'SIMULATED correction from fictional verified source; amount is not inferred')
    pid=s.propose('merge','R001 + R002',{'members':['R001','R002']});s.decide(pid,'Domain Owner',True,'SIMULATED demo review: checked identity evidence and survivorship')
output=Path(args.output);output.mkdir(parents=True,exist_ok=True)
for name,content in build_deliverables(s).items():(output/name).write_text(content)
result={'review_mode':'script-simulated; not a real independent human approval','before':before,'after':metrics(s),'audit_valid':s.audit_valid()}
(output/'demo-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
