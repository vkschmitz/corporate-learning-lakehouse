# Data Governance and Unity Catalog Operating Model

## 1. Purpose

This document defines the governance operating model for the Corporate Learning Lakehouse and maps it to Azure Databricks Unity Catalog. It is a design blueprint, not a claim that the controls are configured in a live workspace.

## 2. Governance scope

Governance covers:
- Business purpose and domain ownership.
- Data ownership and stewardship.
- Business glossary and metadata.
- Data quality and fitness for use.
- Classification, privacy and access.
- Lineage, auditability and lifecycle.
- Metric definitions and certification.
- Discovery and documentation for human and AI consumers.

## 3. Roles and accountability

| Role | Accountability |
|---|---|
| Business data owner | Approves purpose, definitions, access requirements and quality thresholds |
| Data steward | Maintains business glossary, metadata, issue triage and rule alignment |
| Data platform owner | Operates platform foundations, access and reliability |
| Data / analytics engineer | Implements ingestion, transformations, tests and technical lineage |
| Analytics consumer | Uses assets within documented purpose, definitions and access conditions |

Assign ownership to groups where practical. Production catalogs and schemas should not depend on one individual account.

## 4. Business taxonomy: Domains and Subdomains

Unity Catalog Domains and Subdomains group governed assets by business purpose for discovery. They do not replace the catalog-schema-object namespace.

Proposed taxonomy:

| Domain | Subdomain | Scope |
|---|---|---|
| Corporate Learning | Learning Operations | Learners, courses, enrollments, learning events and feedback |
| Corporate Learning | Data Literacy | Data capability journeys and learning outcomes, future extension |
| Corporate Learning | AI Enablement | AI learning, adoption and outcome evidence, future extension |

The current CSVs and all current Gold assets support Learning Operations. Do not classify assets as Data Literacy or AI Enablement merely because the project is related to those initiatives. Use the subdomain that reflects the actual content and intended business use of each asset.

## 5. Technical organization: Unity Catalog

Unity Catalog follows `metastore.catalog.schema.object`.

Recommended initial pattern:
- Catalog: `dev_learning` for development.
- Schemas: `bronze`, `silver`, `gold`.
- Objects: tables, views, volumes, functions and models.

For separate lifecycle environments, consider `dev_learning`, `test_learning` and `prod_learning`. Create additional catalogs only when there is a real isolation, ownership, workspace or access boundary. Do not create catalogs solely to mirror every business label.

## 6. Metadata and semantic knowledge

| Capability | Governance purpose | Example |
|---|---|---|
| Domains / Subdomains | Business discovery taxonomy | Corporate Learning > Learning Operations |
| Pages | Governed concepts and authoritative business definitions | Active Learner, Course Completion |
| Table Wikis (Beta) | Collaborative table documentation | grain, source, usage, caveats |
| Custom tags | Classification and discovery metadata | sensitivity, domain, layer, data product |
| Metric Views | Governed reusable KPI logic | Completion Rate |
| Genie Ontology | Unified modeled and learned business context for Genie experiences | Learning Operations concepts and KPIs |
| Certification / Deprecation | Native trust and lifecycle signals | certified or deprecated asset |

The starter implementation applies the first four classification keys through [sql/30_classification_tags.sql](../../sql/30_classification_tags.sql). Other suggested tags require approval and are not applied by that script. Tags are not security controls. Enforce access with Unity Catalog privileges and, where needed, row filters and column masks.

### Suggested custom tags

- `business_domain=corporate_learning`
- `business_subdomain=learning_operations`
- `medallion_layer=bronze|silver|gold`
- `data_sensitivity=internal|confidential|restricted` (confirm enterprise classification policy)
- `data_product=learning_analytics`
- `lifecycle_status=draft|validated|approved_for_certification` (optional internal workflow tag)

Do not create a custom tag to imitate Databricks certification. The native managed tag is `system.certification_status`, with the documented values `certified` and `deprecated`. It is distinct from the custom tags above and is not a maturity scale.

Use the [Unity Catalog Semantics Setup Runbook](unity_catalog_setup_runbook.md) and [Genie Ontology Operating Model](genie_ontology_operating_model.md) to configure and govern workspace semantics. The repository contains draft content for the initial [Pages](pages/) and [table Wikis](table_wikis/), not published workspace objects.

### Page governance

Each Page should include definition, scope, inclusion/exclusion rules, owner, steward, related tables, related metrics, examples and known limitations. Pages should be authoritative business knowledge, not a duplicate of every technical column description.

### Table Wiki governance

Each table Wiki should include purpose, grain, key, source, lineage, column meanings, sensitive attributes, refresh expectation, quality rules, owner, steward and downstream dependencies.

## 7. Data quality

Critical entities require:
- Primary-key completeness and uniqueness.
- Referential integrity between learner, course, enrollment, event and feedback.
- Valid date and status domains.
- Non-negative duration.
- Rating within the documented scale.
- Freshness expectations.
- Explicit quarantine and remediation procedures.

A technically valid record is not automatically fit for a business decision. Business owners approve definitions and thresholds.

## 8. Privacy and access control

- Use least privilege.
- Grant access to groups rather than individuals whenever possible.
- Distinguish metadata discovery from permission to query data.
- Use `BROWSE` for discovery where appropriate.
- Require `USE CATALOG` and `USE SCHEMA` as applicable, plus object-level privileges.
- Use row filters and column masks when access needs differ within a dataset.
- Avoid exposing names and free-text feedback in broadly accessible marts.
- Define retention and deletion before loading real learner data.

## 9. Lineage, audit and lifecycle

Track source, ingestion batch, transformation version, published table, metric and consuming dashboard or Genie asset. Review audit logs and lineage as part of operational governance.

Certify only after owner approval, quality validation and metric verification. Deprecate replaced or misleading assets with a documented replacement path. Apply the native status only according to the criteria and permissions described in the [Data Asset Certification and Deprecation Policy](data_asset_certification.md).

## 10. Governance workflow

1. Register the business asset and intended use.
2. Assign owner and steward.
3. Classify the data and determine access requirements.
4. Define schema, data contract and quality rules.
5. Publish metadata, Pages and table Wiki documentation.
6. Implement Unity Catalog privileges and relevant policies.
7. Validate lineage and metric definitions.
8. Assess certification eligibility and obtain owner approval.
9. Apply the native certification status only when the evidence is complete.
10. Monitor quality, access and usage.
11. Review ownership, definitions and retention periodically.

## 11. Implementation status

Governance policies, setup instructions, eight Page drafts, Wiki drafts, classification-tag SQL, Metric View SQL and the Genie Ontology operating model are committed. The latest workspace report states that only the default `General` Domain exists and that none of the Corporate Learning Domains/Subdomains or Pages have been created/published. This repository does not independently verify the live workspace. See [Implementation Status](../delivery/implementation_status.md).

The next workspace task is to create the Corporate Learning Domain and its three Subdomains, import the eight Pages using the supported bulk workflow, and associate every eligible asset in dev_learning.gold with Corporate Learning > Learning Operations. This is an explicit, project-scoped DEV exception. It does not authorize Bronze/Silver associations or treat DEV as production.


## Corporate Learning Gold asset association and Page coverage

For this project, every existing eligible asset in dev_learning.gold must be associated with the Corporate Learning business taxonomy. This is an explicit, project-scoped DEV exception to the general production-only guidance. It does not authorize associations for Bronze or Silver and does not establish that DEV is production.

### Domain and Subdomain assignment

- Domain: Corporate Learning.
- Subdomain for every current Gold asset: Learning Operations.
- Data Literacy and AI Enablement are created as future-facing Subdomains and remain without asset associations until dedicated data products and business definitions exist.
- Include operational Gold assets such as data_quality_results in the Domain/Subdomain association because they monitor this data product. Identify them as operational/quality assets, not learner-facing analytical datasets.

### Live inventory and completeness rule

The workspace report describes eight Gold tables, seven business/analytical assets plus data_quality_results. The repository also contains eight Table Wiki drafts, and their names may not match the final live inventory. Genie Code must reconcile these lists against the live schema before association. The live dev_learning.gold inventory is authoritative for object existence and exact names.

Acceptance criteria:
1. Enumerate every table and view in dev_learning.gold; include object name, type, row count where safe, and business/operational role.
2. Associate 100% of eligible Gold tables/views with Corporate Learning > Learning Operations, including data_quality_results.
3. Do not omit an asset because it lacks a Wiki draft. Create or update its Wiki draft only after confirming live schema and columns; do not invent metadata.
4. Record unsupported object types or association failures individually. Do not report completion until every eligible Gold object has a verified association.
5. Metric Views and the Genie Agent are semantic/consumption assets, not Gold tables. Associate them with the same business context only if the current Databricks feature supports those object types; report them separately from Gold-table coverage.

### Page-to-asset relationship matrix

Validate every relationship against live columns, joins and Metric View definitions before publishing. A Page may reference multiple assets, and an asset may be referenced by multiple Pages.

| Page | Required related Gold assets / semantic assets |
|---|---|
| Corporate Learning Overview | Every live object in dev_learning.gold, including data_quality_results; both Metric Views as related semantic assets if supported |
| Learner | dim_learner, fact_enrollment, fact_learning_event, fact_feedback, mart_learning_engagement |
| Course | dim_course, fact_enrollment, fact_learning_event, fact_feedback, mart_course_performance, mart_course_feedback |
| Enrollment | fact_enrollment, dim_learner, dim_course |
| Course Completion | fact_enrollment, dim_course, mart_course_performance, and the completion measure in mv_course_performance if defined there |
| Active Learner | dim_learner, fact_learning_event, mart_learning_engagement, and the active learner measure in mv_learning_engagement |
| Learning Engagement | fact_learning_event, dim_learner, dim_course, mart_learning_engagement, and relevant measures in mv_learning_engagement |
| Learning Feedback | fact_feedback, dim_course, mart_course_feedback, and the weighted rating measure in mv_course_performance only if actually defined there |

If live Gold names differ or additional objects exist, update the matrix so every live Gold asset appears at least once. The Overview Page must always link to all Gold assets. Do not map a concept to an asset based only on its name; verify grain, columns and lineage.

### Table Wiki completeness

Every live Gold table must have a corresponding Table Wiki or an explicit documented reason why Wiki publication is unavailable. The eight existing Wiki drafts are starting material, not proof of complete coverage. Reconcile draft filenames to live Gold object names, create missing drafts from observed metadata, and flag obsolete drafts rather than publishing them against the wrong table.

## 12. Production Domain/Subdomain association boundary

For the Gaming & Academic workspace migration, official Domain/Subdomain associations are applied to approved business assets published in the production Gold boundary, not indiscriminately to every Medallion layer.

- Bronze and Silver assets remain technically documented and governed through ownership, lineage, quality, security and operational metadata; they are not assigned the production business-discovery association by default.
- Gold development assets are not production business assets and are not associated by default.
- Gold production tables may be associated after business purpose, ownership, definitions and publication status are validated.
- Serving views, Metric Views, dashboards and Genie Spaces may be associated when they are governed consumption assets whose authoritative sources are approved Gold production assets.
- Quality and observability assets remain operational assets unless there is a specific business-discovery reason to classify them.

A dashboard or Genie Space is not itself a Gold table. Its Domain/Subdomain association describes its business context and governed production sources. A catalog named `workspace` is not, by itself, evidence of a production environment.

See [Gaming & Academic Workspace Migration Target](../architecture/gaming_academic_workspace_migration.md).
