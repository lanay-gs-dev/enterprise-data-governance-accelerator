# AI-Enabled Enterprise Data Governance Consulting Accelerator

Independent portfolio project using a fictional financial-services client and synthetic data. **Not a phData product, endorsement or client engagement.**

A working Streamlit application connects consulting discovery and maturity assessment to metadata enrichment, executable quality rules, reviewed MDM golden records, a 30/60/90-day roadmap and transparent value measurement.

## Start locally — no subscriptions or API keys

```bash
git clone https://github.com/lanay-gs-dev/enterprise-data-governance-accelerator.git
cd enterprise-data-governance-accelerator
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
streamlit run app.py --server.address 127.0.0.1
```

Open the local URL printed by Streamlit. Default mode uses deterministic policy and terminology rules, not an LLM. Optional local Ollama inference is available after installing Ollama and obtaining a model separately. No hosted model, Snowflake account or catalog license is required.

## First walkthrough

1. Review the Executive Dashboard and Client Discovery scope.
2. Adjust maturity and target inputs; inspect gaps, capacity and financial viability.
3. In Data Catalog, generate an email metadata draft and submit it as Consultant.
4. Switch demo role to Data Steward, enter a review rationale and approve the change.
5. Propose a source-backed email correction for R002, then independently approve it.
6. In MDM, inspect the blocked DOB conflict, propose R001 + R002, then approve as Domain Owner.
7. Review field provenance, recalculated KPIs and download the 16-document consulting pack.

The role selector simulates responsibilities; it is not authenticated access control. Proposals require a different reviewer role and current data revision. Raw source records are retained. Changes persist in `runtime/engagement.sqlite`.

## Technical scope

Implemented: eleven navigation areas, validated assessment inputs, automated CSV profiling, catalog inventory, explainable sensitive-column classification/CDE candidates, glossary drafts, quality-rule execution, reviewed correction overlays, scored cross-source matching, blocked conflicting DOBs, field-level survivorship, ownership/stewardship approvals, local hash-linked audit, authored lineage visualization, prioritized backlog/RACI, KPI calculations, business-case sensitivity and dynamically generated deliverables.

Compatible exports: Atlan-shaped JSON and neutral dictionary/backlog CSV. These are not tenant-tested imports or live integrations. Snowflake migration/lineage architecture is proposed. Alation, Collibra and Purview interoperability is documented as mapping guidance.

Actual optional LLM: interchangeable local Ollama metadata drafting with Pydantic response validation and classification-downgrade rejection. Deterministic recommendations are explicitly labeled. Live LLM quality is not implied by mocked adapter tests.

## Validate and generate sample deliverables

```bash
pytest -q
python -m scripts.demo --db runtime/scripted-demo.sqlite --output consulting_deliverables
```

The scripted demo simulates approval decisions and labels them accordingly. Interactive review is performed in the UI. Test evidence, screenshots, detailed architecture and limitations will be recorded as validation completes.

## Learn and defend the implementation

- [Interview guide](INTERVIEW_GUIDE.md)
- [Incremental learning guide](LEARNING_GUIDE.md)
- [Architecture and data flow](docs/architecture.md)
- [Integrations and vendor sources](docs/integrations.md)
- [Security and limitations](docs/security-and-limitations.md)
- [Consulting deliverables](consulting_deliverables/)
- [Execution checklist](CHECKLIST.md)

AI-assisted development is disclosed in [AI_ASSISTED_DEVELOPMENT.md](AI_ASSISTED_DEVELOPMENT.md). Use the learning exercises to understand and independently modify the implementation before presenting it as your own technical work.
