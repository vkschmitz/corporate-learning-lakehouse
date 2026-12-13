# Table Wiki Draft: gold.dim_learner

**Description:** One row per learner, with descriptive attributes used for approved learning analytics.

- **Grain:** one row per `user_id`.
- **Primary key:** `user_id`.
- **Source:** `silver.users`.
- **Columns:** user_id, name, department, persona, country, created_at.
- **Business owner / steward:** to be assigned.
- **Quality:** unique/non-null user_id; approved department/persona vocabulary; valid created_at.
- **Privacy:** includes a direct identifier (name) and organizational attributes. Restrict access and minimize exposure. Confirm enterprise classification and approved purposes before publication.
- **Related Pages:** Learner, Corporate Learning Overview.
- **Downstream:** fact_enrollment, fact_learning_event, fact_feedback and mv_learning_engagement.
- **Caveat:** current source values are synthetic. Production use requires privacy review and identity governance.
