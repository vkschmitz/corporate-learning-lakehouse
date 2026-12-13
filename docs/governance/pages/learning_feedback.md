# Page: Learning Feedback

**Status:** Draft for owner validation  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned  
**Steward:** To be assigned

## Provisional definition

Learning feedback is a learner-submitted evaluation of a course, represented by a unique `feedback_id`.

## Grain and measure

One row per feedback submission. Rating is expected to be an integer from 1 to 5. Course-level average rating must always be presented with the number of feedback submissions.

## Related assets

- `dev_learning.gold.fact_feedback`
- `dev_learning.gold.mart_course_feedback`
- `dev_learning.gold.mv_course_performance`

## Privacy and interpretation

Free-text comments may contain personal or sensitive information and are excluded from the Gold fact in the starter model. Feedback is voluntary and subject to response bias. Average rating is not a complete measure of learning quality.
