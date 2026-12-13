# Page: Active Learner

**Status:** Draft for owner validation  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned  
**Steward:** To be assigned

## Provisional definition

An active learner is a distinct learner with at least one qualifying learning event in the selected reporting context.

## Measurement

The Metric View `dev_learning.gold.mv_learning_engagement` uses distinct `user_id` values from recorded learning events.

## Required business decision

The organization must confirm which event types count as qualifying activity. The current starter implementation includes all recorded event types. This is a technical default, not an approved business definition.

## Related assets

- `dev_learning.gold.fact_learning_event`
- `dev_learning.gold.mv_learning_engagement`

## Interpretation limits

An event indicates recorded interaction, not necessarily attention, learning progress or skill acquisition.
