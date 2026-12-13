# Page: Enrollment

**Status:** Draft for publication  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned  
**Steward:** To be assigned

## Business definition

An enrollment represents one learner's registration in one course, identified by a unique `enrollment_id`.

## Lifecycle

The current approved starter status domain is `completed`, `in_progress` and `cancelled`. Unknown source values are normalized to `unknown` and must fail the quality gate.

## Grain and relationships

One row per enrollment. Each enrollment references one learner through `user_id` and one course through `course_id`.

## Related assets

- `dev_learning.gold.fact_enrollment`
- `dev_learning.gold.mv_course_performance`

## Interpretation limits

An enrollment is participation. It does not prove course completion or competency unless the corresponding status and business rule support that conclusion.
