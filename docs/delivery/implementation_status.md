# Implementation Status and Evidence

This page distinguishes assets currently present in the repository from proposed architecture, governance policy and future implementation.

## Present in the repository

| Component | Evidence | Status |
|---|---|---|
| Synthetic learner source | data/raw/users.csv | Present |
| Synthetic course source | data/raw/courses.csv | Present |
| Synthetic enrollment source | data/raw/enrollments.csv | Present |
| Synthetic learning event source | data/raw/learning_events.csv | Present |
| Synthetic feedback source | data/raw/feedback.csv | Present |
| Business and architecture documentation | docs/ | Present as design documentation |
| Governance operating model | docs/governance/data_governance.md | Documented, not deployed |
| Unity Catalog Semantics design | docs/governance/unity_catalog_semantics.md | Documented, not deployed |
| Asset certification policy | docs/governance/data_asset_certification.md | Documented, not applied to live assets |

## Not present in the current repository snapshot

| Component | Status |
|---|---|
| Executable Databricks notebooks | Not committed |
| PySpark ingestion and transformation code | Not committed |
| Delta Bronze, Silver or Gold tables | Not deployed or evidenced |
| Automated data quality tests | Not committed |
| Pipeline observability implementation | Not committed |
| SQL model files under sql/ | Not committed |
| Dashboard definitions or deployed dashboards | Not committed |
| Unity Catalog configuration | Not committed or deployed |
| Domains and Subdomains configuration | Not committed or deployed |
| Pages and table Wikis configuration | Not committed or deployed |
| Governed tags and Metric Views | Not committed or deployed |
| Native `system.certification_status` tags | Not applied; no project asset is certified |
| Databricks Genie Space configuration | Not committed or deployed |
| Azure infrastructure and Terraform | Not committed |

## Certification status boundary

The certification policy defines eligibility criteria, a proposed internal approval workflow and candidate Gold assets. The names in the policy are target-model proposals, not existing tables. The native Databricks system tag has not been applied. A documented policy must not be represented as a certified data product or a deployed Unity Catalog control.

## Evidence standard

A component should move to Implemented only when the repository contains the relevant code or configuration and the project includes reproducible execution evidence, such as test results, screenshots, run metadata or documented deployment steps.

A data asset should move to Certified only after the criteria in [Data Asset Certification and Deprecation Policy](../governance/data_asset_certification.md) are met and the native system tag is applied in the target workspace.

## Suggested delivery increments

1. Source contracts and schema validation.
2. Bronze ingestion with metadata and repeatable loads.
3. Silver transformations with referential integrity checks.
4. Gold dimensional model and metric marts.
5. Automated quality tests and observability.
6. Business metadata, Pages and table Wikis.
7. Metric Views and BI dashboards.
8. Certification approval and native system tags.
9. Genie configuration and evaluation.
10. Governance and infrastructure automation.

Update this page whenever implementation status changes.
