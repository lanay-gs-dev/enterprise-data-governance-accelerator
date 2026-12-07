# Technology evaluation matrix

> Independent portfolio simulation. Client: Atlas Harbor Financial (fictional). Synthetic data only. Snapshot revision: 8. Targets and financial assumptions are illustrative; calculated results are not client outcomes.

Scenario-fit assessment, not a vendor benchmark or procurement quote. Evaluate Snowflake coverage, API/lineage semantics, ownership workflows, adoption, operational capacity, lifecycle and total cost using a time-boxed proof of value.

| platform | pilot_fit | strength_to_validate | tradeoff | integration_here |
| --- | --- | --- | --- | --- |
| Atlan | Primary evaluation candidate | Snowflake context, metadata curation, ownership, glossary and lineage workflows | Validate tenant schemas, stewardship flow, integration permissions and commercial quote | Atlan-shaped JSON export only; tenant mapping required |
| Alation | Alternative candidate | Discovery, stewardship and data dictionary API workflows | Validate source coverage, usage signals and implementation effort | Neutral metamodel crosswalk; no live connector |
| Collibra | Alternative candidate | Governance operating model, asset relationships and responsibilities | Assess configuration complexity and stewardship capacity | Neutral metamodel crosswalk; no Import API execution |
| Microsoft Purview | Existing-estate/transition evaluation only | Existing Data Map/Atlas structures and Microsoft ecosystem context | Microsoft docs reviewed 2026-12-07 announce data-governance retirement/transition toward Fabric; validate lifecycle before selection | Legacy metamodel crosswalk only; no live connector |

No vendor tenant was connected. See docs/integrations.md for official source references and lifecycle caveats.

