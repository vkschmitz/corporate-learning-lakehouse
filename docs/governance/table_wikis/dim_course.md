# Table Wiki Draft: gold.dim_course

**Description:** One row per course, with the approved descriptive attributes used for learning analytics.

- **Grain:** one row per `course_id`.
- **Primary key:** `course_id`.
- **Source:** `silver.courses`.
- **Columns:** course_id, course_name, track, level, duration_hours, language, created_at.
- **Business owner:** to be assigned.
- **Steward:** to be assigned.
- **Quality:** unique/non-null course_id; non-negative duration_hours; controlled track and level vocabulary to be agreed.
- **Privacy:** no direct learner identifier in this table.
- **Related Pages:** Course, Corporate Learning Overview.
- **Downstream:** mart_course_performance, mv_course_performance.
- **Caveat:** expected duration is not actual learning time.
