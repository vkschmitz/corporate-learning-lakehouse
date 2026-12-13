# SQL assets

Run scripts in order, using an authorized Azure Databricks SQL warehouse or notebook.

| File | Purpose | Prerequisite |
|---|---|---|
| [00_environment_setup.sql](00_environment_setup.sql) | Create development catalog, Bronze/Silver/Gold schemas and landing volume | Catalog creation privileges |
| [10_gold_consumption_views.sql](10_gold_consumption_views.sql) | Create ordinary SQL consumption views | Successful pipeline run |
| [20_metric_views.sql](20_metric_views.sql) | Create Unity Catalog Metric Views with governed fields and measures | Gold tables exist; Metric Views supported by workspace/runtime |

Important: ordinary SQL views and Metric Views are different object types. The `20_metric_views.sql` script uses `WITH METRICS LANGUAGE YAML`. Verify the target Azure Databricks runtime and feature availability before execution.
