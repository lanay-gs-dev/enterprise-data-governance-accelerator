# Data quality framework

> Independent portfolio simulation. Client: Atlas Harbor Financial (fictional). Synthetic data only. Snapshot revision: 8. Targets and financial assumptions are illustrative; calculated results are not client outcomes.

Five executable rules cover completeness, uniqueness and validity. Accuracy and timeliness are not proven by these checks. Score = passed row-rule checks / all row-rule checks × 100. Missing required values fail. Baseline/current populations can differ after approved MDM merges; inspect denominators.

| rule | sum | count |
| --- | --- | --- |
| customer_id_present | 11 | 11 |
| dob_valid | 10 | 11 |
| email_format | 11 | 11 |
| income_nonnegative | 11 | 11 |
| source_key_unique | 11 | 11 |

## Current issue queue
| record_id | rule | dimension | passed | reason | severity |
| --- | --- | --- | --- | --- | --- |
| R011 | dob_valid | Validity | False | DOB must be an ISO date between 1900 and the fixed assessment date | High |

Remediation requires source evidence, a proposal, independent role review, an audit event and remeasurement. No production writes occur.

