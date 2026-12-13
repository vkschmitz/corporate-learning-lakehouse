# Unity Catalog Semantics: Domains, Pages, Wikis, Tags and Metric Views

## Purpose

This guide maps the Corporate Learning business knowledge model to Unity Catalog Semantics in Azure Databricks. These capabilities complement the technical object hierarchy. They do not replace catalogs, schemas, tables or permissions.

## 1. Separate the two models

**Technical organization:** metastore > catalog > schema > table, view, volume, function or model.

**Business semantics:** Domains and Subdomains group assets by business purpose; Pages define governed business concepts; table Wikis document individual tables; tags classify assets; Metric Views define reusable KPIs; certification and deprecation communicate trust and lifecycle.

## 2. Proposed business taxonomy

| Domain | Subdomain | What belongs here |
|---|---|---|
| Corporate Learning | Learning Operations | Learners, courses, enrollments, learning events, feedback |
| Corporate Learning | Data Literacy | Data learning journeys, assessments and competency evidence, when added |
| Corporate Learning | AI Enablement | AI learning, usage adoption and outcome evidence, when added |

The five current CSVs belong primarily to Corporate Learning > Learning Operations. Do not tag current tables as AI Enablement merely because the project has an AI Enablement use case.

## 3. Pages

Pages are governed business concept documents for people and Genie One to use as authoritative context. Azure Databricks announced Genie Ontology general availability on November 9, 2026; verify the target workspace's Pages availability and required permissions before publishing.

Recommended initial Pages: Corporate Learning Overview, Learner, Course, Enrollment, Active Learner, Course Completion, Learning Engagement and Learning Feedback.

Each Page should include definition, purpose, scope, owner, steward, inclusion and exclusion rules, related assets, related metrics, examples and known limitations.

## 4. Table Wikis (Beta)

Wikis document an individual table's meaning, intended use and sources. They are distinct from Pages: a Wiki documents one table; a Page defines a business concept that can span many assets.

Use a consistent Wiki template:
- Table purpose and intended use.
- Business owner and technical steward.
- Grain and primary key.
- Source and upstream/downstream lineage.
- Column definitions and sensitive attributes.
- Refresh expectation.
- Quality rules and known limitations.
- Related Pages and Metric Views.

Azure Databricks currently documents Wiki support for managed, external, foreign and streaming tables. The feature is Beta and has availability/region limitations. Verify workspace availability before relying on it operationally.

## 5. Tags: classification versus certification

Suggested custom tag vocabulary, subject to enterprise policy:
- `business_domain=corporate_learning`
- `business_subdomain=learning_operations`
- `medallion_layer=bronze|silver|gold`
- `data_sensitivity=internal|confidential|restricted`
- `data_product=learning_analytics`

Tags support classification and discovery. They do not grant or deny access. Enforce access with Unity Catalog grants and, where needed, row filters and column masks.

Do not put `certified` or `deprecated` in a custom tag as a substitute for the native Databricks certification signal. Azure Databricks provides the managed system tag `system.certification_status` with documented values `certified` and `deprecated`. See the [Data Asset Certification Policy](data_asset_certification.md).

## 6. Metric Views

Metric Views are reusable semantic objects that define governed business KPIs. They are distinct from ordinary SQL views and are governed as Unity Catalog securable objects.

The repository includes [sql/20_metric_views.sql](../../sql/20_metric_views.sql):
- `mv_course_performance`: enrollment count, completed enrollment count, weighted completion rate, feedback count and feedback-count-weighted average rating.
- `mv_learning_engagement`: distinct event count, distinct active learners and recorded event minutes, with month, department and track dimensions.

The script uses `CREATE VIEW ... WITH METRICS LANGUAGE YAML`. Confirm Metric View support, required permissions and runtime in the target Azure workspace before execution. Current Azure documentation states Metric View creation is supported from Databricks Runtime 16.4, while individual YAML features may require later runtimes.

## 7. Certification and deprecation

Use the native `system.certification_status` tag only after the asset passes the approval criteria. The supported values are `certified` and `deprecated`, not maturity stages.

The candidate asset matrix, SQL examples and deprecation procedure are maintained in the [Data Asset Certification Policy](data_asset_certification.md).

## 8. Implementation runbook

Follow the [Unity Catalog Semantics Setup Runbook](unity_catalog_setup_runbook.md) to create Domains/Subdomains, Pages, table Wikis, classification tags and Metric Views, then verify and record the evidence.

## 9. Documentation references

- [Unity Catalog Semantics overview](https://learn.microsoft.com/en-us/azure/databricks/business-semantics/)
- [Create a Metric View](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/create)
- [Domains and Subdomains](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/domains)
- [Pages](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/pages)
- [Unity Catalog Wikis](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/wikis)
- [Mark data as certified or deprecated](https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog/)

Genie Ontology was announced as generally available on November 9, 2026. Table Wikis have a separate Beta lifecycle. Validate each capability independently in the target workspace. See the [Genie Ontology Operating Model](genie_ontology_operating_model.md).

## 10. Production-only business taxonomy assignment

For the Gaming & Academic Analytics workspace target, use Domains/Subdomains as the official business-discovery taxonomy for approved assets in the production Gold boundary. Do not assign the production association by default to Bronze, Silver, development Gold or operational objects.

Serving views and Metric Views may be associated when they expose approved Gold production data. Dashboards and Genie Spaces may be associated when they are governed business-consumption experiences based on those assets. They are not Gold tables; the association represents business context, not physical layer membership.

The catalog name `workspace` does not establish that an environment is production. Confirm the environment boundary before assigning production status or certification.

See [Gaming & Academic Workspace Migration Target](../architecture/gaming_academic_workspace_migration.md) and the [Genie Ontology Operating Model](genie_ontology_operating_model.md).
