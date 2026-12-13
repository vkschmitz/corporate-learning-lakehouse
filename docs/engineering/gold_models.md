# Gold Layer: Learning Analytics Marts

## Purpose

Publish reusable business-level dimensions, facts and marts for reporting and analytical consumption.

## Implemented starter artifact

[notebooks/04_gold_models.py](../../notebooks/04_gold_models.py) builds the proposed Gold entities after the quality gate succeeds.

## Target dimensional model

| Model | Grain | Purpose |
|---|---|---|
| dim_learner | One row per learner | Department, persona and country |
| dim_course | One row per course | Track, level, language and duration |
| fact_enrollment | One row per enrollment | Enrollment lifecycle and completion |
| fact_learning_event | One row per event | Learning activity and recorded duration |
| fact_feedback | One row per feedback submission | Rating and learner experience, without free-text comment |

## Marts

- mart_course_feedback: feedback count and average rating by course.
- mart_course_performance: enrollment, completion and feedback measures by course.
- mart_learning_engagement: monthly active learners, event count and recorded minutes by department and track.

Enrollment and feedback are aggregated independently before joining in course performance to avoid fact-to-fact fan-out.

## Modeling rules

- Declare the grain of every fact table.
- Avoid joining facts directly when this can multiply rows.
- Use conformed dimensions for shared slicing.
- Retain numerator and denominator fields behind published rates.
- Document exclusions and treatment of incomplete or cancelled records.
- Do not interpret recorded event duration as verified focused learning time.

## AI Enablement extension

AI adoption analysis requires additional entities such as AI use case, interaction event, adoption assessment and outcome measure. These are not present in the current CSV sample and must not be inferred from course enrollment alone.

## Status

Gold notebook code is committed. Tables are not considered deployed until a successful Databricks job run is evidenced.
