# Silver Layer: Standardization and Validation

## Purpose

Convert Bronze source records into consistent, analytics-ready entities while preserving traceability to the source.

## Target entities

- silver_users
- silver_courses
- silver_enrollments
- silver_learning_events
- silver_feedback

## Transformation standards

| Area | Rule |
|---|---|
| Naming | lowercase snake_case |
| Keys | Preserve source identifiers and validate uniqueness |
| Dates | Parse to DATE or TIMESTAMP with an explicit timezone convention |
| Numeric fields | Cast duration_hours, duration_minutes and rating to numeric types |
| Status | Standardize enrollment status to an approved domain |
| Text | Trim whitespace; do not silently rewrite learner feedback |
| Duplicates | Detect by primary key and apply a documented rule |
| Relationships | Validate user_id and course_id references |

## Relationship checks

- enrollments.user_id must reference users.user_id.
- enrollments.course_id must reference courses.course_id.
- learning_events.user_id and course_id must reference valid entities.
- feedback.user_id and course_id must reference valid entities.

## Important semantic caveats

A learning event is not automatically a unique learner or a completed course. Completion should be derived from an agreed source of truth, preferably enrollment status and completion_date, with event records used as supporting activity evidence.

## Implementation status

Transformation rules are documented. Silver tables and executable transformations are not present in the current repository snapshot.
