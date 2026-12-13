# Table Wiki Draft: gold.mart_course_feedback

**Description:** Course-level aggregate of feedback submission count and average rating.

- **Grain:** one row per `course_id` with at least one feedback record.
- **Primary key:** `course_id`.
- **Source:** `silver.feedback`.
- **Business owner / steward:** to be assigned.
- **Measures:** feedback_count, average_rating.
- **Quality:** feedback_count must be positive; average_rating must remain between 1 and 5; reconcile to valid source feedback.
- **Related Pages:** Learning Feedback, Course.
- **Downstream:** mart_course_performance and mv_course_performance.
- **Caveat:** aggregate ratings are subject to response bias and should always be presented with the feedback count.
