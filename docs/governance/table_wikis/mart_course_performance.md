# Table Wiki Draft: gold.mart_course_performance

**Description:** Course-level pre-aggregated measures for enrollment, completion and feedback.

- **Grain:** one row per `course_id`.
- **Primary key:** `course_id`.
- **Sources:** silver.courses, silver.enrollments, silver.feedback.
- **Business owner / steward:** to be assigned.
- **Measures:** enrollment_count, completed_enrollment_count, completion_rate_pct, feedback_count, average_rating.
- **Quality:** measures reconciled to source facts; completion rate recomputed as completed enrollments divided by enrollment count; average rating shown with feedback_count.
- **Related Pages:** Course, Course Completion, Learning Feedback.
- **Downstream:** mv_course_performance, SQL/BI consumers.
- **Caveat:** feedback is subject to response bias; completion is not competency.
