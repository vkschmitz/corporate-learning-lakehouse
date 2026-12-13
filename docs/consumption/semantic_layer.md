# Semantic Layer and Business Definitions

## Purpose

The semantic layer provides a shared business vocabulary and reusable metric logic for SQL, dashboards and conversational analytics.

## Core dimensions

- Learner: department, persona, country.
- Course: track, level, language, duration.
- Date: enrollment date, completion date, event date and feedback date.
- Organizational segment: department and persona, subject to access policy.

## Core measures

| Measure | Business definition |
|---|---|
| Enrollments | Count of distinct enrollment_id records in the selected period |
| Completed enrollments | Count of distinct enrollment_id where normalized status is completed |
| Completion rate | Completed enrollments divided by eligible enrollments |
| Enrolled learners | Count of distinct user_id with an enrollment |
| Active learners | Distinct learners with at least one qualifying learning event in the period |
| Learning event count | Count of distinct event_id |
| Recorded learning minutes | Sum of duration_minutes for qualifying events, after event semantics are validated |
| Average course rating | Average rating over valid feedback records |

## Semantic controls

- Store metric owner, definition, grain, numerator, denominator and exclusions.
- Use the same metric definition in every consumer.
- Document whether filters affect numerator, denominator or both.
- Validate measures against known sample records.
- Version definitions when business meaning changes.

## Databricks Genie readiness

Before enabling Genie, curate a small set of tables, provide table and column descriptions, define joins, add verified SQL examples, test ambiguous questions and apply access controls. Genie is a planned integration, not currently configured in this repository.

## Implementation status

Business definitions documented. No deployed semantic metric view or Genie Space is included.
