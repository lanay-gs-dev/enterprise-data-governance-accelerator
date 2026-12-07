"""SQLite unit of work: validated changes, optimistic revision and hash-chain audit."""
import hashlib
import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime,timezone
from pathlib import Path
from uuid import uuid4
import pandas as pd
from accelerator.models import Discovery,Assessment,ValueAssumptions,MetadataDraft
from accelerator.catalog import seed_catalog,profile
from accelerator.quality import correction
from accelerator.mdm import golden_record
ROOT=Path(__file__).resolve().parents[1]
ROLES={'Consultant':'propose','Data Steward':'metadata_quality','Domain Owner':'merge'}

def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True)
class Store:
    def __init__(self,path='runtime/engagement.sqlite'):
        self.path=str(path);Path(path).parent.mkdir(parents=True,exist_ok=True)
        with self.connect() as db:
            db.executescript('''CREATE TABLE IF NOT EXISTS state(key TEXT PRIMARY KEY,value TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS proposals(id TEXT PRIMARY KEY,kind TEXT NOT NULL,target TEXT NOT NULL,payload TEXT NOT NULL,proposer TEXT NOT NULL,status TEXT NOT NULL,revision INTEGER NOT NULL);
            CREATE TABLE IF NOT EXISTS audit(seq INTEGER PRIMARY KEY AUTOINCREMENT,event TEXT NOT NULL,actor TEXT NOT NULL,created TEXT NOT NULL,payload TEXT NOT NULL,previous_hash TEXT NOT NULL,hash TEXT NOT NULL);''')
            if not db.execute("SELECT 1 FROM state WHERE key='revision'").fetchone():
                raw=pd.read_csv(ROOT/'data/customers.csv',dtype=str,keep_default_na=False).to_dict('records')
                for k,v in {'revision':0,'raw':raw,'catalog':seed_catalog(pd.DataFrame(raw)),'overrides':[],'goldens':[],'discovery':Discovery().model_dump(),'assessment':Assessment().model_dump(),'value':ValueAssumptions().model_dump()}.items():self._put(db,k,v)
                self._audit(db,'initialize','System',{'scenario':'synthetic Atlas Harbor Financial','records':len(raw)})
    @contextmanager
    def connect(self):
        db=sqlite3.connect(self.path,timeout=10)
        try:
            with db:yield db
        finally:db.close()
    def _get(self,db,key):
        row=db.execute('SELECT value FROM state WHERE key=?',(key,)).fetchone()
        if row is None:raise ValueError('Unknown state key')
        return json.loads(row[0])
    def _put(self,db,key,value):db.execute('INSERT OR REPLACE INTO state VALUES (?,?)',(key,canonical(value)))
    def get(self,key):
        with self.connect() as db:return self._get(db,key)
    def _audit(self,db,event,actor,payload):
        previous=db.execute('SELECT hash FROM audit ORDER BY seq DESC LIMIT 1').fetchone()
        previous=previous[0] if previous else 'GENESIS';created=datetime.now(timezone.utc).isoformat();text=canonical(payload)
        digest=hashlib.sha256(canonical([event,actor,created,text,previous]).encode()).hexdigest()
        db.execute('INSERT INTO audit(event,actor,created,payload,previous_hash,hash) VALUES (?,?,?,?,?,?)',(event,actor,created,text,previous,digest))
    def save_config(self,key,value,actor='Consultant'):
        cls={'discovery':Discovery,'assessment':Assessment,'value':ValueAssumptions}.get(key)
        if not cls:raise ValueError('Unsupported config')
        validated=cls.model_validate(value).model_dump()
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE');self._put(db,key,validated);self._put(db,'revision',self._get(db,'revision')+1)
            self._audit(db,'save_'+key,actor,{'config':validated})
    def _frame(self,db,effective=False):
        rows=self._get(db,'raw');overrides=self._get(db,'overrides')
        by_id={r['record_id']:r for r in rows}
        for change in overrides:by_id[change['record_id']][change['field']]=change['value']
        if effective:
            for group in self._get(db,'goldens'):
                for member in group['members']:by_id.pop(member,None)
                by_id[group['golden']['record_id']]=group['golden']
        return pd.DataFrame(list(by_id.values()))
    def frame(self,effective=False):
        with self.connect() as db:return self._frame(db,effective)
    def propose(self,kind,target,payload,proposer='Consultant'):
        if proposer not in ROLES:raise ValueError('Unknown demo role')
        if kind not in ('metadata','quality','merge'):raise ValueError('Unknown change kind')
        if len(canonical(payload))>20000:raise ValueError('Proposal too large')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if kind=='metadata':
                if target not in {c['name'] for c in self._get(db,'catalog')}:raise ValueError('Unknown column')
                payload=self._validate_metadata(db,target,payload)
            if kind=='quality':payload=self._validate_correction(db,target,payload)
            if kind=='merge':
                self._validate_merge(db,payload['members']);payload={'members':sorted(payload['members'])}
            rev=self._get(db,'revision')
            existing=db.execute("SELECT id FROM proposals WHERE kind=? AND target=? AND payload=? AND status='pending' AND revision=?",(kind,target,canonical(payload),rev)).fetchone()
            if existing:return existing[0]
            pid=str(uuid4());db.execute('INSERT INTO proposals VALUES (?,?,?,?,?,?,?)',(pid,kind,target,canonical(payload),proposer,'pending',rev))
            self._audit(db,'proposal_created',proposer,{'id':pid,'kind':kind,'target':target,'revision':rev})
            return pid
    def _validate_metadata(self,db,target,payload):
        data=MetadataDraft.model_validate(payload).model_dump()
        evidence=next((p for p in profile(self._frame(db)) if p['column']==target),None)
        if evidence is None:raise ValueError('Unknown column')
        ranks={'Internal':0,'Confidential':1,'Restricted':2}
        if ranks[data['classification']]<ranks[evidence['classification']]:raise ValueError('Classification below observed policy floor')
        if evidence['critical_candidate'] and not data['critical']:raise ValueError('Critical data element policy requires exception review, not supported here')
        return data
    def _validate_correction(self,db,target,payload):
        if target in {m for g in self._get(db,'goldens') for m in g['members']}:
            raise ValueError('Already mastered: correct source evidence before merging; re-master workflow is not implemented')
        return correction(self._frame(db),target,payload['field'],payload['value'])
    def _validate_merge(self,db,members):
        used={m for g in self._get(db,'goldens') for m in g['members']}
        if used & set(members):raise ValueError('Source record already belongs to an approved golden record')
        return golden_record(self._frame(db),members)
    def decide(self,pid,reviewer,approve,reason):
        if reviewer not in ('Data Steward','Domain Owner') or not reason.strip():raise ValueError('Reviewer role and rationale required')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row=db.execute('SELECT kind,target,payload,proposer,status,revision FROM proposals WHERE id=?',(pid,)).fetchone()
            if not row or row[4]!='pending':raise ValueError('Proposal is no longer pending')
            kind,target,raw,proposer,_,revision=row;payload=json.loads(raw)
            if proposer==reviewer:raise ValueError('Proposer cannot approve own change')
            if kind=='merge' and reviewer!='Domain Owner':raise ValueError('Merge requires the Domain Owner')
            if kind!='merge' and reviewer!='Data Steward':raise ValueError('Metadata/quality requires Data Steward')
            if approve:
                if revision!=self._get(db,'revision'):raise ValueError('Stale proposal: refresh and propose again')
                if kind=='metadata':
                    validated=self._validate_metadata(db,target,payload);catalog=self._get(db,'catalog')
                    for col in catalog:
                        if col['name']==target:col.update(validated,status='approved')
                    self._put(db,'catalog',catalog)
                elif kind=='quality':
                    validated=self._validate_correction(db,target,payload)
                    self._put(db,'overrides',self._get(db,'overrides')+[validated])
                else:self._put(db,'goldens',self._get(db,'goldens')+[self._validate_merge(db,payload['members'])])
                self._put(db,'revision',revision+1)
            db.execute('UPDATE proposals SET status=? WHERE id=?',('approved' if approve else 'rejected',pid))
            self._audit(db,'proposal_approved' if approve else 'proposal_rejected',reviewer,{'id':pid,'kind':kind,'reason':reason,'revision':revision})
    def proposals(self):
        with self.connect() as db:
            db.row_factory=sqlite3.Row
            return [{**dict(r),'payload':json.loads(r['payload'])} for r in db.execute('SELECT * FROM proposals ORDER BY rowid DESC')]
    def audit(self):
        with self.connect() as db:
            db.row_factory=sqlite3.Row;return [dict(r) for r in db.execute('SELECT * FROM audit ORDER BY seq')]
    def audit_valid(self):
        previous='GENESIS'
        for row in self.audit():
            expected=hashlib.sha256(canonical([row['event'],row['actor'],row['created'],row['payload'],previous]).encode()).hexdigest()
            if row['previous_hash']!=previous or row['hash']!=expected:return False
            previous=row['hash']
        return True
