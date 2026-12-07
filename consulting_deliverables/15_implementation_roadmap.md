# Implementation roadmap

> Independent portfolio simulation. Client: Atlas Harbor Financial (fictional). Synthetic data only. Snapshot revision: 8. Targets and financial assumptions are illustrative; calculated results are not client outcomes.

| id | capability | deliverable | gap | priority | effort_person_weeks | owner | day | dependencies | milestone | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G01 | Strategy | Approve customer-domain scope and decision rights | 1 | 6.0 | 1 | CDO sponsor | 30 |  | Scoped and accountable | proposed |
| G02 | Operating model | Assign owner/stewards and review cadence | 2 | 4.5 | 2 | Domain Owner | 30 | G01 | Scoped and accountable | proposed |
| G03 | Metadata | Profile and curate critical customer metadata | 1 | 2.67 | 3 | Data Steward | 60 | G02 | Operational pilot | proposed |
| G04 | Data quality | Deploy rule suite and issue-review workflow | 1 | 2.67 | 3 | Platform engineer | 60 | G02 | Operational pilot | proposed |
| G06 | Adoption | Run catalog champions and discovery-time study | 2 | 4.5 | 2 | Change lead | 90 | G03 | Measured handover | proposed |
| G07 | AI readiness | Evaluate metadata-only AI drafts with steward review | 2 | 4.5 | 2 | AI engineer | 90 | G03 | Measured handover | proposed |
| G05 | MDM | Validate matches and approve golden-record pilot | 2 | 3.0 | 4 | Domain Owner | 90 | G03,G04 | Measured handover | proposed |

## Adoption/change plan
Recruit domain champions → co-design high-value glossary → train users on actual discovery tasks → office hours → measure eligible active users and time-to-find → act on feedback.

## Resource assumptions
Consultant, sponsor, domain owner, steward, platform engineer, privacy and finance/change support. Capacity is modeled in person-weeks over twelve weeks; parallel work does not eliminate approval dependencies.

## Risks
Limited steward time: narrow scope; false merges: conflict gates and review; metadata drift: periodic reconciliation; poor adoption: task-based training; budget overrun: stage funding.

