# Generated consulting deliverables

The numbered documents are genuine outputs from `scripts/demo.py`, captured from a passing GitHub Actions execution. They represent revision 8 of a **scripted synthetic pilot**, with explicitly simulated reviewer decisions. They are examples, not a real consulting engagement or client sign-off.

The application can generate a fresh sixteen-document ZIP from the current interactive assessment. Changes to scope, maturity, targets, approved metadata, quality corrections, golden records and financial assumptions are reflected in the next generated pack.

Reproduce with a new disposable demo database:

```bash
python -m scripts.demo --db runtime/my-scripted-demo.sqlite --output consulting_deliverables
```

Do not point that command at your interactive engagement database when you want to preserve its state. Scripted demo changes apply only to a fresh revision-0 database. Re-running with the same completed demo database does not duplicate approvals.

`demo-results.json` records synthetic before/after metrics. Adoption remains 30% because no new usage observations were collected. The modeled business case remains negative in year one under default assumptions; no financial benefits are claimed as realized.
