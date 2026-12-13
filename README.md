# Corporate Learning Lakehouse

A portfolio project for designing a corporate learning analytics platform using Lakehouse architecture, Azure Databricks, PySpark, SQL and Unity Catalog governance concepts.

The project connects **Corporate Learning, Data Literacy and AI Enablement** to a governed analytical foundation. Its primary current data domain is Learning Operations, represented by synthetic learners, courses, enrollments, learning events and feedback.

> **Project status:** the repository currently contains synthetic source CSVs and architecture/documentation assets. Executable Databricks pipelines, deployed Delta tables, Unity Catalog configuration, dashboards and a live Genie Space are not included unless explicitly identified as implemented in the implementation status document.

## Business questions

- Who is participating in learning initiatives?
- Which courses and learning tracks attract engagement?
- What proportion of enrollments reach completion?
- Where do learners pause or abandon a learning journey?
- How do participation and completion vary by department and persona?
- What additional evidence is needed to evaluate competency development and AI adoption?

Course completion is not treated as proof of competency or business impact.

## Current synthetic sources

| Dataset | Grain | Purpose |
|---|---|---|
| users.csv | One row per learner | Department, persona and country |
| courses.csv | One row per course | Track, level, duration and language |
| enrollments.csv | One row per enrollment | Status and enrollment dates |
| learning_events.csv | One row per learning event | Event type, timestamp and duration |
| feedback.csv | One row per feedback submission | Rating and learner comment |

The sample is small and supports prototyping, not statistical inference or production decisions.

## Target architecture

The project separates two complementary models:

1. **Unity Catalog technical namespace:** metastore, catalog, schema and securable objects.
2. **Unity Catalog Semantics:** Domains/Subdomains, Pages, table Wikis, custom tags, Metric Views and native certification/deprecation signals.

The initial target pattern is one environment-specific catalog such as `dev_learning`, with `bronze`, `silver` and `gold` schemas. Business discovery taxonomy is Corporate Learning > Learning Operations, Data Literacy and AI Enablement. The current CSVs belong to Learning Operations; the other subdomains require additional sources.

See [Architecture](docs/architecture.md), the [Documentation Index](docs/README.md), and the [Data Asset Certification Policy](docs/governance/data_asset_certification.md).

## Repository structure

```text
corporate-learning-lakehouse/
├── assets/                 # Diagrams and implementation evidence
├── data/
│   ├── raw/                # Synthetic source CSVs
│   ├── process/            # Reserved intermediate outputs
│   └── curated/            # Reserved curated extracts
├── docs/
│   ├── business/           # Business context, model and metrics
│   ├── engineering/        # Medallion, quality, SQL and observability
│   ├── governance/         # Governance, semantics and certification policy
│   ├── consumption/        # BI, semantic layer and Genie
│   └── delivery/           # Implementation status
├── notebooks/              # Reserved for executable Databricks notebooks
├── scripts/                # Helper scripts
├── sql/                    # SQL models and DDL
└── tests/                  # Automated tests
```

## How to explore

1. Start with [Architecture](docs/architecture.md).
2. Review the [Business Context](docs/business/business_context.md) and [Data Model](docs/business/data_model.md).
3. Review the [Unity Catalog governance model](docs/governance/data_governance.md).
4. Explore [Domains, Pages, Wikis, Tags and Metric Views](docs/governance/unity_catalog_semantics.md).
5. Review the [Data Asset Certification Policy](docs/governance/data_asset_certification.md).
6. Check [Implementation Status](docs/delivery/implementation_status.md) to distinguish design from working implementation.

## Roadmap

- [ ] Validate source schemas and data contracts.
- [ ] Implement Bronze ingestion.
- [ ] Implement Silver standardization and data quality tests.
- [ ] Build Gold facts, dimensions and marts.
- [ ] Configure Unity Catalog catalogs, schemas, ownership and access.
- [ ] Configure Domains and Subdomains, Pages, table Wikis and approved tags.
- [ ] Implement Metric Views from validated business definitions.
- [ ] Publish AI/BI dashboards.
- [ ] Configure and evaluate Databricks Genie.
- [ ] Add AI adoption, competency and outcome data only when reliable sources exist.
- [ ] Apply native certification status only to assets that pass the documented approval criteria.

## Author

VK Schmitz

Focus: Data Governance, Data Literacy, AI Enablement, corporate learning and data platforms.
