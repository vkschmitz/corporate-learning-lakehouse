# SQL assets

Run scripts in order, using an authorized Azure Databricks SQL warehouse or notebook.

| File | Purpose | Prerequisite |
|---|---|---|
| [00_environment_setup.sql](00_environment_setup.sql) | Create development catalog, Bronze/Silver/Gold schemas and landing volume | Catalog creation privileges |
| [10_gold_consumption_views.sql](10_gold_consumption_views.sql) | Create ordinary SQL consumption views | Successful pipeline run |
| [20_metric_views.sql](20_metric_views.sql) | Create Unity Catalog Metric Views with governed fields and measures | Gold tables exist; Metric Views supported by workspace/runtime |
| [30_classification_tags.sql](30_classification_tags.sql) | Apply business domain, subdomain, Medallion layer and data product tags | Bronze, Silver and Gold tables exist; tag privileges |
| [40_metric_view_validation.sql](40_metric_view_validation.sql) | Validate Metric View results against synthetic baseline totals | Metric Views created successfully |

Important distinctions:
- Ordinary SQL views and Metric Views are different object types.
- Metric View measures must be queried using `MEASURE()`.
- Object tags are metadata, not access controls.
- The native certification status is not applied by the classification-tag script.
- Verify runtime, privileges and feature availability before execution.
