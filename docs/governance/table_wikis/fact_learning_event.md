# Table Wiki Draft: gold.fact_learning_event

**Description:** One row per recorded learning interaction event.

- **Grain:** one row per `event_id`.
- **Primary key:** `event_id`.
- **Source:** `silver.learning_events`.
- **Relationships:** user_id to dim_learner; course_id to dim_course.
- **Business owner / steward:** to be assigned.
- **Quality:** unique/non-null event_id; valid learner/course references; event timestamp parsed; duration non-negative; event_type vocabulary to be governed.
- **Related Pages:** Active Learner, Learning Engagement.
- **Downstream:** mv_learning_engagement.
- **Caveat:** recorded duration is not verified focused learning time. Qualifying event types require business approval.
