# Business glossary and data dictionary

> Independent portfolio simulation. Client: Atlas Harbor Financial (fictional). Synthetic data only. Snapshot revision: 8. Targets and financial assumptions are illustrative; calculated results are not client outcomes.

| column | type | term | definition | owner | steward | status |
| --- | --- | --- | --- | --- | --- | --- |
| record_id | str | Source Record Identifier | Immutable identifier of a source row, not a mastered customer identifier. | Customer domain owner | Customer data steward | baseline |
| source | str |  |  |  |  | baseline |
| source_customer_id | str |  |  | Customer domain owner |  | baseline |
| full_name | str | Customer Name | Customer name captured by the source; authoritative legal-name verification is outside this demo. |  |  | baseline |
| email | str | Customer Email | Contact address used for synthetic customer communication; format validity does not prove ownership. | Customer domain owner | Customer data steward | approved |
| phone | str |  |  |  |  | baseline |
| dob | str | Date of Birth | Birth date supplied by the source, used with other evidence for entity resolution. | Customer domain owner | Customer data steward | approved |
| annual_income | str | Annual Income | Annual income amount recorded by the source in assumed USD; verification is outside scope. | Customer domain owner | Customer data steward | approved |
| updated_at | str |  |  | Customer domain owner | Customer data steward | baseline |

Blank baseline definitions are deliberately incomplete. Generate and approve drafts in the application; approved content is included in the next export.

