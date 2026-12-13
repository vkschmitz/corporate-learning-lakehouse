# Table Wiki Draft: gold.fact_feedback

**Description:** One row per learner-submitted course feedback record, excluding free-text comment content.

- **Grain:** one row per `feedback_id`.
- **Primary key:** `feedback_id`.
- **Source:** `silver.feedback`.
- **Relationships:** user_id to dim_learner; course_id to dim_course.
- **Columns:** feedback_id, user_id, course_id, rating, submitted_at.
- **Business owner / steward:** to be assigned.
- **Quality:** unique/non-null feedback_id; valid learner/course references; rating between 1 and 5.
- **Privacy:** free-text comment is deliberately excluded from this Gold fact. Restrict Silver feedback access.
- **Related Pages:** Learning Feedback, Course.
- **Downstream:** mart_course_feedback, mv_course_performance.
- **Caveat:** feedback is voluntary and subject to response bias.
