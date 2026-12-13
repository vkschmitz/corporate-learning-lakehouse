# Silver Layer: Standardization and Validation

## Purpose

Convert Bronze source records into consistent, typed, analytics-ready entities while preserving traceability.

## Implemented starter artifact

[notebooks/02_silver_standardization.py](../../notebooks/02_silver_standardization.py) standardizes the five Bronze entities and writes Delta tables to `dev_learning.silver`.

## Target entities and transformations

| Entity | Key transformations |
|---|---|
| users | Trim text, parse created_at as DATE |
| courses | Trim text, cast duration_hours to DECIMAL, parse created_at |
| enrollments | Normalize status, parse enrollment_date and completion_date |
| learning_events | Normalize event_type, parse event_timestamp, cast duration |
| feedback | Cast rating to INT, parse submitted_at, preserve comment in Silver |

## Relationship rules

- enrollments.user_id references users.user_id.
- enrollments.course_id references courses.course_id.
- learning_events.user_id and course_id reference valid entities.
- feedback.user_id and course_id reference valid entities.

These relationships are checked by [notebooks/03_quality_checks.py](../../notebooks/03_quality_checks.py), which runs after Silver publication and blocks Gold publication on critical failures.

## Semantic safeguards

A learning event is not automatically a unique learner or a completed course. Completion is sourced from normalized enrollment status and completion_date. Event records provide supporting activity evidence.

## Privacy

The feedback comment is retained in Silver for traceability, but it is intentionally excluded from the Gold fact table in the starter model. Apply restricted access to raw and Silver data, learner names and free-text fields according to the organization's privacy classification.

## Status

Starter transformation notebook committed. Workspace execution and Delta table creation have not yet been evidenced.
