# Data Quality Framework

## Purpose

Define validation rules that protect the reliability of learning analytics. Quality results should be recorded with rule identifier, execution time, affected dataset, issue count and status.

## Quality dimensions and starter rules

| Dimension | Rule | Severity |
|---|---|---|
| Completeness | Required primary keys are not null | Error |
| Uniqueness | Primary keys are unique within each entity | Error |
| Validity | rating is within the documented scale 1 to 5 | Error |
| Validity | duration_hours and duration_minutes are non-negative | Error |
| Referential integrity | enrollment user_id and course_id exist | Error |
| Referential integrity | event and feedback references resolve | Error |
| Consistency | completed enrollment has a completion_date | Error or review, depending on source contract |
| Consistency | completion_date is not earlier than enrollment_date | Error |
| Domain conformity | enrollment status belongs to the approved list | Error |
| Timeliness | source freshness meets the agreed refresh expectation | Warning |

## Quality result schema

Recommended fields:
- check_id
- dataset_name
- rule_name
- quality_dimension
- severity
- records_evaluated
- issue_count
- status
- checked_at
- run_id

## Operating model

1. Data owner approves business rules and acceptable thresholds.
2. Technical steward implements and maintains checks.
3. Failed critical checks block publication to Gold.
4. Warnings are visible to consumers with documented exceptions.
5. Repeated failures create an issue with an owner and target resolution date.

## Important distinction

A quality check can establish structural validity, not that a metric is meaningful or that a learning intervention was effective.

## Implementation status

Rules and operating approach documented. Automated tests and a persisted quality results table are not present yet.
