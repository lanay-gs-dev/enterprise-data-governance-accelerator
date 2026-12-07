# Recorded validation

Validated source commit: `e76fa87e6c1c221ac41f980ea14b47c869493037`.

[Passing GitHub Actions run](https://github.com/lanay-gs-dev/enterprise-data-governance-accelerator/actions/runs/47873839061)

## Results

- **29 automated tests passed**, with no skipped tests in the recorded run.
- Actual Streamlit runtime checks exercised **all eleven navigation pages** and an interactive draft → proposal → different-role approval workflow.
- Domain tests cover input validation, baseline metrics, registered quality rules, preserved raw source evidence, classification/CDE policies, stale/independent approvals, duplicate suppression, rejected changes, MDM conflict gates, survivorship, field provenance, duplicate-member prevention, audit tampering, financial edge cases and sixteen-document ZIP export.
- LLM tests validate metadata-only request envelopes, structured output and classification downgrade rejection using a **mocked** Ollama response. No live generative quality score is claimed.
- A real headless Chrome session rendered and captured the Executive Dashboard, metadata editor, MDM candidate/golden preview and Value Realization pages.
- Screenshots were visually inspected. A first MDM capture exposed a loading placeholder; the capture now waits for actual matching evidence before saving.
- All source Python files parse locally. Package/runtime validation ran remotely because the local execution environment cannot install the required packages or bind local application ports.

The runner used Ubuntu 24.04 and Python 3.12. Tests are a finite development suite, not a guarantee of production correctness, security or model performance. Dependencies use bounded ranges; a resolved production lock and current CVE scan remain future deployment work.

## Reproduced scripted pilot

The example consulting artifacts are real generator outputs from the passing run. Scripted approvals are explicitly **simulated**, not independent human sign-off.

| Metric | Before | After | Interpretation |
| --- | --- | --- | --- |
| Metadata completeness | 55.56% | 69.84% | Required cells populated through three approved metadata drafts |
| Quality row-rule pass score | 91.67% | 98.18% | Reviewed email/income overlays; one invalid DOB remains; current population changes after merge |
| Owner + steward coverage | 33.33% | 55.56% | Both roles populated on five of nine columns |
| Source/effective rows | 12 / 12 | 12 / 11 | Raw source retained; one redundant row consolidated in the effective view |
| Approved merge groups | 0 | 1 | One of three eligible baseline pairs reviewed in the scripted pilot |
| Source-row reduction | 0% | 8.33% | One redundant row / twelve original rows; not 100% duplicate reduction |
| Catalog adoption | 30% | 30% | Fixed synthetic usage observations; no fabricated adoption gain |
| Mean discovery time | 30 minutes | 30 minutes | Fixed synthetic observation; target improvement remains an assumption |

Default financial assumptions yield 360 annual capacity hours, $27,000 gross modeled capacity value, $15,000 annual net value after operating cost, and **−$75,000 year-one net value** after implementation cost. These are scenario calculations, not realized cash savings. Simple payback is six years if the assumptions hold.

## Reproduce

```bash
pip install -e '.[dev]'
pytest -q
python -m scripts.demo --db runtime/new-demo.sqlite --output consulting_deliverables
```

Optional browser capture uses an already installed Chrome (`channel='chrome'`):

```bash
python -m scripts.capture_screenshots
```

CI checks the preinstalled browser version; it does not provision cloud infrastructure or use a hosted LLM. Original source repositories were preserved throughout this standalone build.
