# MDM implementation strategy

> Independent portfolio simulation. Client: Atlas Harbor Financial (fictional). Synthetic data only. Snapshot revision: 8. Targets and financial assumptions are illustrative; calculated results are not client outcomes.

Scope customer identity; retain all source records. Normalize contact fields; compare cross-source pairs; score email/phone, date of birth and name similarity. Score is heuristic, not a calibrated probability. Valid conflicting DOB blocks merging. Only pairs scoring at least 0.85 can be proposed; the Domain Owner must approve. No transitive automatic clustering.

Survivorship: valid nonempty CORE values for name/DOB/income; CRM for contact fields; then latest update and stable record ID. Each golden field records provenance. No valid evidence means missing, not invented.

| left | right | score | email_match | phone_match | dob_match | name_similarity | conflict | recommendation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R001 | R002 | 1.0 | True | True | True | 1.0 | False | steward review |
| R007 | R008 | 1.0 | True | True | True | 1.0 | False | steward review |
| R003 | R004 | 0.993 | True | True | True | 0.952 | False | steward review |
| R005 | R006 | 0.75 | True | True | False | 1.0 | True | blocked: DOB conflict |

## Approved golden records
```json
[
  {
    "golden": {
      "annual_income": "82000",
      "dob": "1985-03-12",
      "email": "avery.stone@example.test",
      "full_name": "Avery Stone",
      "phone": "2025550101",
      "record_id": "GOLD-R001-R002",
      "source": "MASTER",
      "source_customer_id": "GOLD-R001-R002",
      "updated_at": "2026-11-20"
    },
    "matching_evidence": {
      "conflict": false,
      "dob_match": true,
      "email_match": true,
      "left": "R001",
      "name_similarity": 1.0,
      "phone_match": true,
      "recommendation": "steward review",
      "right": "R002",
      "score": 1.0
    },
    "members": [
      "R001",
      "R002"
    ],
    "provenance": {
      "annual_income": {
        "record_id": "R001",
        "rule": "valid nonempty value; prefer CORE, then latest update, then stable record ID",
        "source": "CORE"
      },
      "dob": {
        "record_id": "R001",
        "rule": "valid nonempty value; prefer CORE, then latest update, then stable record ID",
        "source": "CORE"
      },
      "email": {
        "record_id": "R002",
        "rule": "valid nonempty value; prefer CRM, then latest update, then stable record ID",
        "source": "CRM"
      },
      "full_name": {
        "record_id": "R001",
        "rule": "valid nonempty value; prefer CORE, then latest update, then stable record ID",
        "source": "CORE"
      },
      "phone": {
        "record_id": "R002",
        "rule": "valid nonempty value; prefer CRM, then latest update, then stable record ID",
        "source": "CRM"
      }
    }
  }
]
```

