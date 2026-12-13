# Corporate Learning Lakehouse

A portfolio project that models a corporate learning analytics platform using a Lakehouse approach, Medallion Architecture concepts, Databricks, PySpark and SQL.

The project connects **Data Literacy, AI Enablement and corporate learning** to an analytical data foundation. It demonstrates how learning activity data can be organized, quality-checked and transformed into decision-support metrics.

> **Repository status:** this repository currently contains synthetic source CSVs and architecture/documentation assets. Databricks notebooks, executable pipelines, deployed dashboards, Unity Catalog configuration and a live Genie Space are not included in the current repository snapshot. They are documented as implementation targets, not as completed deployments.

## 1. Business problem

Organizations invest in training, Data Literacy and AI Enablement, but often struggle to answer questions such as:

- Who is participating in learning initiatives?
- Which learning paths and courses are attracting engagement?
- How many enrollments reach completion?
- Where do learners abandon or pause a journey?
- How do participation and completion differ by department, persona and learning track?
- What evidence is available about learning outcomes and AI adoption?

The platform provides a structured analytical foundation for these questions. It does not assume that course completion alone proves competency or business impact.

## 2. Project objectives

1. Model a synthetic corporate learning domain.
2. Define a Bronze, Silver and Gold data flow.
3. Establish reusable data quality rules and operational metadata.
4. Define business metrics with explicit calculation rules.
5. Prepare a semantic layer for BI and conversational analytics.
6. Demonstrate governance concepts such as ownership, traceability, classification and metric stewardship.

## 3. Current data sources

All current CSVs are synthetic and intended for portfolio and educational use.

| Dataset | Grain | Purpose |
|---|---|---|
| users.csv | One row per learner | Department, persona and country context |
| courses.csv | One row per course | Track, level, duration and language |
| enrollments.csv | One row per learner-course enrollment | Enrollment status and dates |
| learning_events.csv | One row per learning event | Start/completion events and duration |
| feedback.csv | One row per feedback submission | Course rating and learner comment |

The files are stored in [data/raw](data/raw/). The current sample is deliberately small and should be treated as a functional prototype, not a statistically representative dataset.

## 4. Target architecture

```text
Synthetic LMS / Learning Experience Data
                  |
                  v
          BRONZE: source-aligned
                  |
                  v
          SILVER: validated entities
                  |
                  v
          GOLD: business metrics
                  |
          +-------+--------+
          |                |
          v                v
   Semantic Layer     BI / Dashboards
          |
          v
   Databricks Genie
   (planned integration)

Cross-cutting capabilities:
governance | data quality | lineage | observability | access control
```

See [Architecture](docs/architecture.md) for the detailed target design.

## 5. Analytical layers

| Layer | Responsibility | Example entities |
|---|---|---|
| Bronze | Preserve source-aligned records and ingestion metadata | users_raw, courses_raw, enrollments_raw, learning_events_raw, feedback_raw |
| Silver | Standardize types, keys, dates and business rules | users, courses, enrollments, learning_events, feedback |
| Gold | Publish reusable business-level metrics | learner engagement, course performance, learning funnel, track adoption |
| Semantic | Define shared business terms and metric logic | active learner, completion rate, learning hours |

Quality checks and observability should operate across the pipeline, not as substitutes for the layers.

## 6. Business metric domains

- **Participation:** enrolled learners, active learners and enrollment volume.
- **Engagement:** learning events, learning time and repeat activity.
- **Completion:** completed enrollments and completion rate.
- **Experience:** feedback volume and average course rating.
- **Adoption:** participation by track, department and persona.

AI Enablement metrics require dedicated AI-use-case and adoption evidence. The current source files do not yet contain AI interaction or outcome data, so AI adoption KPIs are future extensions rather than currently computable measures.

Metric definitions and caveats are documented in [Metric Catalog](docs/14_metric_catalog.md).

## 7. Technology ecosystem

- Data platform target: Databricks, Delta Lake, Apache Spark and PySpark.
- Data transformation: SQL and Python.
- Governance target: Unity Catalog concepts, ownership, classification, lineage and access controls.
- Analytics consumption target: Databricks AI/BI dashboards and Databricks Genie.
- Engineering workflow: GitHub and version-controlled documentation.

The repository does not currently contain deployed cloud infrastructure or a configured Databricks workspace.

## 8. Repository map

```text
corporate-learning-lakehouse/
├── assets/                 # Architecture and project visuals
├── data/
│   ├── raw/                # Synthetic source CSVs
│   ├── process/            # Reserved for intermediate local artifacts
│   └── curated/             # Reserved for curated local extracts
├── docs/                   # Business, architecture and governance documentation
├── notebooks/              # Reserved for executable Databricks notebooks
├── scripts/                # Reserved for helper scripts
├── sql/                    # Reserved for SQL models and serving queries
└── tests/                  # Reserved for automated tests
```

See [Implementation Status](docs/15_implementation_status.md) before interpreting any component as implemented.

## 9. How to explore

1. Read [Business Context](docs/01_business_context.md).
2. Review [Architecture](docs/architecture.md).
3. Inspect the synthetic source files in [data/raw](data/raw/).
4. Review the [Data Model](docs/13_data_model.md), [Metric Catalog](docs/14_metric_catalog.md) and [Governance Model](docs/12_data_governance.md).
5. Check [Implementation Status](docs/15_implementation_status.md) for the boundary between existing assets and planned work.

## 10. Roadmap

- [ ] Validate and document source schemas and data contracts.
- [ ] Implement Bronze ingestion in Databricks.
- [ ] Implement Silver standardization and quality rules.
- [ ] Implement Gold learning metrics.
- [ ] Add automated tests and pipeline observability.
- [ ] Configure Unity Catalog governance in a Databricks workspace.
- [ ] Publish semantic definitions and AI/BI dashboards.
- [ ] Configure and evaluate a Databricks Genie Space.
- [ ] Add dedicated AI adoption and outcome datasets.
- [ ] Add CI/CD and infrastructure as code where appropriate.

## Author

VK Schmitz

Focus: Data Governance, Data Literacy, AI Enablement, corporate learning and data platforms.
