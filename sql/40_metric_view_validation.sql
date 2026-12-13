-- Run after sql/20_metric_views.sql has successfully created both Metric Views.
-- Metric View measures must be queried with MEASURE(), not SUM()/AVG() around the metric column.

-- 1. Course-level metrics.
SELECT
  `Course ID`,
  `Course Name`,
  `Learning Track`,
  MEASURE(`Enrollment Count`) AS enrollment_count,
  MEASURE(`Completed Enrollment Count`) AS completed_enrollment_count,
  MEASURE(`Completion Rate Percent`) AS completion_rate_pct,
  MEASURE(`Feedback Count`) AS feedback_count,
  MEASURE(`Weighted Average Rating`) AS weighted_average_rating
FROM dev_learning.gold.mv_course_performance
GROUP BY ALL
ORDER BY `Learning Track`, `Course Name`;

-- Expected aggregate across the current synthetic sample:
-- enrollment_count = 10
-- completed_enrollment_count = 7
-- completion_rate_pct = 70.0
-- feedback_count = 5
-- weighted_average_rating = 4.6

-- 2. Course performance by learning track.
SELECT
  `Learning Track`,
  MEASURE(`Enrollment Count`) AS enrollment_count,
  MEASURE(`Completed Enrollment Count`) AS completed_enrollment_count,
  MEASURE(`Completion Rate Percent`) AS completion_rate_pct
FROM dev_learning.gold.mv_course_performance
GROUP BY `Learning Track`
ORDER BY enrollment_count DESC;

-- 3. Overall learning engagement.
SELECT
  MEASURE(`Learning Event Count`) AS learning_event_count,
  MEASURE(`Active Learners`) AS active_learners,
  MEASURE(`Recorded Learning Minutes`) AS recorded_learning_minutes
FROM dev_learning.gold.mv_learning_engagement;

-- Expected aggregate across the current synthetic sample:
-- learning_event_count = 10
-- active_learners = 6
-- recorded_learning_minutes = 1025

-- 4. Engagement by department and track.
SELECT
  Department,
  `Learning Track`,
  MEASURE(`Learning Event Count`) AS learning_event_count,
  MEASURE(`Active Learners`) AS active_learners,
  MEASURE(`Recorded Learning Minutes`) AS recorded_learning_minutes
FROM dev_learning.gold.mv_learning_engagement
GROUP BY Department, `Learning Track`
ORDER BY Department, `Learning Track`;

-- Important: Active Learners is a distinct count. Do not sum subgroup results
-- to calculate the total across departments, tracks or periods.
