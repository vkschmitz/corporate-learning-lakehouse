# Architecture Overview

## 1. Purpose and scope

This document describes the **target architecture** for the Corporate Learning Lakehouse. It is a design specification for a portfolio project, not evidence that the pipeline has already been deployed.

The analytical domain is corporate learning: learners, courses, enrollments, learning events and feedback. AI Enablement is an adjacent analytical domain that will require additional source data before adoption or outcome metrics can be calculated.

## 2. Architectural principles

- Preserve source records before applying business transformations.
- Separate technical ingestion from business-level metric logic.
- Define data contracts, quality rules and ownership for critical entities.
- Keep metric definitions consistent across SQL, dashboards and conversational analytics.
- Make lineage, access and operational status observable.
- Avoid treating activity or completion as proof of learning effectiveness or productivity impact.

## 3. Logical architecture

```text
Source systems
  LMS | Learning Experience Platform | Feedback | AI adoption telemetry
                         |
                         v
                 Ingestion boundary
                         |
                         v
                BRONZE / RAW DELTA
       source-aligned records + ingestion metadata
                         |
                         v
                 SILVER / CLEAN
      standardized entities + validated relationships
                         |
                         v
                  GOLD / MARTS
     learner | course | enrollment | event | feedback
                         |
                         v
                  SEMANTIC LAYER
       certified definitions, dimensions and measures
                  /              \
                 v                v
          AI/BI dashboards    Databricks Genie

Cross-cutting controls:
Unity Catalog | ownership | classification | quality | lineage
observability | access control | documentation
```

## 4. Source domain

Current synthetic files:

| Source | Business entity | Primary key |
|---|---|---|
| users.csv | Learner | user_id |
| courses.csv | Course | course_id |
| enrollments.csv | Enrollment | enrollment_id |
| learning_events.csv | Learning event | event_id |
| feedback.csv | Feedback | feedback_id |

The current source sample does not include a dedicated AI usage event, competency assessment, business outcome or cost dataset.

## 5. Medallion layers

### Bronze

Purpose: retain source-aligned data and support replay and traceability.

Recommended metadata:
- _ingested_at
- _source_file
- _source_system
- _batch_id
- _record_hash

Do not silently overwrite source values or apply business interpretation in Bronze.

### Silver

Purpose: standardize entities and enforce data contracts.

Typical operations:
- explicit data types and date/timestamp parsing
- primary-key and foreign-key checks
- duplicate handling with documented survivorship rules
- controlled status and category values
- nullability and domain validation
- standardized column naming

### Gold

Purpose: provide business-ready models and aggregates.

Recommended marts:
- fact_enrollment
- fact_learning_event
- fact_feedback
- dim_learner
- dim_course
- mart_learning_engagement
- mart_course_performance
- mart_learning_funnel

The exact physical model should be validated against the business questions and source grain.

## 6. Semantic and consumption layers

The semantic layer owns shared definitions for measures such as active learners, completion rate and learning hours. Dashboards and Genie should consume certified definitions rather than recreate calculations independently.

Databricks Genie is a planned natural-language analytics interface. It requires curated tables, descriptions, sample questions, verified SQL and access configuration. Documentation alone does not create or configure a Genie Space.

## 7. Governance and security

Governance is cross-cutting:
- assign a business owner and technical steward to each critical data product;
- classify personal and organizational data;
- restrict access according to purpose and least privilege;
- document lineage from source to published metric;
- define retention and deletion rules;
- establish quality thresholds and issue ownership.

See [Governance Model](12_data_governance.md).

## 8. Deployment boundary

The target platform is Databricks with Delta Lake and Unity Catalog. Azure may be used as the cloud environment when the workspace is provisioned. This repository currently contains documentation and synthetic CSV source data, not deployed cloud resources, a configured catalog, or executable pipeline notebooks.

## 9. Architecture decisions

| Decision | Rationale |
|---|---|
| Corporate learning as the single primary domain | Aligns the repository name, business context and available source files |
| Medallion pattern | Separates ingestion, standardization and business serving |
| Explicit metric catalog | Prevents inconsistent KPI calculations across consumers |
| Governance as a cross-cutting capability | Connects accountability, quality, access and traceability |
| AI analytics after semantic curation | Reduces ambiguity and unsupported answers from natural-language interfaces |
