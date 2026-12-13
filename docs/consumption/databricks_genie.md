# Databricks Genie Readiness

## Purpose

Describe how the curated learning analytics model can support natural-language analytics through Databricks Genie.

## Prerequisites

1. A provisioned Databricks workspace and supported SQL warehouse/compute.
2. Curated Gold tables and validated Unity Catalog Metric Views.
3. Descriptions for tables, columns, dimensions and measures.
4. Explicit join relationships and verified SQL examples.
5. Access permissions aligned with data classification.
6. Evaluation questions and expected answers.

## Suggested Genie subject area

**Corporate Learning Analytics**

Potential assets:
- `dev_learning.gold.mv_course_performance`
- `dev_learning.gold.mv_learning_engagement`
- `dev_learning.gold.dim_course`
- `dev_learning.gold.dim_learner`
- `dev_learning.gold.fact_enrollment`

Prefer Metric Views for governed KPIs. Avoid adding redundant or poorly documented tables that introduce competing definitions.

## Example questions

- Which learning tracks had the most enrollments in the selected period?
- What is the weighted completion rate by department?
- Which courses have high enrollment but low completion?
- How does the feedback-weighted average rating vary by course level?
- Which departments have the highest share of active learners in a selected month?

## Guardrails

- Define active learner and completion rate explicitly.
- Require period context for trend questions.
- Do not sum distinct active learner counts across non-additive groups.
- Avoid unsupported conclusions about skill gains or productivity.
- Do not expose personal comments or learner-level data unless authorized.
- Validate generated SQL and results before treating answers as trusted.

## Evaluation

The [Genie Evaluation Set](genie_evaluation.md) contains 10 baseline questions, expected measures, synthetic expected totals, ambiguity tests and release criteria. The SQL regression queries are in [sql/40_metric_view_validation.sql](../../sql/40_metric_view_validation.sql).

## Implementation status

The evaluation set and expected baselines are committed. A Genie Space, generated SQL evaluation run and approved acceptance report are not currently available.
