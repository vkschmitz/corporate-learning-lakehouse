-- Run after notebooks 01, 02 and 04 have completed successfully.
-- These views provide stable SQL consumption names. They are not Databricks Metric Views.

CREATE OR REPLACE VIEW dev_learning.gold.vw_course_performance
COMMENT 'Course-level enrollment, completion and feedback summary'
AS
SELECT
  c.course_id,
  c.course_name,
  c.track,
  c.level,
  COUNT(DISTINCT e.enrollment_id) AS enrollment_count,
  COUNT(DISTINCT CASE WHEN e.status = 'completed' THEN e.enrollment_id END) AS completed_enrollment_count,
  CASE
    WHEN COUNT(DISTINCT e.enrollment_id) = 0 THEN NULL
    ELSE 100.0 * COUNT(DISTINCT CASE WHEN e.status = 'completed' THEN e.enrollment_id END)
         / COUNT(DISTINCT e.enrollment_id)
  END AS completion_rate_pct,
  f.feedback_count,
  f.average_rating
FROM dev_learning.silver.courses c
LEFT JOIN dev_learning.silver.enrollments e
  ON c.course_id = e.course_id
LEFT JOIN dev_learning.gold.mart_course_feedback f
  ON c.course_id = f.course_id
GROUP BY
  c.course_id, c.course_name, c.track, c.level,
  f.feedback_count, f.average_rating;

CREATE OR REPLACE VIEW dev_learning.gold.vw_learning_engagement
COMMENT 'Monthly learning event activity and recorded duration'
AS
SELECT
  activity_month,
  department,
  track,
  active_learners,
  learning_event_count,
  recorded_learning_minutes
FROM dev_learning.gold.mart_learning_engagement;
