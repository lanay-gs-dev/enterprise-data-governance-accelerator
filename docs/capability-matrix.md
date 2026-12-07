# Implemented, simulated and planned capabilities

| Capability | Status | Evidence / boundary |
| --- | --- | --- |
| Discovery, scope, budget and stakeholder inputs | Implemented locally | Validated forms persisted in SQLite |
| Maturity and future-state targets | Implemented assessment tool | Entered judgments and illustrative targets, not automated maturity certification |
| Gap/prioritization, feasibility and value model | Implemented locally | Explicit formulas, person-weeks, readiness and costs; no guaranteed ROI |
| Metadata inventory/profiling | Implemented for synthetic CSV | Nine discovered columns; null/distinct counts, pandas storage types and policy evidence |
| Glossary and metadata enrichment | Implemented deterministic baseline | Curated terminology plus editable owner/steward drafts |
| Local model drafting | Implemented adapter, live quality unvalidated | Actual opt-in Ollama request; mocked schema/privacy/policy tests |
| Sensitive classification and CDE candidates | Implemented heuristic/policy assistance | Not exhaustive PII detection or certified classifications |
| Quality rule execution | Implemented | Five registered completeness/validity/uniqueness rules; denominator reported |
| Issue remediation | Implemented bounded workflow | Email/income corrections only; reviewed overlays preserve source snapshots |
| MDM pair matching and duplicate review | Implemented for small synthetic dataset | Heuristic score and hard DOB conflict gate; no automatic transitive clustering |
| Golden record and survivorship | Implemented | Valid-value/source precedence plus freshness; field-level provenance retained |
| Human review | Implemented local workflow with simulated identities | Different selected roles and required rationale; no authenticated identity |
| Audit | Implemented local hash-linked log | Atomic events and simple tamper detection; no immutable external anchor |
| Lineage visualization | Implemented authored mapping | Local source-to-target design and actual transformation descriptions; not Snowflake-observed lineage |
| Atlan metadata export | Implemented compatible structure | Tenant mapping required; no certified import or live API call |
| Alation/Collibra/Purview interoperability | Documented conceptual crosswalk | No tenant connection, import execution or integration acceptance tests |
| Snowflake architecture | Proposed | No warehouse, ingestion, masking policy or runtime lineage service deployed |
| Roadmap, RACI and adoption plan | Implemented generation | 30/60/90-day proposed backlog, dependencies and resource assumptions |
| KPI dashboard | Implemented calculation | Source/approved-state metrics; usage observations are fixed synthetic data |
| Business value | Implemented illustrative model | Capacity value, operating/implementation costs and simple payback; no cash savings claim |
| Sixteen consulting artifacts | Implemented dynamic export | Markdown/ZIP generated from current assessment and technical evidence |
| Enterprise SSO, multi-tenancy, source refresh, merge undo and re-master | Planned, not implemented | Production engineering work required |

The scripted walkthrough simulates approvals and says so in its JSON/report evidence. It is separate from the interactive review workflow. All source data and actors are fictional; no real client outcomes are asserted.
