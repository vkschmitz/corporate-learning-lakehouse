# Table Wiki Draft: gold.mart_learning_engagement

**Description:** Monthly learning activity aggregated by department and course track.

- **Grain:** one row per activity_month, department and track.
- **Source:** silver.learning_events joined to silver.users and silver.courses.
- **Business owner / steward:** to be assigned.
- **Measures:** active_learners, learning_event_count, recorded_learning_minutes.
- **Quality:** event count reconciled to source events; distinct learner count validated at the declared grain; duration non-negative.
- **Related Pages:** Active Learner, Learning Engagement.
- **Downstream:** SQL/BI consumers.
- **Caveat:** active learner counts are non-additive across groups and periods. Use the Metric View over the event fact for flexible distinct-count analysis.
