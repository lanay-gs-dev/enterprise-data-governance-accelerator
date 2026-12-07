# Architecture and data flow

The application is a local, single-engagement consulting workbench, not a replacement for an enterprise catalog or MDM platform. Python services contain business logic; Streamlit handles interaction; pandas provides tabular profiling and analysis; Pydantic validates boundaries; SQLite persists engagement state, proposals and audit events.

```mermaid
flowchart TD
    UI[Streamlit consulting workspace] --> M[Validated discovery and assessment]
    UI --> S[Application services]
    CSV[Synthetic CRM and CORE CSV] --> P[Profiling and rule execution]
    P --> S
    M --> S
    S --> R[Proposal and independent-role review]
    R --> DB[SQLite state and audit]
    DB --> K[KPI and value calculations]
    K --> D[Sixteen generated deliverables]
    S --> L[Optional local Ollama provider]
    L --> R
```

## Source-to-target flow

```mermaid
flowchart TD
    A[Immutable source snapshots] --> B[Approved correction overlays]
    B --> C[Cross-source match candidates]
    C --> D[DOB conflict and score gate]
    D --> E[Domain-owner merge review]
    E --> F[Golden record and field provenance]
    F --> G[Effective local customer view]
    G --> H[Recomputed quality and duplicate metrics]
    F -. proposed migration .-> I[Snowflake curated customer product]
```

## Modules

| File | Responsibility |
| --- | --- |
| `app.py` | Eleven navigation pages, forms, review inbox, downloads and charts |
| `accelerator/models.py` | Discovery, maturity/targets, financial assumptions and metadata draft contracts |
| `accelerator/catalog.py` | Inventory, completeness denominator, profiling, policy classification, Atlan-shaped export and authored lineage |
| `accelerator/quality.py` | Five registered executable rules and bounded source correction validation |
| `accelerator/mdm.py` | Cross-source candidate scoring, DOB conflict gate and field-level survivorship |
| `accelerator/store.py` | SQLite transactions, persistent proposals, revisions, role checks and audit hash chain |
| `accelerator/consulting.py` | Prioritization, feasibility, RACI, KPI metrics and value math |
| `accelerator/llm.py` | Provider protocol, deterministic baseline and localhost Ollama adapter |
| `accelerator/deliverables.py` | Sixteen Markdown reports and in-memory ZIP export |
| `scripts/demo.py` | Repeatable scripted walkthrough with explicitly simulated reviewer decisions |
| `tests/` | Domain boundaries, change workflow, financial math, provider contracts and real Streamlit runtime tests |

## State and approval sequence

1. Source CSV snapshots initialize the database once. The original `raw` state is retained.
2. Profiling and draft generation are read-only. A proposal captures a validated payload and current global revision.
3. The reviewer must have the appropriate demo role, be different from the proposer, and provide a rationale.
4. Approval acquires a SQLite write transaction, rejects stale proposals, revalidates the payload, applies the change and writes an audit event atomically.
5. Approved corrections are overlays. Approved golden records replace members only in the effective view; all source rows remain in the source snapshot.
6. KPI calculations and deliverables read the same persisted state. A change invalidates older pending proposals; reject and recreate those drafts.

Each golden field records its selected source row and precedence rule. Correct source evidence before mastering. Post-merge member correction is blocked because re-master/unmerge is not implemented; silently presenting stale golden values would be misleading.

## Engineering decisions

- **CSV storage types:** source values load as strings to preserve identifiers and formatting defects. The profiler reports pandas storage types; business type validation is explicit in registered rules, not a claim of enterprise schema inference.
- **SQLite vs DuckDB:** transaction-based review workflow and local persistence favor SQLite. DuckDB would be useful for larger analytical workloads; it is unnecessary for twelve records.
- **Simple Python services vs agent framework:** approval logic, deterministic scoring and explicit transactions are easy to test and explain. A model never decides whether it may modify data.
- **Rule-based classification vs model-only classification:** policy evidence remains inspectable and a floor cannot be downgraded by a draft. This does not establish exhaustive sensitive-data detection.
- **Pair matching vs autonomous clustering:** small, explainable pairs expose false-merge risk. No transitive auto-clustering; O(n²) is capped at 2,000 rows. Production needs blocking and labeled evaluation.
- **Source overlays vs destructive update:** retain evidence and distinguish corrections from source-system facts. Reversal, source refresh and re-master require future versioning work.
- **Metadata-only LLM prompts:** avoid sending cell values; validate structured responses and keep all output draft. Local model requests are opt-in.
- **Global optimistic revision vs per-asset versions:** simpler and safe against stale decisions; unrelated changes may invalidate proposals. Per-asset versions are a production improvement.
- **Targets vs evidence:** maturity is self-assessed; quality/metadata are calculated; adoption/time measurements are fixed synthetic observations; monetary value is modeled capacity value.
