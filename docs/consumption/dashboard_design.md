# Dashboard Design Specification

## Design objective

Provide a concise, decision-oriented view of corporate learning activity while making metric definitions and limitations transparent.

## Page 1: Executive overview

Primary questions:
- How much learning activity is occurring?
- How many learners are participating?
- What share of enrollments are completed?
- How are indicators changing over time?

Recommended visuals:
- KPI cards with period and denominator
- enrollment and completion trend
- participation by track
- department participation comparison

## Page 2: Portfolio performance

Recommended visuals:
- course table with enrollments, completions and completion rate
- average rating with feedback count
- course level and track distribution
- low-volume warning for small samples

## Page 3: Adoption and segmentation

Recommended visuals:
- enrolled and active learners by department
- participation by persona
- track adoption matrix
- cohort comparison only where cohort rules are defined

## Page 4: Data trust

Recommended visuals:
- source freshness
- latest pipeline run
- row counts by layer
- quality check status
- unresolved data issues

## Interaction and accessibility

- Provide date, department, persona and track filters where appropriate.
- Preserve visible metric definitions.
- Use accessible labels and avoid color as the only status indicator.
- Show missing data distinctly from zero.
- Avoid exposing comments or personal identifiers in broad-access dashboards.

## Tooling

Databricks AI/BI dashboards are a target option. Other BI consumers can be evaluated after the semantic model is stable. No dashboard implementation is currently committed.
