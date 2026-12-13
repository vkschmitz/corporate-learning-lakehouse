# Azure Databricks deployment

This folder contains the starter deployment bundle for the Corporate Learning Lakehouse.

## Prerequisites

- Azure Databricks workspace with Unity Catalog enabled.
- Databricks CLI with Asset Bundles support.
- A principal allowed to create/use the target catalog, schemas and volume.
- Source CSVs uploaded to the governed landing volume.

## Setup

1. Review `sql/00_environment_setup.sql` and execute it with an authorized principal.
2. Upload the five files from `data/raw/` to `/Volumes/dev_learning/bronze/landing/raw/`.
3. From this folder, validate the bundle: `databricks bundle validate -t dev`.
4. Deploy: `databricks bundle deploy -t dev`.
5. Run: `databricks bundle run learning_lakehouse_pipeline -t dev`.
6. Review the quality results in `dev_learning.gold.data_quality_results`.
7. Run `sql/10_gold_consumption_views.sql` after successful pipeline completion.

## Pipeline sequence

01 Bronze ingestion > 02 Silver standardization > 03 Quality gates > 04 Gold models.

The bundle and notebooks are implementation artifacts, not evidence of a successful workspace deployment. Update `docs/delivery/implementation_status.md` only after a real run and validation.

## Security

Do not commit workspace tokens, client secrets, personal credentials or production data. Use Databricks authentication profiles, service principals and your organization's approved secret management.
