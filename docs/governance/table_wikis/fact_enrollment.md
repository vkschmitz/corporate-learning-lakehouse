# Table Wiki Draft: gold.fact_enrollment

**Description:** One row per learner-course enrollment, including normalized lifecycle status and completion dates.

- **Grain:** one row per `enrollment_id`.
- **Primary key:** `enrollment_id`.
- **Source:** `silver.enrollments`.
- **Relationships:** user_id to dim_learner; course_id to dim_course.
- **Business owner / steward:** to be assigned.
- **Quality:** unique/non-null enrollment_id; valid learner/course references; approved status; completed status requires completion_date; completion_date cannot precede enrollment_date.
- **Related Pages:** Enrollment, Course Completion.
- **Downstream:** mart_course_performance, mv_course_performance.
- **Caveat:** recorded completion does not prove competency or business impact.
