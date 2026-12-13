# Implementation Status and Evidence

This page distinguishes code committed to GitHub from components actually executed or deployed in Azure Databricks.

## Present in the repository

| Component | Evidence | Status |
|---|---|---|
| Synthetic source CSVs | data/raw/*.csv | Present |
| Business, architecture and governance documentation | docs/ | Documented |
| Asset certification policy | docs/governance/data_asset_certification.md | Documented, not applied |
| Unity Catalog Semantics runbook | docs/governance/unity_catalog_setup_runbook.md | Documented, not executed |
| Unity Catalog Page drafts | docs/governance/pages/ | Draft content, not published |
| Table Wiki drafts | docs/governance/table_wikis/ | Draft content, not published |
| Environment bootstrap SQL | sql/00_environment_setup.sql | Committed, not executed |
| Gold consumption SQL views | sql/10_gold_consumption_views.sql | Committed, not executed |
| Unity Catalog Metric View definitions | sql/20_metric_views.sql | Committed, not executed |
| Classification tag SQL | sql/30_classification_tags.sql | Committed, not executed |
| Metric View validation queries | sql/40_metric_view_validation.sql | Committed, not executed |
| Bronze ingestion notebook | notebooks/01_bronze_ingestion.py | Committed, not executed |
| Silver standardization notebook | notebooks/02_silver_standardization.py | Committed, not executed |
| Data quality notebook | notebooks/03_quality_checks.py | Committed, not executed |
| Gold modeling notebook | notebooks/04_gold_models.py | Committed, not executed |
| Local source contract tests and notebook syntax check | tests/ and notebooks/ | Passed in GitHub Actions run [#54](https://github.com/vkschmitz/corporate-learning-lakehouse/actions/runs/49123908878) |
| GitHub Actions workflow | .github/workflows/quality-checks.yml | Executed successfully, run [#64](https://github.com/vkschmitz/corporate-learning-lakehouse/actions/runs/49124023189) |
| Databricks Asset Bundle job | databricks.yml and databricks/resources/ | Committed, bundle validation/deployment pending |
| Genie evaluation set | docs/consumption/genie_evaluation.md | Draft acceptance criteria, not executed |

## Not yet evidenced as deployed

| Component | Status |
|---|---|
| Azure Databricks catalog, schemas and landing volume | Not created/evidenced |
| Bronze, Silver and Gold Delta tables | Not created/evidenced |
| Successful end-to-end Databricks job run | Not evidenced |
| Persisted quality results from a workspace run | Not evidenced |
| SQL consumption views and Metric Views | Not created/evidenced |
| Unity Catalog Domains and Subdomains | Not configured/evidenced |
| Pages and table Wikis | Not published/evidenced |
| Custom classification tags | Not applied/evidenced |
| Native `system.certification_status` tags | Not applied; no project asset is certified |
| Databricks Genie Space | Not configured/evidenced |
| Production-grade incremental ingestion, quarantine and monitoring | Not implemented |
| Azure infrastructure and Terraform | Not committed |

## Certification boundary

The certification policy defines eligibility criteria, an internal approval workflow and candidate assets. Candidate names are target-model proposals. The native Databricks system tag has not been applied. A documented policy or committed notebook must not be represented as a certified data product or deployed Unity Catalog control.

## Evidence standard

Move a component to **Implemented** only when the repository contains the relevant code/configuration and there is reproducible evidence, such as:
- successful GitHub Actions run;
- successful Databricks bundle validation and deployment;
- successful Databricks job run with run URL and output;
- table and schema verification queries;
- quality results and test evidence;
- screenshots or export of configured governance metadata.

A data asset moves to **Certified** only after the policy criteria are met, owner approval is recorded and the native system tag is applied in the target workspace.

## Next delivery increments

1. Configure Databricks CLI authentication and validate the bundle.
2. Create catalog, schemas and landing volume.
3. Upload synthetic source CSVs and run the pipeline.
4. Validate quality results and Gold row counts.
5. Configure business semantics, access and metadata.
6. Query Metric Views and validate measure aggregation.
7. Configure dashboards and Genie, then execute the evaluation set.
8. Apply certification only to approved assets.
9. Add production controls: incremental ingestion, quarantine, observability, CI/CD and infrastructure automation.

## Gaming & Academic workspace migration

The target schema-per-layer design and migration controls are documented in [Gaming & Academic Workspace Migration Target](../architecture/gaming_academic_workspace_migration.md). The live workspace inventory and proposed schema moves were reported during the working session, but this repository update is documentation only. It does not verify that schemas were created, tables/views moved or recreated, notebooks edited, dashboards updated, or the Genie Space reconfigured.

Update this section only after workspace evidence is available. In particular, verify the catalog's environment boundary before describing `workspace.learning_gold` as production Gold or associating production Domains/Subdomains.
