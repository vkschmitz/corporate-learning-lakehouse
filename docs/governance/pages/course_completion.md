# Page: Course Completion

**Status:** Draft for owner validation  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned  
**Steward:** To be assigned

## Provisional definition

A completed enrollment is an enrollment whose normalized status equals `completed` and whose `completion_date` is populated.

## Metric logic

- Completed enrollments: distinct `enrollment_id` where status = completed.
- Completion rate: completed enrollments divided by eligible enrollments.
- Current starter denominator: all enrollment records, because no cancelled status exists in the sample. Revisit denominator when additional statuses or eligibility rules are introduced.

## Quality requirements

- Completed enrollment must have a completion date.
- Completion date must not precede enrollment date.
- Enrollment ID must be unique and non-null.

## Related assets

- `dev_learning.gold.fact_enrollment`
- `dev_learning.gold.mart_course_performance`
- `dev_learning.gold.mv_course_performance`

## Interpretation limits

Recorded completion is not proof of competency gain, skill transfer or business impact. The definition requires business-owner approval before certification.
