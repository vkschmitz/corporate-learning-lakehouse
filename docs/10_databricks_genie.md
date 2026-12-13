# Databricks Genie Readiness

## Purpose

Describe how the curated learning analytics model can support natural-language analytics through Databricks Genie.

## Prerequisites

1. A provisioned Databricks workspace and SQL warehouse.
2. Curated Gold or semantic tables with stable schemas.
3. Descriptions for tables, columns, dimensions and measures.
4. Explicit join relationships and verified SQL examples.
5. Access permissions aligned with data classification.
6. Evaluation questions and expected answers.

## Suggested Genie subject area

**Corporate Learning Analytics**

Potential tables:
- mart_learning_engagement
- mart_course_performance
- mart_learning_funnel
- dim_learner
- dim_course

## Example questions

- Which learning tracks had the most enrollments in the selected period?
- What is the completion rate by department?
- Which courses have high enrollment but low completion?
- How does feedback vary by course level?
- Which departments have the highest share of active learners?

## Guardrails

- Define active learner and completion rate explicitly.
- Require period context for trend questions.
- Avoid unsupported conclusions about skill gains or productivity.
- Do not expose personal comments or learner-level data unless authorized.
- Validate generated SQL and results before treating answers as trusted.

## Evaluation

Maintain a test set with question, expected SQL logic, expected result and evaluation status. Include ambiguous questions, missing filters and edge cases such as zero enrollments.

## Implementation status

This document describes readiness requirements. A Genie Space, configuration, verified query set and evaluation results are not currently committed or deployed.
