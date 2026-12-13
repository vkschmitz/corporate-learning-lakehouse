# Page: Corporate Learning Overview

**Status:** Draft for publication in Unity Catalog Semantics  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned by the domain  
**Data steward:** To be assigned  
**Review cadence:** To be agreed

## Business definition

Corporate Learning organizes the learning experiences, courses, enrollments, learning activities and feedback used to support capability development across the organization.

## Scope

The current project scope covers Learning Operations through five synthetic source entities: learners, courses, enrollments, learning events and feedback.

Data Literacy and AI Enablement are future capability subdomains. Their outcome measurement requires additional sources and approved definitions.

## Key questions

- Who is enrolled in learning initiatives?
- Which courses and tracks receive participation?
- Which enrollments reach recorded completion?
- What learning activity is recorded over time?
- What feedback is submitted about courses?

## Related assets

- `dev_learning.gold.dim_learner`
- `dev_learning.gold.dim_course`
- `dev_learning.gold.fact_enrollment`
- `dev_learning.gold.fact_learning_event`
- `dev_learning.gold.fact_feedback`
- `dev_learning.gold.mart_course_performance`
- `dev_learning.gold.mart_learning_engagement`

## Interpretation limits

Enrollment measures participation, not learning. Completion is a recorded status, not evidence of competency. Event duration may not represent focused time. Feedback is subject to response bias. AI adoption and productivity impact are not measurable from current sources.
