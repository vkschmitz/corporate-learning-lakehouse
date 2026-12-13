# Corporate Learning Lakehouse: Architecture and Governance Blueprint

## 1. Purpose

This document is the architectural source of truth for the Corporate Learning Lakehouse portfolio project. It connects the business domain, the Azure Databricks implementation model, the Unity Catalog governance model and the analytical consumption layer.

The architecture is a target design. The repository currently contains synthetic CSV sources and documentation. Databricks resources, executable pipelines, dashboards, Unity Catalog objects and Genie configuration must be treated as planned until implementation evidence is committed.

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
  File landing / future LMS integration
                         |
                         v
UNITY CATALOG: TECHNICAL ORGANIZATION
  Catalog: environment / isolation boundary
    Schema: project or Medallion layer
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
  Table Wikis: meaning, use, sources and collaboration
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

The primary domain is **Corporate Learning**. Data Literacy and AI Enablement are business subdomains or capability areas within this project context, not separate technical layers.

| Level | Proposed value | Description |
|---|---|---|
| Domain | Corporate Learning | Business area responsible for learning experiences and capability development |
| Subdomain | Learning Operations | Learners, courses, enrollments, learning events and feedback |
| Subdomain | Data Literacy | Learning journeys and capability development related to data |
| Subdomain | AI Enablement | AI learning, enablement and adoption evidence |

The current five CSV files support Learning Operations. Data Literacy and AI Enablement are represented as future analytical extensions until dedicated data sources are added.

### Unity Catalog Domains and Subdomains

Use Unity Catalog Domains and Subdomains to make governed assets discoverable by business purpose. They are an organizational and discovery layer. They do not replace the physical/logical Unity Catalog namespace of metastore, catalog, schema and object.

Recommended initial taxonomy:
- Corporate Learning
  - Learning Operations
  - Data Literacy
  - AI Enablement

Assign each data asset to the most relevant business domain/subdomain according to the organization's actual configuration and Databricks feature availability.

## 4. Unity Catalog technical organization

Unity Catalog uses the three-level namespace `catalog.schema.object`. Catalogs are the primary unit of data isolation and access organization. Schemas organize assets within a catalog. Tables, views, volumes, functions and models are objects within schemas.

### Recommended project pattern

For a small portfolio project, avoid creating a separate catalog for every business subdomain or every Medallion layer without an isolation requirement.

A practical target pattern is:

```text
<environment>_learning
  ├── bronze
  │    ├── users
  │    ├── courses
  │    ├── enrollments
  │    ├── learning_events
  │    └── feedback
  ├── silver
  │    ├── users
  │    ├── courses
  │    ├── enrollments
  │    ├── learning_events
  │    └── feedback
  └── gold
       ├── dim_learner
       ├── dim_course
       ├── fact_enrollment
       ├── fact_learning_event
       ├── fact_feedback
       └── mart_learning_engagement
```

Example fully qualified name: `dev_learning.silver.enrollments`.

For a larger multi-environment deployment, use separate catalogs such as `dev_learning`, `test_learning` and `prod_learning`, subject to actual isolation, workspace and access requirements. Keep grants group-based and least-privilege. Production ownership should belong to groups rather than individual users.

### Catalog, schema and object responsibilities

| Object | Architectural responsibility | Project example |
|---|---|---|
| Metastore | Regional top-level governance container | Azure Databricks metastore |
| Catalog | Isolation and high-level access boundary | dev_learning |
| Schema | Project or processing-layer organization | bronze, silver, gold |
| Table | Governed structured data | silver.enrollments |
| View | Logical query abstraction | vw_learning_completion |
| Volume | Governed file storage | landing_files |
| Function | Reusable logic | approved helper function |
| Model | Governed ML/AI model asset | future learning model |

Use managed tables and volumes by default for new managed lakehouse assets. Use external volumes for governed access to landing/staging files when the source and ingestion design requires it. Choose external tables only when data must remain in externally managed storage or another justified scenario applies.

## 5. Medallion data architecture

### Bronze
Preserve source-aligned records and add ingestion metadata such as `_ingested_at`, `_source_file`, `_source_system`, `_batch_id` and optional `_record_hash`.

### Silver
Standardize names and types, validate primary and foreign keys, resolve duplicates using documented rules, standardize status values and quarantine invalid records.

### Gold
Publish business-ready dimensions, facts and marts at declared grains. Avoid fact-to-fact joins that multiply records.

### Semantic layer
Expose approved business concepts and measures consistently to dashboards, SQL consumers and Genie. Do not duplicate metric logic independently in each dashboard.

## 6. Unity Catalog Semantics: Domains, Pages, Wikis, Tags and Metric Views

These capabilities complement the technical object hierarchy. They are not interchangeable.

| Capability | What it organizes or documents | How this project should use it |
|---|---|---|
| Domains and Subdomains | Business-aligned grouping of data assets for discovery | Corporate Learning > Learning Operations, Data Literacy, AI Enablement |
| Pages | Governed business concepts and authoritative definitions for users and Genie One | Learning Enrollment, Active Learner, Course Completion, Learning Engagement |
| Table Wikis (Beta) | Collaborative documentation of a table's meaning, intended use and sources | Wiki for each important Gold table, including grain, columns, source and caveats |
| Custom tags | Classification and discovery attributes applied to governed assets | domain, subdomain, layer, data_sensitivity, data_product |
| Metric Views | Reusable governed business KPI definitions | Enrollment Count, Completion Rate, Active Learners, Recorded Learning Minutes |
| Native certification status | Trust and lifecycle signal | `system.certification_status=certified` or `deprecated` after approval |

### Proposed Pages

1. **Corporate Learning Overview**: scope, personas, source systems and key business questions.
2. **Learning Enrollment**: definition, lifecycle, eligibility and exclusions.
3. **Active Learner**: qualifying activity, measurement period and caveats.
4. **Course Completion**: authoritative completion rule and denominator.
5. **Learning Engagement**: interpretation of events and recorded duration.
6. **Data Literacy and AI Enablement**: future scope, evidence requirements and boundaries.

### Proposed table Wiki template

For each important table, document:
- Business purpose and intended use.
- Business owner and technical steward.
- Grain and primary key.
- Source and transformation lineage.
- Column definitions and sensitive fields.
- Refresh expectation.
- Quality rules and known limitations.
- Related Pages, metrics and downstream assets.

### Proposed custom tags

| Tag key | Example values | Purpose |
|---|---|---|
| business_domain | corporate_learning | Business classification |
| business_subdomain | learning_operations | More granular business context |
| medallion_layer | bronze, silver, gold | Processing layer |
| data_sensitivity | public, internal, confidential, restricted | Sensitivity classification, aligned to enterprise policy |
| data_product | learning_analytics | Data product grouping |
| lifecycle_status | draft, validated, approved_for_certification | Optional internal readiness workflow metadata |

Do not use a custom tag as a substitute for Databricks certification. The managed system tag `system.certification_status` has its own documented values, `certified` and `deprecated`. It is not a maturity scale. See the [Data Asset Certification and Deprecation Policy](governance/data_asset_certification.md).

Tags are metadata, not access controls by themselves. Use Unity Catalog privileges and applicable row filters or column masks to enforce access. Governed tags and tag policies must be checked against the features available in the target Azure Databricks workspace.

## 7. Governance operating model

| Role | Accountability |
|---|---|
| Business data owner | Purpose, business definitions, access requirements and quality thresholds |
| Data steward | Glossary, metadata, issue triage and business rule alignment |
| Data platform owner | Platform controls, reliability and access foundations |
| Data / analytics engineer | Ingestion, transformations, tests and technical lineage |
| Data consumer | Appropriate use of published data and metrics |

Ownership should be assigned to accountable groups where possible, especially for production assets. Grant privileges using groups and least privilege. Use service principals for automated production jobs.

## 8. Security, privacy and access

- Classify learner and organizational data before publication.
- Minimize direct identifiers in analytical outputs.
- Restrict free-text feedback and apply purpose limitation.
- Define retention and deletion requirements before using real learner data.
- Use `BROWSE` for discovery where appropriate, without confusing metadata visibility with data access.
- Use `USE CATALOG`, `USE SCHEMA` and object privileges deliberately.
- Consider row filters and column masks for sensitive data.
- Review audit logs, lineage and access requests.

## 9. Data asset certification and deprecation

Certification is a trust signal, not an automatic consequence of being in Gold. Candidate assets must meet the minimum evidence criteria: owner and steward, approved definition, grain and keys, automated quality checks, lineage, freshness, security/privacy review and consumer documentation.

Azure Databricks documents the managed system tag `system.certification_status` with values `certified` and `deprecated`. Intermediate states such as draft, in validation and approved for certification belong to an internal workflow, not to this system tag. Confirm object-type support and required privileges in the target Azure Databricks workspace before applying it.

The project policy, proposed candidate matrix and SQL examples are in [Data Asset Certification and Deprecation Policy](governance/data_asset_certification.md). The current repository does not apply the tag to any live asset.

## 10. Current sources and analytical limits

The repository currently contains synthetic CSV files for learners, courses, enrollments, learning events and feedback. It does not contain dedicated AI interaction telemetry, competency assessments, validated skill measures, cost data or organizational outcome measures.

Therefore:
- Participation can be measured from enrollment records.
- Engagement can be approximated from qualifying learning events, after validating event semantics.
- Completion can be measured from an agreed enrollment status rule.
- Competency gain and business impact cannot be inferred from course completion alone.
- AI adoption and productivity impact require additional evidence sources.

## 11. Implementation status

This is a target architecture and governance blueprint. The GitHub repository does not currently deploy Unity Catalog, create Domains, Pages, Wikis, tags or Metric Views, apply certification statuses, or provision Databricks resources. These items become implemented only after configuration and evidence are committed. See [Implementation Status](delivery/implementation_status.md).

## 12. Architecture decision summary

| Decision | Rationale |
|---|---|
| Corporate Learning is the primary business domain | Aligns the repository purpose and source data |
| Domains/Subdomains model business discovery | Keeps business taxonomy separate from technical storage hierarchy |
| Catalogs isolate; schemas organize | Follows Unity Catalog object model |
| Bronze/Silver/Gold are schemas in the initial project pattern | Avoids unnecessary catalog proliferation for a small project |
| Pages define reusable business concepts | Supports consistent interpretation by people and Genie |
| Table Wikis document table-specific meaning | Captures table grain, sources and operational context |
| Custom tags classify but do not grant access | Separates metadata from security enforcement |
| Metric Views govern KPIs | Reduces metric drift across consumers |
| Native certification status signals trust/lifecycle | Separates certified/deprecated from internal readiness states |
| Governance is cross-cutting | Connects ownership, privacy, quality, lineage and access |
