# Azure Databricks deployment

The repository contains a starter Databricks Asset Bundle, SQL bootstrap scripts and four pipeline notebooks.

## Prerequisites

- Azure Databricks workspace with Unity Catalog enabled.
- Databricks CLI with Declarative Automation Bundles support.
- An authenticated CLI profile targeting the intended workspace.
- A principal allowed to create/use the target catalog, schemas and volume.
- Source CSVs uploaded to the governed landing volume.

## Setup

1. From the repository root, review and execute `sql/00_environment_setup.sql` with an authorized principal.
2. Upload the five files from `data/raw/` to `/Volumes/dev_learning/bronze/landing/raw/`.
3. Authenticate Databricks CLI to the intended workspace using your organization's approved method.
4. Validate the bundle from the repository root: `databricks bundle validate -t dev`.
5. Deploy: `databricks bundle deploy -t dev`.
6. Run: `databricks bundle run learning_lakehouse_pipeline -t dev`.
7. Review `dev_learning.gold.data_quality_results` and the job run output.
8. Run `sql/10_gold_consumption_views.sql` and `sql/20_metric_views.sql` after the Gold tables exist and workspace feature requirements are confirmed.

## Pipeline sequence

01 Bronze ingestion > 02 Silver standardization > 03 Quality gates > 04 Gold models.

The job is defined in `databricks/resources/learning_pipeline.job.yml`. The bundle root configuration is `databricks.yml`.

## Important implementation boundaries

- The starter ingestion notebook uses full refresh and overwrites Bronze tables. It is not an incremental/CDC pattern.
- The pipeline is designed for the synthetic CSV sample, not production learner data.
- Metric Views require supported workspace/runtime capabilities and permissions.
- Domains, Subdomains, Pages and table Wikis are configured through Unity Catalog Semantics experiences and governed workspace capabilities. Follow [the setup runbook](../docs/governance/unity_catalog_setup_runbook.md).
- Certification status must be applied only after the separate evidence and approval workflow.

The bundle and notebooks are committed implementation artifacts, not evidence of a successful workspace deployment. Update [Implementation Status](../docs/delivery/implementation_status.md) only after a real run and validation.

## Security

Do not commit workspace tokens, client secrets, personal credentials or production data. Use Databricks authentication profiles, service principals and approved secret management. Restrict access to learner identifiers and free-text feedback.
