# Data and Pipeline Observability

## Purpose

Observability makes data pipeline behavior, freshness and quality visible to the team responsible for operating the platform.

## Minimum operational signals

| Signal | Description |
|---|---|
| run_id | Unique identifier for each pipeline execution |
| pipeline_name | Name of the executed workflow |
| layer | Bronze, Silver, Gold or quality |
| started_at / completed_at | Execution timestamps |
| status | Success, failed, partial or skipped |
| input_rows / output_rows | Row counts processed |
| rejected_rows | Records rejected or quarantined |
| source_freshness | Age of the latest source data |
| quality_failures | Number of failed critical rules |
| error_summary | Sanitized diagnostic message |

## Operational expectations

- Every run should be traceable to its source and code version.
- Failed critical quality checks should prevent invalid data from being published.
- Freshness objectives must be agreed with business consumers.
- Alerts should identify the owner and the action required.
- Logs must not expose sensitive learner information.

## Suggested observability tables

- ops_pipeline_run
- ops_dataset_freshness
- ops_quality_result
- ops_pipeline_issue

These are proposed logical tables, not existing tables in the current repository.

## Implementation status

Observability design documented. No monitoring tables, alerting configuration or executed pipeline logs are committed.
