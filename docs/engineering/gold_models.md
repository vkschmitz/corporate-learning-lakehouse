# Gold Layer: Learning Analytics Marts

## Purpose

Publish reusable business-level models for reporting and analytical consumption.

## Recommended dimensional model

| Model | Grain | Purpose |
|---|---|---|
| dim_learner | One row per learner | Department, persona and country |
| dim_course | One row per course | Track, level, language and duration |
| fact_enrollment | One row per enrollment | Enrollment lifecycle and completion |
| fact_learning_event | One row per event | Learning activity and event duration |
| fact_feedback | One row per feedback submission | Learner experience |

## Recommended marts

- mart_learning_engagement: learner activity by period and organizational segment.
- mart_course_performance: enrollments, completions and feedback by course.
- mart_learning_funnel: enrollment to completion progression.
- mart_track_adoption: participation by learning track, department and persona.

## Modeling rules

- Declare the grain of every fact table.
- Avoid joining facts directly when this can multiply rows.
- Use conformed dimensions for shared slicing.
- Define time dimensions and reporting periods consistently.
- Retain numerator and denominator fields behind published rates.
- Document exclusions and treatment of incomplete or cancelled records.

## AI Enablement extension

AI adoption analysis requires additional entities such as AI use case, interaction event, adoption assessment and outcome measure. These are not present in the current CSV sample and must not be inferred from course enrollment alone.

## Implementation status

Gold model design documented. No executable Gold model or deployed Delta table is included in this repository snapshot.
