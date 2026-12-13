# Bronze Layer: Learning Data Ingestion

## Purpose

Ingest the five synthetic corporate learning CSV files into Unity Catalog Delta tables while preserving source values and recording ingestion metadata.

## Inputs and grain

| File | Expected grain | Primary key |
|---|---|---|
| users.csv | One learner | user_id |
| courses.csv | One course | course_id |
| enrollments.csv | One enrollment | enrollment_id |
| learning_events.csv | One event | event_id |
| feedback.csv | One feedback record | feedback_id |

## Implemented starter artifact

The repository contains [notebooks/01_bronze_ingestion.py](../../notebooks/01_bronze_ingestion.py). It reads CSV files from the governed Unity Catalog Volume, adds `_ingested_at`, `_source_file`, `_source_system` and `_batch_id`, and writes Delta tables to the Bronze schema.

The starter notebook supports **full refresh only** and overwrites each Bronze table. This is deliberate for a small, reproducible synthetic dataset. It is not an incremental or CDC design.

## Landing location

Upload source files to:

```text
/Volumes/dev_learning/bronze/landing/raw/
```

Expected files: `users.csv`, `courses.csv`, `enrollments.csv`, `learning_events.csv` and `feedback.csv`.

Create the catalog, schemas and landing volume using [sql/00_environment_setup.sql](../../sql/00_environment_setup.sql).

## Bronze metadata

| Column | Meaning |
|---|---|
| _ingested_at | UTC timestamp when the record was ingested |
| _source_file | Source file name |
| _source_system | Logical source system, synthetic_lms |
| _batch_id | Unique ingestion execution identifier |

## Operational controls and limitations

- Required files and primary-key columns must exist.
- CSV parsing uses FAILFAST mode.
- Record source row counts and batch identifiers.
- Do not log personal values in operational logs.
- Do not treat the full-refresh pattern as production incremental ingestion.
- Add schema evolution, source versioning, deduplication and quarantine before production use.

## Status

Starter notebook committed. Workspace execution and Delta table creation have not yet been evidenced. See [Implementation Status](../delivery/implementation_status.md).
