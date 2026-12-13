# Bronze Layer: Learning Data Ingestion

## Purpose

Define the ingestion contract for the synthetic corporate learning source files. The repository currently stores CSV source samples under `data/raw/`; no executable Databricks ingestion notebook is committed yet.

## Inputs

| File | Expected grain | Key |
|---|---|---|
| users.csv | One learner | user_id |
| courses.csv | One course | course_id |
| enrollments.csv | One enrollment | enrollment_id |
| learning_events.csv | One event | event_id |
| feedback.csv | One feedback record | feedback_id |

## Bronze responsibilities

- preserve source columns and source values;
- add ingestion metadata;
- record source file and batch identifier;
- retain enough information to replay and investigate a load;
- avoid business transformations and metric calculations.

## Recommended metadata

| Column | Meaning |
|---|---|
| _ingested_at | UTC timestamp when the record was ingested |
| _source_file | Source file name |
| _source_system | Logical source system, for example synthetic_lms |
| _batch_id | Unique ingestion execution identifier |
| _record_hash | Optional hash for change detection |

## Target table naming

Use a dedicated Bronze schema, for example `<catalog>.learning_bronze.users`, `courses`, `enrollments`, `learning_events` and `feedback`.

## Controls

- validate required files and headers;
- record source row counts;
- reject or quarantine malformed records;
- avoid logging personal values in operational logs;
- document whether a load is full refresh or incremental.

## Implementation status

Design documented. Executable ingestion code and Delta tables are not present in this repository snapshot.
