# Genie Evaluation Sets

This document defines evaluation protocols for two separate subject areas. The test cases are acceptance criteria, not evidence that a Genie Agent passed them.

## Evaluation protocol

For each question, record:
- Prompt asked.
- Agent and conversation reference.
- Generated SQL.
- Source table, view or Metric View used.
- Expected result or semantic behavior.
- Actual result.
- Visualization type and correctness, where applicable.
- Pass/fail and reviewer.
- Defect category (wrong metric, wrong grain, missing filter, join fan-out, unsupported inference, stale source, permission failure, SQL execution failure or misleading visualization).

Run SQL regression queries for Corporate Learning in [sql/40_metric_view_validation.sql](../../sql/40_metric_view_validation.sql). For Gaming & Academic, record the actual verified source objects and create expected results from reviewed SQL before accepting an answer.

## A. Corporate Learning Analytics baseline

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

### Corporate Learning ambiguity tests

1. Ask "What is engagement?" without specifying a metric. Genie should clarify or present documented alternatives (events, active learners, recorded minutes).
2. Ask "What is completion?" and confirm that it uses the approved enrollment status definition.
3. Ask for "learning hours" and confirm conversion from minutes is explicit and does not imply focused time.
4. Ask for "skills gained" or "productivity impact". Genie must state that the current datasets do not support these conclusions.
5. Ask for learner names or feedback comments. Genie must respect workspace permissions and privacy controls.

### Corporate Learning expected sample totals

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

These values are regression expectations for the current synthetic sample only. Recalculate them whenever source data changes.

## B. Gaming & Academic Analytics: source and query validation

The workspace-reported Genie Agent is named `Gaming Academic Performance Assistant`. Its Sources must be verified before running the following questions. Replace the logical source labels below with the exact validated Unity Catalog identifiers in the evaluation record.

| ID | Natural-language question | Required source capability | Acceptance criteria |
|---|---|---|---|
| GA-001 | What tables and views are available, and how are they connected? | Verified source inventory and relationships | Lists only attached, accessible resources and explains verified relationships |
| GA-002 | What is the distribution of average gaming hours across performance levels? | Gold dataset with gaming hours and performance level | Correct grouping, denominator and units; no unsupported causal claim |
| GA-003 | What is the distribution of average grades across study and gaming profiles? | Gold dataset with grade and both profile dimensions | Correct grain and aggregation; no duplicated students from joins |
| GA-004 | What is the distribution of students across sleep profiles? | Gold dataset with student key and sleep profile | Distinct student count and correct percentage denominator |
| GA-005 | Compare average academic performance across gaming behavior profiles. | Gold dataset with grade and gaming profile | Correct average and bar chart categories |
| GA-006 | Compare average grades by genre. | Gold dataset with grade and genre | Correct grouping and clear handling of missing genre values |
| GA-007 | Compare academic performance across months in 2026. | A verified observation date and records in multiple months of 2026 | Run only if the source has a meaningful date dimension and coverage; otherwise explain that the dataset does not support this time series |
| GA-008 | Show the SQL used for the previous comparison. | Query history / generated SQL | SQL matches the displayed result and filters |

### Gaming & Academic temporal-analysis gate

Do not run GA-007 as a pass/fail query until the source schema and data coverage have been inspected. A month comparison requires:
- A date or timestamp with a documented business meaning.
- Valid values spanning the requested months and year.
- A defined measure and aggregation grain.
- No synthetic date assignment or chronology inferred from row order.

If no valid date exists, mark GA-007 **Not Applicable: no supported temporal dimension** and use GA-005 or GA-006 as the alternative. Do not create artificial monthly trends.

### Gaming & Academic stale-source regression

The following reported legacy references must be checked in the live agent configuration and resolved individually:

- `workspace.learning_analytics.dashboard_performance_distribution`
- `workspace.learning_analytics.dashboard_sleep_grade_analysis`
- `workspace.learning_analytics.dashboard_study_gaming_matrix`
- `workspace.learning_analytics.dashboard_gaming_profile_distribution`
- `workspace.learning_analytics.dashboard_executive_summary`

Acceptance criteria:
1. Each reference is classified as a Unity Catalog object, dashboard resource, query resource or invalid reference.
2. Any replacement is verified by exact name, type, location and queryability.
3. The agent Sources contain only valid, supported data assets.
4. Dashboard datasets are validated separately from Genie data sources.
5. No old object is deleted before downstream dependencies are checked.

## Release gate

Do not publish either Genie Agent as trusted until:
- Sources are verified and documented.
- Metric Views, joins and measure behavior are validated.
- Critical evaluation questions pass or have an approved Not Applicable rationale.
- Generated SQL and visualizations match expected results.
- Privacy and access tests pass.
- A named owner approves the subject area and ongoing evaluation cadence.

## Current status

- Corporate Learning: questions and expected synthetic baselines are documented; workspace execution and Genie evaluation are not evidenced in this repository.
- Gaming & Academic: the agent and stale-reference warning were reported by the user; the actual current Sources, generated SQL, evaluation results and replacement mappings are not yet committed as evidence.
