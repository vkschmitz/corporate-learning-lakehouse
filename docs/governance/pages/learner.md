# Page: Learner

**Status:** Draft for publication  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned  
**Steward:** To be assigned

## Business definition

A learner is an individual represented by a unique `user_id` in the source learning dataset.

## Identity and grain

The learner dimension has one row per `user_id`. Names, department, persona and country are descriptive attributes. The current sample is synthetic.

## Related assets

- Source: `dev_learning.bronze.users`
- Standardized: `dev_learning.silver.users`
- Gold: `dev_learning.gold.dim_learner`

## Governance and privacy

Treat direct identifiers and organizational attributes according to the enterprise privacy and classification policy. Restrict access to names when not required for analysis. Do not use tags as a substitute for access controls.
