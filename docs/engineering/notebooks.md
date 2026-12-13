# Databricks Notebooks and Pipeline

## Implemented starter sequence

| Order | Notebook | Responsibility | Output |
|---|---|---|---|
| 01 | [01_bronze_ingestion.py](../../notebooks/01_bronze_ingestion.py) | Read CSVs, add ingestion metadata, write Bronze Delta | bronze tables |
| 02 | [02_silver_standardization.py](../../notebooks/02_silver_standardization.py) | Cast, normalize and publish typed entities | silver tables |
| 03 | [03_quality_checks.py](../../notebooks/03_quality_checks.py) | Run blocking quality and relationship checks | gold.data_quality_results |
| 04 | [04_gold_models.py](../../notebooks/04_gold_models.py) | Build dimensions, facts and marts | gold tables and marts |

## Deployment orchestration

The repository includes a Databricks Asset Bundle configuration at the repository root (`databricks.yml`) and a job definition under `databricks/resources/`.

From the repository root:

```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run learning_lakehouse_pipeline -t dev
```

See [Databricks deployment instructions](../../databricks/README.md).

## Execution conventions

- Parameterize catalog and source location.
- Keep credentials out of source control.
- Execute quality checks before Gold publication.
- Record run IDs and processing timestamps.
- Keep transformation logic separate from dashboard presentation.
- Treat the current ingestion as full refresh only.

## Limitations

The code is a starter implementation for the synthetic dataset. It has not been executed in a Databricks workspace in this repository's current evidence state. Incremental ingestion, schema evolution, quarantine, production monitoring, automated deployment and full access-control configuration remain future work.
