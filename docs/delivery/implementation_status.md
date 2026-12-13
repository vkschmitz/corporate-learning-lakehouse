# Implementation Status and Evidence

This page distinguishes code committed to GitHub from components actually executed or deployed in Azure Databricks.

## Present in the repository

| Component | Evidence | Status |
|---|---|---|
| Synthetic source CSVs | data/raw/*.csv | Present |
| Business, architecture and governance documentation | docs/ | Documented |
| Cross-platform asset inventory register | docs/architecture/asset_inventory.md | Template and reported inventory; live reconciliation pending |
| Asset certification policy | docs/governance/data_asset_certification.md | Documented, not applied |
| Unity Catalog Semantics runbook | docs/governance/unity_catalog_setup_runbook.md | Documented, not executed |
| Genie Ontology operating model | docs/governance/genie_ontology_operating_model.md | Documented against current GA product model; workspace configuration not evidenced |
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
| Corporate Learning Genie evaluation set | docs/consumption/genie_evaluation.md | Baseline criteria documented; execution not evidenced |
| Gaming & Academic Genie troubleshooting and evaluation guidance | docs/consumption/databricks_genie.md and docs/consumption/genie_evaluation.md | Documented from user-reported warning; live remediation not verified |

## Not yet evidenced as deployed

| Component | Status |
|---|---|
| Corporate Learning Azure Databricks catalog, schemas and landing volume | Not created/evidenced in this repository |
| Corporate Learning Bronze, Silver and Gold Delta tables | Not created/evidenced in this repository |
| Successful end-to-end Corporate Learning Databricks job run | Not evidenced |
| Persisted Corporate Learning quality results from a workspace run | Not evidenced |
| Corporate Learning SQL consumption views and Metric Views | Not created/evidenced |
| Corporate Learning Unity Catalog Domains and Subdomains | Not configured/evidenced |
| Corporate Learning Pages and table Wikis | Not published/evidenced |
| Corporate Learning custom classification tags | Not applied/evidenced |
| Native `system.certification_status` tags | Not applied; no project asset is certified |
| Corporate Learning Genie Agent | Not configured/evidenced |
| Genie Ontology modeled knowledge (Domains, Pages, Metric Views and certification signals) | Not configured/evidenced as a complete workspace implementation |
| Production-grade incremental ingestion, quarantine and monitoring | Not implemented |
| Azure infrastructure and Terraform | Not committed |

### Gaming & Academic workspace-reported state

| Component | Reported state | Evidence status |
|---|---|---|
| Gaming Academic Performance Assistant | User reports that the Genie Agent was created | Workspace configuration not independently inspected |
| Serverless Starter Warehouse | Reported as the selected warehouse | Permissions and execution not independently validated |
| Five `workspace.learning_analytics.dashboard_*` references | Genie warning says these identifiers do not exist | Stale references reported; replacement mapping pending |
| Target schemas `learning_bronze`, `learning_silver`, `learning_gold`, `learning_serving`, `learning_ops` | Documented as migration target | Actual creation and migration not evidenced |
| Eight Gaming & Academic notebooks | Reported in Workspace | Export and Git versioning pending |
| Gaming & Academic Metric View and dashboards | Reported as workspace assets | Exact definitions, locations and validation pending |
| Monthly comparison request | Genie returned a processing error | Root cause not established; date-dimension support must be checked |

The reported Gaming & Academic Agent is distinct from the Corporate Learning Genie evaluation baseline. Do not mark the Gaming migration complete until the sources, schema mapping, dashboard dependencies and evaluation results have been verified.

## Certification boundary

The certification policy defines eligibility criteria, an internal approval workflow and candidate assets. Candidate names are target-model proposals. The native system tag has not been applied. A documented policy or committed notebook must not be represented as a certified data product or deployed Unity Catalog control.

## Evidence standard

Move a component to **Implemented** only when the repository contains the relevant code/configuration and there is reproducible evidence, such as:
- successful GitHub Actions run;
- successful Databricks bundle validation and deployment;
- successful Databricks job run with run URL and output;
- table and schema verification queries;
- quality results and test evidence;
- screenshots or export of configured governance metadata;
- Genie evaluation records with generated SQL, actual result, expected result and reviewer.

A data asset moves to **Certified** only after the policy criteria are met, owner approval is recorded and the native system tag is applied in the target workspace.

## Next delivery increments

1. Reconcile the Gaming & Academic live inventory with the [Asset Inventory](../architecture/asset_inventory.md).
2. Resolve the five reported stale Genie references by verifying exact resource types and locations; do not mechanically rename schemas.
3. Inspect whether Gaming & Academic data contains a valid observation date before enabling monthly trend questions.
4. Export and review the eight Gaming & Academic notebooks, Metric View definition, SQL and dashboard assets; confirm data redistribution rights before committing extracts.
5. Configure Databricks CLI authentication and validate the Corporate Learning Asset Bundle.
6. Create the Corporate Learning catalog, schemas and landing volume.
7. Upload synthetic source CSVs and run the Corporate Learning pipeline.
8. Validate quality results and Gold row counts.
9. Configure business semantics, access and metadata.
10. Validate Genie Ontology and model critical business definitions as Pages and Metric Views rather than relying only on learned snippets.
11. Query Metric Views and validate measure aggregation.
12. Configure dashboards and Genie Agents, then execute the evaluation set.
13. Apply certification only to approved assets.
14. Add production controls: incremental ingestion, quarantine, observability, CI/CD and infrastructure automation.

## Gaming & Academic workspace migration

The target schema-per-layer design and migration controls are documented in [Gaming & Academic Workspace Migration Target](../architecture/gaming_academic_workspace_migration.md). The live workspace inventory and proposed schema moves were reported during the working session, but this repository update is documentation only. It does not verify that schemas were created, tables/views moved or recreated, notebooks edited, dashboards updated, or the Genie Agent reconfigured.

Update this section only after workspace evidence is available. In particular, verify the catalog's environment boundary before describing `workspace.learning_gold` as production Gold or associating production Domains/Subdomains.
