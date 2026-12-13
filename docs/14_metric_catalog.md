# Business Metric Catalog

This catalog defines initial metrics supported or potentially supported by the current synthetic sources. Validate each definition with a business owner before certifying it.

| Metric | Definition | Calculation basis | Caveat |
|---|---|---|---|
| Enrollments | Number of enrollment records | Count distinct enrollment_id | State and period filters must be explicit |
| Completed enrollments | Enrollment records with normalized status completed | Count distinct enrollment_id | Depends on status quality |
| Completion rate | Completed enrollments divided by eligible enrollments | Completed / eligible * 100 | Define exclusions, such as cancelled records, when introduced |
| Enrolled learners | Distinct learners with an enrollment | Count distinct user_id | A learner with multiple courses counts once |
| Active learners | Distinct learners with at least one qualifying event in period | Count distinct user_id in events | Event qualification must be agreed |
| Learning event count | Number of recorded events | Count distinct event_id | Events are not unique learners |
| Recorded learning minutes | Sum of qualifying event duration | Sum duration_minutes | Validate event semantics and avoid double-counting |
| Average course rating | Average valid feedback rating | Average rating | Always show feedback count |

## Metric certification fields

For production use, add:
- metric owner
- business definition
- technical expression
- fact grain
- numerator and denominator
- exclusions and filters
- refresh cadence
- source lineage
- quality threshold
- effective date and version

## Interpretation safeguards

- Enrollment measures participation, not learning.
- Completion measures a recorded course status, not competency.
- Event duration may not represent focused learning time.
- Feedback is subject to response bias.
- Descriptive differences between groups do not establish causal impact.
- AI adoption and productivity impact cannot be calculated from the current datasets.
