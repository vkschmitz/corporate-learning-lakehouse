# BI and Dashboard Consumption

## Purpose

Define the dashboard experience for corporate learning analytics. Dashboards should consume certified Gold or semantic datasets, not raw source files.

## Proposed dashboard pages

### 1. Executive Learning Overview
- enrolled learners
- active learners
- completed enrollments
- completion rate
- learning hours, where event semantics support the calculation
- trends by reporting period

### 2. Learning Portfolio
- enrollments and completions by course
- course rating and feedback volume
- performance by learning track and level
- courses with low completion or limited feedback

### 3. Organizational Adoption
- participation by department
- participation by persona
- track adoption by organizational segment
- cohort comparisons, where cohort definitions exist

### 4. Data Quality and Operations
- freshness by source
- row counts by load
- failed quality checks
- pipeline execution status, once observability is implemented

## Design principles

- Show metric definitions and reporting period.
- Display counts alongside percentages.
- Make denominator and exclusion rules discoverable.
- Avoid ranking small groups without minimum population thresholds.
- Do not imply causality from descriptive comparisons.
- Apply access controls before exposing learner-level detail.

## Consumption options

Target options include Databricks AI/BI dashboards and other BI tools. Power BI can be an external consumer if the project later implements and documents that integration. No dashboard artifact is currently committed.

## Implementation status

Dashboard requirements documented. No deployed dashboard or dashboard definition file is present in this repository snapshot.
