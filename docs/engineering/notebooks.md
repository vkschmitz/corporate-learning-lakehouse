# Databricks Notebook Plan

## Current status

The `notebooks/` directory does not currently contain executable notebooks. The sequence below is the proposed implementation plan. Notebook names are recommendations and should only be treated as implemented after the corresponding files and execution evidence are committed.

## Proposed notebook sequence

| Order | Proposed notebook | Responsibility | Inputs | Outputs |
|---|---|---|---|---|
| 01 | 01_bronze_learning_ingestion | Read source CSVs, add ingestion metadata and write Bronze Delta tables | data/raw/*.csv | bronze_* |
| 02 | 02_silver_learning_standardization | Parse types, standardize columns and validate relationships | bronze_* | silver_* |
| 03 | 03_learning_quality_checks | Execute technical and business quality rules | silver_* | quality results |
| 04 | 04_gold_learning_marts | Build dimensions, facts and learning marts | silver_* | gold_* |
| 05 | 05_learning_metrics | Publish governed metric datasets and aggregates | gold_* | mart_* |
| 06 | 06_observability_metrics | Record pipeline runs, row counts, freshness and failures | pipeline metadata | observability tables |
| 07 | 07_semantic_layer | Define reusable business measures and descriptions | gold_* | semantic definitions |
| 08 | 08_genie_readiness | Prepare curated datasets, verified queries and Genie instructions | semantic layer | Genie configuration assets |

## Execution conventions

- Parameterize catalog, schema, environment and source location.
- Make ingestion idempotent where the source and load pattern permit it.
- Record run identifiers and processing timestamps.
- Fail clearly when required columns or key constraints are violated.
- Keep transformation logic separate from dashboard-specific presentation logic.
- Store secrets in approved secret management, never in notebooks or Git.

## Suggested naming

Use lowercase snake_case for notebooks, tables, columns and files. Use a consistent catalog and schema convention, for example `<catalog>.learning_bronze`, `<catalog>.learning_silver` and `<catalog>.learning_gold`. The final naming convention should be confirmed when the Databricks workspace is available.
