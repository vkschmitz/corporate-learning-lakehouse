# Semantic Layer and Business Definitions

## Purpose

The semantic layer provides a shared business vocabulary and reusable metric logic for SQL, dashboards and conversational analytics. In Azure Databricks, Unity Catalog Metric Views are the governed semantic objects for reusable KPIs. Ordinary SQL views remain useful for stable query interfaces, but they are not interchangeable with Metric Views.

## Core dimensions

- Learner: department, persona, country.
- Course: track, level, language, expected duration.
- Time: enrollment date, completion date, event date and feedback date.
- Organizational segment: department and persona, subject to access policy.

## Governed Metric Views committed to the repository

The SQL definitions are in [sql/20_metric_views.sql](../../sql/20_metric_views.sql).

### mv_course_performance

Source: `dev_learning.gold.mart_course_performance`.

Dimensions: Course ID, Course Name, Learning Track and Course Level.

Measures:
- Enrollment Count.
- Completed Enrollment Count.
- Completion Rate Percent, calculated as total completed enrollments divided by total enrollments, not as an unweighted average of course-level rates.
- Feedback Count.
- Weighted Average Rating, weighted by the number of feedback submissions.

### mv_learning_engagement

Source: `dev_learning.gold.fact_learning_event`, joined to learner and course dimensions.

Dimensions: Activity Month, Department, Learning Track and Event Type.

Measures:
- Learning Event Count, distinct event IDs.
- Active Learners, distinct user IDs in the selected query context.
- Recorded Learning Minutes, sum of event duration.

Distinct active learner counts are non-additive across dimensions and time periods. Do not sum pre-aggregated distinct counts across groups.

## Core metric definitions

| Measure | Business definition |
|---|---|
| Enrollments | Count of distinct enrollment_id records in the selected period |
| Completed enrollments | Count of distinct enrollment_id where normalized status is completed |
| Completion rate | Completed enrollments divided by eligible enrollments |
| Enrolled learners | Count of distinct user_id with an enrollment |
| Active learners | Distinct learners with at least one qualifying learning event in the period |
| Learning event count | Count of distinct event_id |
| Recorded learning minutes | Sum of duration_minutes for qualifying events, after event semantics are validated |
| Average course rating | Feedback-count-weighted average of valid ratings, with feedback count displayed |

## Semantic controls

- Store metric owner, definition, grain, numerator, denominator and exclusions.
- Use the same metric definition in every consumer.
- Document whether filters affect numerator, denominator or both.
- Validate measures against known sample records.
- Version definitions when business meaning changes.
- Do not interpret completion as competency or event duration as verified focused time.

## Databricks Genie readiness

Before enabling Genie, curate a small set of tables and Metric Views, provide table and column descriptions, define joins, add verified SQL examples, test ambiguous questions and apply access controls. A Genie Space, verified query set and evaluation results are not yet configured.

## Implementation status

Metric View SQL definitions are committed but not executed. Workspace support, runtime, privileges and query results must be validated before the semantic layer is considered implemented.
