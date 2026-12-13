# Corporate Learning Lakehouse: Architecture and Governance Blueprint

## 1. Purpose

This document is the architectural source of truth for the Corporate Learning Lakehouse portfolio project. It connects the business domain, the Azure Databricks implementation model, the Unity Catalog governance model and the analytical consumption layer.

The repository now contains synthetic source CSVs, starter PySpark notebooks, SQL scripts, local tests, a GitHub Actions workflow and a Databricks Asset Bundle. These are committed artifacts, not proof of workspace execution. Databricks resources, deployed Delta tables, Unity Catalog configuration, dashboards and Genie assets must be treated as planned until implementation evidence is recorded.

## 2. Architecture at a glance

```text
BUSINESS DOMAIN: CORPORATE LEARNING
  Learning Operations | Data Literacy | AI Enablement
                         |
                         v
SOURCES
  Learners | Courses | Enrollments | Learning Events | Feedback
                         |
                         v
INGESTION
  Governed Unity Catalog Volume / future LMS integration
                         |
                         v
UNITY CATALOG: TECHNICAL ORGANIZATION
  Catalog: environment / isolation boundary
    Schema: bronze | silver | gold
      Tables | Views | Volumes | Functions | Models
                         |
                         v
MEDALLION DATA FLOW
  Bronze: source-aligned and traceable
  Silver: standardized and validated
  Gold: business-ready facts, dimensions and marts
                         |
                         v
BUSINESS SEMANTICS
  Domains and Subdomains: business discovery taxonomy
  Pages: governed business concepts and definitions
  Table Wikis: table-specific meaning, use and sources
  Genie Ontology: unified modeled and learned business context for Genie experiences
  Custom tags: classification and discovery
  Metric Views: governed KPI definitions
  Native certification status: certified / deprecated
                         |
                         v
CONSUMPTION
  Databricks AI/BI | Databricks Genie | SQL / downstream BI

CROSS-CUTTING GOVERNANCE
  Ownership | Stewardship | Access | Privacy | Quality
  Lineage | Certification | Deprecation | Audit | Observability
```

## 3. Business domain model

The primary domain is **Corporate Learning**. Data Literacy and AI Enablement are business subdomains or capability areas in this project context, not separate technical layers.

| Level | Proposed value | Description |
|---|---|---|
| Domain | Corporate Learning | Business area responsible for learning experiences and capability development |
| Subdomain | Learning Operations | Learners, courses, enrollments, learning events and feedback |
| Subdomain | Data Literacy | Learning journeys and capability development related to data |
| Subdomain | AI Enablement | AI learning, enablement and adoption evidence |

The current five CSV files support Learning Operations. Data Literacy and AI Enablement are future analytical extensions until dedicated data sources are added.

Unity Catalog Domains and Subdomains provide business-aligned discovery. They do not replace the technical catalog-schema-object namespace. Follow [the Unity Catalog Semantics Setup Runbook](governance/unity_catalog_setup_runbook.md) to configure the taxonomy in the workspace.

## 4. Unity Catalog technical organization

Unity Catalog uses the three-level namespace `catalog.schema.object`. Catalogs are the primary unit of data isolation and access organization. Schemas organize assets within a catalog.

The committed bootstrap script creates:
- Catalog: `dev_learning`.
- Schemas: `bronze`, `silver`, `gold`.
- Volume: `dev_learning.bronze.landing`.

Example fully qualified name: `dev_learning.silver.enrollments`.

The naming convention is a starter development pattern. For larger deployments, separate catalogs such as `dev_learning`, `test_learning` and `prod_learning` may be appropriate when justified by environment, workspace, ownership or access boundaries.

## 5. Medallion data architecture

### Bronze
The committed ingestion notebook reads the five CSVs from the governed landing volume, adds ingestion metadata and writes Delta tables. The starter supports full refresh only.

### Silver
The committed standardization notebook trims text, parses dates/timestamps, casts numeric fields and normalizes enrollment status.

### Quality gate
The committed quality notebook checks primary keys, referential integrity, rating range, duration validity, status domain and completion-date consistency. Critical failures stop the pipeline before Gold publication. Results are appended to `gold.data_quality_results`.

### Gold
The committed Gold notebook publishes dimensions, facts and marts. Enrollment and feedback aggregates are calculated independently before joining in course performance to avoid fact-to-fact fan-out.

## 6. Unity Catalog Semantics

| Capability | Architectural responsibility | Project implementation artifact |
|---|---|---|
| Domains and Subdomains | Business discovery taxonomy | [Setup runbook](governance/unity_catalog_setup_runbook.md) |
| Pages | Governed business concepts and definitions | Page definitions in setup runbook |
| Table Wikis (Beta) | Collaborative table-specific documentation | Wiki template in setup runbook |
| Custom tags | Classification and discovery metadata | Tag vocabulary in governance docs |
| Metric Views | Reusable governed KPI logic | [sql/20_metric_views.sql](../sql/20_metric_views.sql) |
| Genie Ontology | Unified modeled and learned business context | [Genie Ontology operating model](governance/genie_ontology_operating_model.md) |
| Native certification status | Trust and lifecycle signal | [Certification policy](governance/data_asset_certification.md) |

Metric Views are not ordinary SQL views. The project includes two native Metric View definitions: course performance and learning engagement. Validate runtime, permissions and feature availability in the target workspace before running the script.

## 7. Governance operating model

| Role | Accountability |
|---|---|
| Business data owner | Purpose, business definitions, access requirements and quality thresholds |
| Data steward | Glossary, metadata, issue triage and business rule alignment |
| Data platform owner | Platform controls, reliability and access foundations |
| Data / analytics engineer | Ingestion, transformations, tests and technical lineage |
| Data consumer | Appropriate use of published data and metrics |

Ownership should be assigned to accountable groups where possible. Grant privileges using groups and least privilege. Use service principals for automated production jobs.

## 8. Security, privacy and access

- Classify learner and organizational data before publication.
- Minimize direct identifiers in analytical outputs.
- Restrict free-text feedback and apply purpose limitation.
- Define retention and deletion requirements before using real learner data.
- Distinguish metadata discovery from permission to query data.
- Use Unity Catalog privileges, row filters and column masks where required.
- Review audit logs, lineage and access requests.

## 9. Data asset certification and deprecation

Certification is a trust signal, not an automatic consequence of being in Gold. Candidate assets must meet the minimum evidence criteria: owner and steward, approved definition, grain and keys, automated quality checks, lineage, freshness, security/privacy review and consumer documentation.

Azure Databricks documents the managed system tag `system.certification_status` with values `certified` and `deprecated`. Intermediate states belong to an internal workflow. The repository does not apply this tag to any live asset.

See the [Data Asset Certification and Deprecation Policy](governance/data_asset_certification.md).

## 10. Current sources and analytical limits

The repository contains synthetic CSVs for learners, courses, enrollments, learning events and feedback. It does not contain dedicated AI interaction telemetry, competency assessments, validated skill measures, cost data or organizational outcome measures.

Therefore:
- Participation can be measured from enrollment records.
- Engagement can be approximated from qualifying learning events, after validating event semantics.
- Completion can be measured from an agreed enrollment status rule.
- Competency gain and business impact cannot be inferred from course completion alone.
- AI adoption and productivity impact require additional evidence sources.

## 11. Implementation status

The workspace audit dated 2026-12-13 reports that the Corporate Learning catalog, landing volume, five Bronze tables, five Silver tables and 17/17 quality checks are implemented in the development workspace. The eight Gold business models remain blocked at notebook 04; Corporate Metric Views and the Corporate Learning Genie Agent have not been created. The audit also reports a separate Gaming & Academic schema-per-layer migration, with post-migration notebook and dashboard validation still pending.

Unity Catalog Domains/Subdomains, Pages, Wikis, custom tags, explicit grants, certification and a DEV/PRD boundary are not reported as configured. The `workspace` catalog name does not establish production status. These are workspace-reported facts and must be backed by reproducible Databricks evidence before being treated as independently verified. See [Implementation Status](delivery/implementation_status.md), the [Genie Ontology Operating Model](governance/genie_ontology_operating_model.md) and [Genie Code and Agent-Assisted Development](consumption/genie_code_and_agents.md).

## 12. Gaming & Academic workspace migration target

A separate Gaming & Academic Analytics workload has a documented schema-per-layer target under the existing workspace catalog: `learning_bronze`, `learning_silver`, `learning_gold`, `learning_serving` and `learning_ops`. This is a separate workspace migration target and does not silently change the starter pipeline's `dev_learning.bronze/silver/gold` namespace.

For this workload, official Domain/Subdomain associations are reserved for approved business assets in the production Gold boundary. Serving views, dashboards and Genie Spaces may be associated only when they are governed consumption assets based on approved Gold production data. Bronze, Silver, development Gold and operational assets are not assigned the production business taxonomy by default.

See [Gaming & Academic Workspace Migration Target](architecture/gaming_academic_workspace_migration.md). This is a target design; do not treat it as evidence of completed workspace changes.
