# Databricks notebooks

Executable starter notebooks are committed in this directory:

1. `01_bronze_ingestion.py`: full-refresh CSV ingestion to Bronze Delta.
2. `02_silver_standardization.py`: typed and standardized Silver entities.
3. `03_quality_checks.py`: blocking quality gates and persisted results.
4. `04_gold_models.py`: dimensions, facts and analytical marts.

The notebooks are source artifacts. They have not been executed in a Databricks workspace yet. See [engineering notebook documentation](../docs/engineering/notebooks.md) and [deployment instructions](../databricks/README.md).
