# Page: Course

**Status:** Draft for publication  
**Domain:** Corporate Learning  
**Subdomain:** Learning Operations  
**Business owner:** To be assigned  
**Steward:** To be assigned

## Business definition

A course is a structured learning offering identified by a unique `course_id`.

## Grain and attributes

The course dimension has one row per `course_id`. Attributes include course name, learning track, level, expected duration and language.

## Related assets

- Source: `dev_learning.bronze.courses`
- Standardized: `dev_learning.silver.courses`
- Gold: `dev_learning.gold.dim_course`
- Course measures: `dev_learning.gold.mv_course_performance`

## Interpretation limits

Expected course duration is not the same as actual learner time. Track and level values should follow an approved business taxonomy.
