# Interview guide

Present this as an independent, AI-assisted portfolio implementation that you have studied and tested. The client, evidence, financial assumptions and approvals in scripted demonstrations are synthetic. Do not imply phData affiliation, a production rollout or real financial benefits.

## Five-minute application demonstration

| Time | Show | Explain |
| --- | --- | --- |
| 0:00–0:40 | Executive Dashboard | Atlas Harbor Financial has fragmented CRM/core records, weak stewardship and a Snowflake migration. Start with the business decision, scope and sponsor. Metrics are calculated synthetic evidence. |
| 0:40–1:15 | Discovery → current/target state | Objectives, capacity and maturity judgments drive the gap analysis. Targets are entered assumptions, not accomplishments. |
| 1:15–2:15 | Catalog → generate email draft → propose → switch to Data Steward → rationale → approve | Profiling provides technical evidence; a draft adds business meaning. No update applies before review. Show owner/steward distinctions and improved metadata completeness. |
| 2:15–3:00 | Quality → correct R002 email to `avery.stone@example.test` → review | Registered rules detect a format defect. A source-backed overlay fixes it without deleting the original evidence. |
| 3:00–4:00 | MDM → inspect R005/R006 conflict → propose R001/R002 → Domain Owner approval | Shared contact details do not justify a merge when valid DOBs conflict. Safe approved pairs produce field-level provenance using source precedence. |
| 4:00–5:00 | Value Realization → roadmap → download consulting pack | Separate calculated technical improvement from fixed usage observations and modeled capacity value. Default first-year economics are negative: recommend a constrained pilot and evidence gates, not automatic platform purchase. |

Preparation: use a fresh local database for a repeatable baseline. `ACCELERATOR_DB=runtime/interview.sqlite streamlit run app.py`. Preserve any existing engagement database. Read the approval inbox's stale-draft message; create/review changes sequentially. The role selector is a simulation, not authentication.

## Fifteen-minute technical walkthrough

1. **Minutes 0–2: contracts and boundaries.** Open `models.py`. Show Pydantic validation for budgets, maturity and draft metadata. Explain what is calculated versus assumed.
2. **Minutes 2–4: profiling and catalog.** Trace `seed_catalog` → `profile` → `deterministic_draft`. Show the seven-field completeness denominator and qualified-name hierarchy. Distinguish CDE designation from sensitivity.
3. **Minutes 4–6: quality.** Trace `evaluate` and one failed row-rule check. Show 60 baseline checks (12 rows × 5 rules) and why format validity does not establish accuracy.
4. **Minutes 6–9: MDM.** Trace `candidates` and `golden_record`. Explain heuristic score, DOB conflict, field precedence, validity filtering and provenance. Mention O(n²), the cap and the need for production blocking/labeled evaluation.
5. **Minutes 9–11: approvals.** Trace `propose` → `decide` → `_audit`. Demonstrate independent role, stale revision and atomic write. Explain the hash chain's limits.
6. **Minutes 11–13: AI.** Open `llm.py`. The provider interface separates deterministic dictionaries from actual local model inference. Explain schema validation, metadata-only requests and classification-floor enforcement. Model output cannot authorize itself.
7. **Minutes 13–15: consulting outputs.** Trace `metrics`, `business_case` and `build_deliverables`. Show why fixed adoption cannot improve simply by clicking approve. Explain real integration work still required.

## Eight-stage methodology and consultant judgment

| Stage | Key question | Evidence/deliverable | Decision gate |
| --- | --- | --- | --- |
| Discovery | What business decision/outcome is impaired? | Sponsor, scope, objectives, stakeholder map, constraints | Agreed scope and acceptance criteria |
| Current state | What exists, works and fails today? | Maturity rubric, landscape, metadata/DQ/ownership baseline, readiness | Evidence gaps acknowledged |
| Future state | What capabilities and decision rights are needed? | Federated operating model, target architecture, stewardship model | Sponsor/domain agreement |
| Gap and feasibility | Can this be built, operated and justified? | Capability gaps, person-weeks, readiness, costs and dependencies | Conditional or phased go/no-go |
| Recommendations | Which next action creates the best justified value? | Prioritized backlog, technology diligence and alternatives | Choice linked to business context |
| Demonstration | Can the controls actually work? | Executed rules, proposed corrections, reviewed golden records, evidence | Validation and approval |
| Implementation | Who delivers what, when and with what prerequisites? | 30/60/90 roadmap, RACI, capacity, adoption plan | Milestone acceptance and handover |
| Measurement | Did the change help, and what remains? | Baseline/current/target KPIs, benefit assumptions, improvement backlog | Expand, revise or stop based on evidence |

The app supports this methodology; it does not replace discovery interviews, executive judgment, source access or organizational change.

## Terminology you should explain in plain language

- **Data governance:** decision rights, accountability, standards and monitoring for how data is defined, used and improved.
- **Metadata:** information describing data's structure, meaning, ownership, use and origin.
- **Catalog:** searchable inventory/context layer. Buying one does not establish an operating model.
- **Glossary vs dictionary:** business meaning versus physical field definitions/types; connect them without assuming one-to-one equivalence.
- **CDE:** an element important to a business outcome/control. A field can be critical without being sensitive, or sensitive without being a priority CDE.
- **Owner vs steward vs custodian:** accountable business decision maker; day-to-day definition/quality curator; technical operator implementing controls.
- **Maturity vs readiness:** established capability level versus willingness/capacity to execute the proposed change.
- **Lineage:** how data moves/transforms. Authored mappings, static object dependencies and observed runtime lineage are different evidence types.
- **Completeness, validity, uniqueness, consistency, accuracy and timeliness:** distinct dimensions; this rule suite measures only selected completeness/validity/uniqueness properties.
- **MDM / entity resolution:** managing consistent core entities / determining which source rows refer to one entity.
- **Golden record / survivorship:** selected mastered representation / rules choosing each surviving field from source evidence.
- **Technical feasibility, operational feasibility, financial viability:** can we implement it; can people/processes sustain it; are costs justified by credible benefits?

## Atlan implementation concepts

Start with a domain/use case and adoption tasks. Inventory source/connection identity; crawl approved metadata; map Connection → Database → Schema → Table → Column; define glossary, criticality and classification; assign actual owner/steward identities; test permissions and change routes; reconcile results and measure use.

The exported `qualifiedName` is identity; `tableQualifiedName` connects a column to its table; `connectionQualifiedName` identifies the source connection. `portfolioGovernance` is this app's neutral extension, not a certified Atlan API field. A real adapter resolves tenant types, term/tag GUIDs and identities. Atlan bulk import behavior must be reviewed independently of this app's approval gates. See `docs/integrations.md`.

## MDM implementation concepts

1. Define customer entity, business key semantics and source authority with domain owners.
2. Profile fields and normalize only defensible transformations.
3. Generate candidate pairs using scalable blocking in production.
4. Evaluate match evidence and false-positive/false-negative tradeoffs on labeled data.
5. Route ambiguous/conflicting cases for review; avoid transitive auto-merges.
6. Apply field-level survivorship and preserve provenance/crosswalks.
7. Version changes, support unmerge/re-master and monitor drift before production use.

This demo implements small cross-source pairs and field provenance, not a production MDM hub. Source priority is a synthetic assumption, not a universal truth.

## Snowflake integration concepts

Explain source ingestion, RAW snapshots, staging validation, curated/customer-master products and reporting marts. Separate catalog metadata from Snowflake-enforced access/masking controls. A dedicated least-privilege metadata role should access only approved views; inspect edition, latency and supported-operation constraints before promising lineage from ACCESS_HISTORY. This project has no Snowflake connection, warehouse or deployed transformation.

## Likely questions and model answers

**How do you start a governance engagement?**
“I first identify the decisions and outcomes affected, agree the pilot domain and sponsor, interview owners and consumers, and gather current evidence. I define success and delivery constraints before selecting tooling.”

**What if the client wants a catalog immediately?**
“I would clarify the user tasks the catalog must improve, validate metadata and owner coverage, and run a time-boxed proof of value. Without ownership and a change process, a catalog can become another stale inventory.”

**How did you prioritize recommendations?**
“The prototype uses an explainable value × (1 + capability gap) / effort heuristic. The weights and effort are explicit assumptions. In an engagement I would calibrate them with stakeholders and validate dependencies, capacity and risk rather than treating the score as an objective truth.”

**How do you know a rule improved quality?**
“I keep the source snapshot, execute registered checks, approve source-backed corrections and rerun them. I report the numerator and denominator. A valid format is not necessarily accurate, and merging records changes the population.”

**Why is the DOB conflict blocked?**
“Email or phone can be shared, outdated or misassigned. Conflicting valid DOB is material identity evidence. The prototype refuses that merge and escalates it instead of trusting an aggregate score.”

**How do you choose a golden value?**
“I validate candidate fields, prefer the agreed authoritative source for each attribute, then use freshness and a stable tie-breaker. I retain the chosen source record and rule. If no valid source exists, I leave the field missing.”

**What does AI actually do here?**
“By default the app uses deterministic policy and curated terms. An optional local model can draft structured metadata from column summaries. Schema and policy checks still apply, and a reviewer must approve persistence. Automated contract tests are not a live model-quality evaluation.”

**What is real versus simulated?**
“Profiling, rule execution, transactions, matching, survivorship, metrics and UI are real local code. The organization, data, selected-role identities and scripted review decisions are simulated. Vendor/Snowflake integration is mapping/design guidance and compatible exports, not live connectivity.”

**How do you establish business value?**
“I separate observed technical metrics, adoption/time observations and benefit assumptions. The model estimates capacity released from discovery time, with adoption and realization discounts, then subtracts costs. It does not claim cash savings. Negative first-year economics trigger a narrower pilot and benefit validation.”

**What would you change for production?**
“SSO and domain authorization, a managed transactional database, external audit anchoring, per-asset versions, source refresh and re-mastering, labeled matching/model evaluations, observability, secure tenant adapters and operational ownership. I would validate costs before deployment.”

**Did you write every line without help?**
“No. I used an AI coding assistant for substantial implementation and documentation support. I can explain the parts I have studied and modified, show the tests and clearly identify what I am still learning.”

## Client-facing scenarios

- **Two teams define active customer differently:** document each decision use case, compare predicates, appoint a domain decision owner, agree an approved term/version and map downstream consumers. Do not silently overwrite one team's definition.
- **No steward capacity:** narrow the first domain and CDE set, fund/allocate named stewardship time, time-box curation and demonstrate one useful workflow before scaling.
- **Urgent false-merge request:** retain source evidence, show the conflict gate, require owner review and escalate uncertain identity resolution; a deadline does not turn weak evidence into certainty.
- **Budget pressure:** compare a limited operating-model/metadata pilot with full catalog implementation. Include operating costs and adoption assumptions; do not invent a positive ROI.
- **Low catalog adoption:** measure eligible active users and time-to-find on representative tasks; interview users, improve useful context and training, and remeasure. Do not equate more uploaded assets with adoption.

## Executive presentation talking points

“The issue is unreliable customer context across systems. We recommend a limited customer-domain pilot with named decision rights. The technical demonstration shows which controls work locally and where human judgment is required. We will measure metadata, quality and duplicate resolution, then separately validate adoption and capacity benefits. Expansion depends on operational readiness and a credible business case.”

## Alternatives and tradeoffs to defend

SQLite vs managed database; pair matching vs probabilistic/scalable resolution; deterministic draft vs local model; overlays vs destructive changes; conservative policy floor vs exception workflow; global revision vs per-asset concurrency; portable export vs authenticated live connector. Use `docs/architecture.md` for the rationale and limitations of each choice.
