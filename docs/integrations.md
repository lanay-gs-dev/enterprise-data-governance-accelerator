# Integrations, metamodel compatibility and vendor diligence

Reviewed December 7, 2026. This independent project has **no live vendor or Snowflake connector**. A compatible structure is not evidence that a tenant accepted an import. All exports require mapping, validation and authorization before use.

| Platform | Implemented here | Required for a real integration |
| --- | --- | --- |
| Atlan | Column-oriented JSON with `typeName`, `qualifiedName`, `connectionQualifiedName`, `tableQualifiedName`, description and a separate `portfolioGovernance` extension | Resolve existing connection/parent assets; map user identities, term/tag GUIDs and custom metadata; validate schema; sandbox upsert; reconcile receipts and workflow semantics |
| Alation | Neutral dictionary/metamodel export and conceptual crosswalk | Resolve data-source/table/column IDs and permitted custom fields; approved data dictionary/API adapter; validate field permissions and ingestion results |
| Collibra | Conceptual asset/attribute/relation/responsibility mapping | Resolve communities, domains, types and identifiers; construct tenant-specific Import API commands; poll job receipts and handle failures |
| Microsoft Purview | Legacy Atlas/Data Map conceptual crosswalk only | Validate lifecycle and transition plan first, then existing tenant types/qualified names, authentication and supported APIs |
| Snowflake | Authored source-to-target mapping and proposed architecture | Authorized connector, least-privilege metadata role, deployed transformations, lineage extraction, supported account edition and cost review |
| Ollama | Actual opt-in localhost JSON request with response validation | User installs runtime/model; live inference evaluation and local resource limits remain necessary |

## Atlan-first implementation concepts

The hierarchy is Connection → Database → Schema → Table → Column. The demo table qualified name is `default/snowflake/portfolio/ATLAS/RAW/CUSTOMER`; its column identities append uppercase physical column names. This is a portfolio identifier convention, not a real tenant connection ID.

Business terms describe meaning; physical qualified names describe identity. Owner and steward are different responsibilities. Local classification, criticality, term references and approval status live in `portfolioGovernance` in the export; those fields are **not a claim of valid Atlan REST custom-metadata syntax**. Do not POST this file directly to a tenant. A translator must resolve the tenant's types and identifiers, and review whether approved changes remain subject to the intended governance controls.

Atlan documentation notes that its Asset Import app requires tenant enablement/permissions and that bulk import changes do not necessarily create governance approval requests. This local review workflow therefore must not be assumed to carry over automatically to bulk import behavior.

Official references:

- https://docs.atlan.com/product/capabilities/discovery/references/asset-import
- https://docs.atlan.com/product/capabilities/build-apps/sdks/python/relational-assets/how-tos/manage-assets
- https://docs.atlan.com/product/capabilities/build-apps/sdks/python/how-tos/change-owners

## Snowflake architecture — proposed, not provisioned

Source systems → authorized ingestion → RAW snapshots → validated staging → approved customer/master mappings → CURATED customer product → reporting mart. Catalog metadata and stewardship complement Snowflake access controls; a catalog classification label alone does not enforce a masking policy.

Use metadata views to inspect schemas and object dependencies; evaluate access-history/query-derived evidence for runtime/column lineage. Authored mappings in this repository are not Snowflake-observed lineage. ACCESS_HISTORY has edition/privilege/latency and supported-operation constraints; validate them rather than promising complete immediate lineage.

- https://docs.snowflake.com/en/user-guide/access-history
- https://docs.snowflake.com/en/sql-reference/account-usage/access_history
- https://docs.snowflake.com/en/sql-reference/account-usage/object_dependencies

## Interoperability crosswalk

| Neutral concept | Atlan concept | Alation concept | Collibra concept | Purview legacy concept |
| --- | --- | --- | --- | --- |
| Physical column identity | Column qualified name | Catalog column ID | Asset identifier/external mapping | Entity qualifiedName/type |
| Business definition | Description / term association | Description/custom dictionary field | Definition attribute / business term | Entity attribute / glossary association |
| Accountable owner | Owner user/group mapping | Steward/custom field mapping | Responsibility role | Contact/custom metadata mapping |
| Sensitive category | Classification/tag mapping | Custom field/classification mapping | Attribute/tag mapping | Classification/type mapping |
| Lineage edge | Process/asset relationships | Supported lineage API mapping | Relation/complex relation | Process inputs/outputs |

These are conceptual correspondences, not drop-in equivalent API fields. Versions, tenant customization and permissions affect implementation.

- Alation API overview: https://developer.alation.com/dev/docs/alation-api-overview
- Alation data dictionary: https://developer.alation.com/dev/reference/uploaddatadictionary
- Collibra Import API: https://developer.collibra.com/tutorials/getting-started-with-the-import-api
- Microsoft Atlas/Data Map APIs: https://learn.microsoft.com/en-us/purview/data-gov-api-atlas-2-2

## Microsoft lifecycle caveat

Microsoft Learn pages reviewed on the date above state that Unified Catalog/classic Purview **data governance** capabilities are being retired with transition toward Microsoft Fabric; they distinguish this from Purview's broader security/compliance products. Do not recommend a new legacy governance account without checking the current official transition guidance. This portfolio retains Purview in the comparison because it was requested and is relevant to existing-estate interoperability, not as an unconditional greenfield recommendation.

- https://learn.microsoft.com/en-us/purview/data-governance-purview-portal

## phData alignment, without affiliation

The project maps its own eight-stage methodology to public consulting themes: assess the existing state, tailor recommendations to the organization, demonstrate governance practically, evaluate technology, support adoption and measure results. It does not reproduce a proprietary delivery framework or claim endorsement.

- https://www.phdata.io/advisory/ai-data-governance/
