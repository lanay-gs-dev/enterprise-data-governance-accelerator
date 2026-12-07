# Metadata standards and metamodel

> Independent portfolio simulation. Client: Atlas Harbor Financial (fictional). Synthetic data only. Snapshot revision: 8. Targets and financial assumptions are illustrative; calculated results are not client outcomes.

Required fields: description, owner, steward, classification, glossary_term, data_type, qualified_name.

Relationships: Connection → Database → Schema → Table → Column; Column ↔ Glossary Term; Asset → Owner/Steward; Asset → Classification; Source Column → Transformation → Target Column. Qualified names are stable physical identities; glossary terms are business meanings. Local enriched fields remain draft until approved.

Atlan-shaped JSON preserves qualifiedName/tableQualifiedName/connectionQualifiedName; tenant IDs, user identities, tags, glossary GUIDs and custom metadata require mapping. It is not a certified import file.

| column | inferred_type | null_count | distinct_count | classification | evidence | critical_candidate |
| --- | --- | --- | --- | --- | --- | --- |
| annual_income | str | 0 | 11 | Restricted | name policy: Restricted | True |
| dob | str | 0 | 9 | Restricted | name policy: Restricted | True |
| email | str | 0 | 8 | Confidential | name policy: Confidential; email-like value pattern | True |
| full_name | str | 0 | 9 | Confidential | name policy: Confidential | False |
| phone | str | 0 | 9 | Confidential | name policy: Confidential | False |
| record_id | str | 0 | 12 | Internal | default internal; steward confirmation required | False |
| source | str | 0 | 2 | Internal | default internal; steward confirmation required | False |
| source_customer_id | str | 0 | 12 | Confidential | name policy: Confidential | True |
| updated_at | str | 0 | 12 | Internal | default internal; steward confirmation required | False |


