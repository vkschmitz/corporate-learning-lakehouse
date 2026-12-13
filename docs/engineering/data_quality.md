# Data Quality Framework

## Purpose

Protect the reliability of learning analytics with executable checks, persisted results and clear publication gates.

## Implemented starter artifact

[notebooks/03_quality_checks.py](../../notebooks/03_quality_checks.py) runs after Silver standardization. It evaluates primary-key completeness and uniqueness, foreign-key integrity, rating range, non-negative durations, enrollment status domain and completion-date consistency.

Results are appended to `<catalog>.gold.data_quality_results` with run ID, check ID, dataset, rule, severity, evaluated record count, issue count, status and timestamp.

Critical failures raise an exception and stop the Databricks job before Gold publication.

## Starter rules

| Dimension | Rule | Severity |
|---|---|---|
| Completeness and uniqueness | Primary key is non-null and unique | Error |
| Validity | Rating is between 1 and 5 | Error |
| Validity | Durations are non-negative | Error |
| Referential integrity | User and course references resolve | Error |
| Consistency | Completed enrollment has completion_date | Error |
| Consistency | completion_date is not before enrollment_date | Error |
| Domain conformity | Enrollment status is approved | Error |

## Test layers

1. Local source contract tests validate the CSV files before ingestion.
2. Databricks quality checks validate typed Silver tables and relationships.
3. Future production controls should add freshness, schema drift, volume anomalies, accepted thresholds, quarantine and trend monitoring.

## Operating model

1. Data owner approves business rules and acceptable thresholds.
2. Technical steward implements and maintains checks.
3. Failed critical checks block Gold publication.
4. Warnings and exceptions are visible to consumers.
5. Repeated failures create an issue with an owner and target resolution date.

A quality check can establish structural validity, not that a metric is meaningful or that a learning intervention was effective.

## Status

Local test code and a Databricks quality notebook are committed. CI and workspace execution results must be confirmed from actual workflow/job runs before this control is considered operational.
