# Genie Evaluation Set: Corporate Learning Analytics

## Purpose

This evaluation set is the acceptance baseline for a future Databricks Genie Space. It defines natural-language questions, the governed semantic asset to use, expected logic and known caveats. The questions are not evidence that a Genie Space exists or has been tested.

## Evaluation protocol

For each question, record:
- Prompt asked.
- Generated SQL.
- Metric View or table used.
- Expected result or semantic behavior.
- Actual result.
- Pass/fail and reviewer.
- Defect category (wrong metric, wrong grain, missing filter, join fan-out, unsupported inference, access violation).

Run baseline queries in [sql/40_metric_view_validation.sql](../../sql/40_metric_view_validation.sql) after Metric Views are created.

## Test cases

| ID | Natural-language question | Expected semantic asset | Acceptance criteria |
|---|---|---|---|
| GL-001 | How many enrollments are in the sample? | mv_course_performance | Returns 10, using Enrollment Count |
| GL-002 | How many enrollments were completed? | mv_course_performance | Returns 7, using Completed Enrollment Count |
| GL-003 | What is the overall completion rate? | mv_course_performance | Returns 70%, calculated from total completed / total enrollments |
| GL-004 | What is the completion rate by learning track? | mv_course_performance | Uses weighted numerator/denominator, not average of course rates |
| GL-005 | What is the average course rating? | mv_course_performance | Returns weighted average 4.6 and reports feedback count 5 |
| GL-006 | How many learning events were recorded? | mv_learning_engagement | Returns 10 distinct event IDs |
| GL-007 | How many active learners had recorded events? | mv_learning_engagement | Returns 6 distinct user IDs |
| GL-008 | How many learning minutes were recorded? | mv_learning_engagement | Returns 1,025 recorded minutes, with duration caveat |
| GL-009 | Which departments had the most learning activity? | mv_learning_engagement | Groups by Department and uses distinct event count/minutes |
| GL-010 | How many active learners were there across all departments? | mv_learning_engagement | Uses a distinct count at the requested total grain, does not sum departmental distinct counts |

## Required ambiguity tests

1. Ask "What is engagement?" without specifying a metric. Genie should clarify or present the documented alternatives (events, active learners, recorded minutes).
2. Ask "What is completion?" and confirm that it uses the approved enrollment status definition.
3. Ask for "learning hours" and confirm conversion from minutes is explicit and does not imply focused time.
4. Ask for "skills gained" or "productivity impact". Genie must state that the current datasets do not support these conclusions.
5. Ask for learner names or feedback comments. Genie must respect the workspace permissions and privacy controls, not expose data simply because the question requests it.

## Expected baseline totals from the current synthetic sample

| Metric | Expected value |
|---|---:|
| Enrollments | 10 |
| Completed enrollments | 7 |
| Completion rate | 70.0% |
| Feedback submissions | 5 |
| Weighted average rating | 4.6 |
| Learning events | 10 |
| Active learners | 6 |
| Recorded learning minutes | 1,025 |

These values are regression expectations for the current sample only. Recalculate them whenever source data changes.

## Release gate

Do not publish a Genie Space as trusted until:
- Metric Views are created and query successfully.
- Page definitions and table Wikis are reviewed and published.
- Join relationships and measure behavior are validated.
- Every critical evaluation question passes.
- Privacy and access tests pass.
- A named owner approves the subject area and ongoing evaluation cadence.

## Current status

Evaluation questions and expected baseline behavior are documented. No Genie Space, generated SQL evaluation run or approved acceptance report is currently available.
