-- Requires Azure Databricks Metric Views support in the target workspace.
-- Metric Views are Unity Catalog semantic objects, not ordinary SQL views.
-- Create after notebooks 01-04 have succeeded. Verify runtime/feature availability first.

CREATE OR REPLACE VIEW dev_learning.gold.mv_course_performance
WITH METRICS LANGUAGE YAML
AS
$$
version: 1.1
comment: "Governed course performance measures for Corporate Learning."
source: dev_learning.gold.mart_course_performance

fields:
  - name: Course ID
    expr: source.course_id
    comment: "Stable identifier for a course."
  - name: Course Name
    expr: source.course_name
    comment: "Business name of the course."
  - name: Learning Track
    expr: source.track
    comment: "Learning track associated with the course."
  - name: Course Level
    expr: source.level
    comment: "Declared course difficulty level."

measures:
  - name: Enrollment Count
    expr: SUM(source.enrollment_count)
    comment: "Total number of enrollment records."
  - name: Completed Enrollment Count
    expr: SUM(source.completed_enrollment_count)
    comment: "Total number of enrollments with completed status."
  - name: Completion Rate Percent
    expr: "CASE WHEN SUM(source.enrollment_count) = 0 THEN NULL ELSE 100.0 * SUM(source.completed_enrollment_count) / SUM(source.enrollment_count) END"
    comment: "Weighted completion rate, completed enrollments divided by enrollments."
  - name: Feedback Count
    expr: SUM(source.feedback_count)
    comment: "Number of feedback submissions."
  - name: Weighted Average Rating
    expr: "CASE WHEN SUM(source.feedback_count) = 0 THEN NULL ELSE SUM(source.average_rating * source.feedback_count) / SUM(source.feedback_count) END"
    comment: "Feedback-count-weighted average course rating."
$$;

CREATE OR REPLACE VIEW dev_learning.gold.mv_learning_engagement
WITH METRICS LANGUAGE YAML
AS
$$
version: 1.1
comment: "Governed learning activity measures by month, department and track."
source: dev_learning.gold.fact_learning_event

joins:
  - name: learner
    source: dev_learning.gold.dim_learner
    'on': source.user_id = learner.user_id
    rely:
      at_most_one_match: true
  - name: course
    source: dev_learning.gold.dim_course
    'on': source.course_id = course.course_id
    rely:
      at_most_one_match: true

fields:
  - name: Activity Month
    expr: DATE_TRUNC('MONTH', source.event_timestamp)
    comment: "Calendar month of the recorded learning event."
  - name: Department
    expr: learner.department
    comment: "Department associated with the learner."
  - name: Learning Track
    expr: course.track
    comment: "Track associated with the course."
  - name: Event Type
    expr: source.event_type
    comment: "Type of recorded learning event."

measures:
  - name: Learning Event Count
    expr: COUNT(DISTINCT source.event_id)
    comment: "Number of distinct recorded learning events."
  - name: Active Learners
    expr: COUNT(DISTINCT source.user_id)
    comment: "Distinct learners with at least one recorded event in the selected context."
  - name: Recorded Learning Minutes
    expr: SUM(source.duration_minutes)
    comment: "Sum of recorded event duration. Not a measure of verified focused time."
$$;
