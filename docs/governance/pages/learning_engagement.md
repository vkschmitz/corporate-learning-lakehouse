# Page: Learning Engagement

**Status:** Draft for owner validation  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned  
**Steward:** To be assigned

## Provisional definition

Learning engagement describes recorded learner activity in relation to courses over a reporting period.

## Measures

- Learning event count: distinct `event_id`.
- Active learners: distinct `user_id` with qualifying events.
- Recorded learning minutes: sum of `duration_minutes`.

## Dimensions

Activity month, learner department, course track and event type.

## Related assets

- `dev_learning.gold.fact_learning_event`
- `dev_learning.gold.dim_learner`
- `dev_learning.gold.dim_course`
- `dev_learning.gold.mv_learning_engagement`

## Interpretation limits

Recorded duration may not represent focused time. Repeated events can reflect navigation or system behavior. Event taxonomy and qualification rules require business-owner validation.
