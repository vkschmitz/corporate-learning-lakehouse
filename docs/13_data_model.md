# Corporate Learning Data Model

## Source entities and grain

| Entity | Grain | Primary key | Important relationships |
|---|---|---|---|
| Learner | One row per learner | user_id | One learner can have many enrollments, events and feedback records |
| Course | One row per course | course_id | One course can have many enrollments, events and feedback records |
| Enrollment | One row per learner-course enrollment | enrollment_id | References one learner and one course |
| Learning event | One row per recorded event | event_id | References learner and course |
| Feedback | One row per feedback submission | feedback_id | References learner and course |

## Logical relationship

```text
Learner 1 ---- * Enrollment * ---- 1 Course
   |                                  |
   +---------- * Learning Event ------+
   |                                  |
   +-------------- * Feedback --------+
```

## Source schema notes

The current CSV sample includes:
- users: user_id, name, department, persona, country, created_at
- courses: course_id, course_name, track, level, duration_hours, language, created_at
- enrollments: enrollment_id, user_id, course_id, status, enrollment_date, completion_date
- learning_events: event_id, user_id, course_id, event_type, event_timestamp, duration_minutes
- feedback: feedback_id, user_id, course_id, rating, comment, submitted_at

## Modeling considerations

- Validate whether a learner can enroll more than once in the same course.
- Confirm the allowed enrollment status values.
- Confirm whether event duration is elapsed time, active time or a platform estimate.
- Define whether multiple feedback submissions are permitted.
- Use surrogate keys only where they add value beyond stable source identifiers.
- Avoid joining multiple fact tables without aggregating to compatible grains.

## Future entities

Learning path, competency, assessment, AI use case, AI interaction event and business outcome are possible extensions. They are not present in the current source files.
