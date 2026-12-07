# Security, privacy and production limitations

## Scope boundaries

Only synthetic source data is included. Emails use reserved `.test` domains; phone values use fictional 555 numbers. No employer/client data, credentials or financial accounts are accessed. The project has no paid API, cloud provisioning or catalog-write connector.

The default provider runs deterministic Python rules. Optional Ollama requests go only to `127.0.0.1:11434` with column-level summaries, never raw rows. Column names and counts can themselves be sensitive in a real deployment; this app is synthetic-only. Model acquisition is a separate user setup step.

## Implemented safeguards

- Pydantic field/type/range checks, bounded proposal size and registered correction fields.
- No arbitrary SQL/code execution from model or user input; parameterized SQLite statements.
- Pending proposals, required rationale, independent role checks, stale-revision rejection and atomic transactions.
- Domain Owner approval for merges; Data Steward approval for metadata/quality; no self-approval.
- Classification policy floor and critical-element policy checks at proposal and approval time.
- Valid conflicting DOB blocks merges. Already-mastered members cannot be reused or silently corrected without re-mastering.
- Original source snapshots preserved; golden-field provenance retained.
- Hash-linked local audit detects simple changes; export CSV formula neutralization protects spreadsheet opening.
- Optional model response cap, schema validation and no model-directed tool execution.
- Streamlit usage telemetry disabled by repository configuration; bind the app to loopback.

## Explicit limitations

Demo role selection is **not authentication**, RBAC or enterprise separation of duties. A user can select a different role. The audit chain is **not immutable**: a database administrator could rewrite it, and tail truncation is not detectable without an external anchor. No cryptographic signature, external audit anchor or secure identity proof is claimed.

No production connectors to Atlan, Alation, Collibra, Purview, Snowflake, Jira or ServiceNow exist. Export compatibility is conceptual/schema-oriented, not a vendor-certified integration. Atlan import/app availability, identities, GUIDs, custom fields and workflow semantics must be validated in a tenant before any write.

No regulatory compliance certification, KYC validation, exhaustive sensitive-data discovery, data accuracy proof, match-probability calibration, large-scale performance, concurrent multi-tenant operation, source refresh, merge undo or automatic golden-record re-mastering is implemented. Accuracy and timeliness are not measured by format/uniqueness checks.

AI contract tests use a mocked local model response. A live model run and a blinded human evaluation are needed before claiming generative quality. Fixed synthetic usage observations cannot establish improved catalog adoption or discovery time. The business case is undiscounted capacity value, not actual savings or NPV.

## Production recommendations — not deployed

Add enterprise SSO, server-enforced role membership and domain-scoped authorization; an encrypted managed transactional database; migration/version history; signed external audit receipts; retention and privacy controls; source-level validation; approval escalation/SLAs; per-asset revisions; durable jobs; model allowlists and resource budgets; reproducible dependency lock/security scanning; backup/restore; labeled quality and match evaluation; observability and incident response.

For Snowflake, use a dedicated least-privilege metadata role and evaluate connector support, cost and edition requirements before enabling access history, scans or data quality services. For AWS hosting, an approved container or managed application architecture is a future option; no AWS resources are provisioned by this repository.
