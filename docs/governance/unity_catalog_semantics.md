# Unity Catalog Semantics: Domains, Pages, Wikis, Tags and Metric Views

## Purpose

This guide maps the business knowledge model for Corporate Learning to Unity Catalog Semantics in Azure Databricks. These capabilities complement the technical object hierarchy. They do not replace catalogs, schemas, tables or permissions.

## 1. Separate the two models

**Technical organization:** metastore > catalog > schema > table, view, volume, function or model.

**Business semantics:** domains and subdomains group assets by business purpose; Pages define governed business concepts; table Wikis document individual tables; tags classify assets; Metric Views define reusable KPIs; certification and deprecation communicate trust and lifecycle.

## 2. Proposed business taxonomy

| Domain | Subdomain | What belongs here |
|---|---|---|
| Corporate Learning | Learning Operations | Learners, courses, enrollments, learning events, feedback |
| Corporate Learning | Data Literacy | Data learning journeys, assessments and competency evidence, when added |
| Corporate Learning | AI Enablement | AI learning, usage adoption and outcome evidence, when added |

The five current CSVs belong primarily to Corporate Learning > Learning Operations. Do not tag current tables as AI Enablement merely because the project has an AI Enablement use case. Classification should reflect the actual data content and intended business purpose.

## 3. Pages

Pages are governed business concept documents for people and Genie One to use as authoritative context.

Recommended initial Pages:

| Page | Definition focus | Related assets |
|---|---|---|
| Corporate Learning Overview | Domain scope, stakeholders, questions and boundaries | All learning assets |
| Learner | What constitutes a learner and how learner identity is handled | users |
| Course | Course identity, attributes and lifecycle | courses |
| Enrollment | Enrollment grain, statuses, eligibility and lifecycle | enrollments |
| Active Learner | Qualifying activity and reporting period | learning_events, metric views |
| Course Completion | Authoritative completion rule and exclusions | enrollments |
| Learning Engagement | Event semantics and duration caveats | learning_events |
| Learning Feedback | Rating scale, response bias and free-text handling | feedback |

A Page should include: business definition, purpose, scope, owner, steward, inclusion and exclusion rules, related assets, related metrics, examples and known limitations.

## 4. Table Wikis (Beta)

Wikis document an individual table's meaning, intended use and sources, and support collaboration on that documentation.

Use a consistent table Wiki template:
- Table purpose and intended use.
- Business owner and technical steward.
- Grain and primary key.
- Source system or source file.
- Upstream and downstream lineage.
- Column definitions and sensitive attributes.
- Refresh expectation.
- Quality rules and known limitations.
- Related Pages and Metric Views.

Example: the Wiki for `gold.fact_enrollment` should state that one row represents one enrollment, identify the source enrollment entity, define completion status handling, list its learner and course relationships, and link to the Enrollment and Course Completion Pages.

## 5. Tags

Tags provide metadata for classification and discovery. Tags do not grant or deny access.

Suggested tag vocabulary, subject to the workspace's governed-tag capabilities and enterprise policy:

| Tag key | Example values | Use |
|---|---|---|
| business_domain | corporate_learning | Business domain |
| business_subdomain | learning_operations, data_literacy, ai_enablement | Business subdomain |
| medallion_layer | bronze, silver, gold | Data processing layer |
| data_sensitivity | internal, confidential, restricted | Sensitivity classification |
| data_product | learning_analytics | Data product |
| lifecycle_status | draft, validated, certified, deprecated | Lifecycle metadata |

Apply tags consistently to relevant assets. Do not treat a tag such as `restricted` as a substitute for Unity Catalog grants, row filters or column masks.

## 6. Metric Views

Metric Views are reusable SQL objects for governed business KPIs. They should be introduced after the Gold model and metric definitions have been validated.

Candidate measures:
- Enrollment Count.
- Completed Enrollment Count.
- Completion Rate.
- Enrolled Learners.
- Active Learners.
- Learning Event Count.
- Recorded Learning Minutes.
- Average Course Rating.

For each metric, document grain, dimensions, numerator, denominator, filters, exclusions, owner and validation query. The current repository contains metric definitions as documentation, not deployed Metric Views.

## 7. Certification and deprecation

Certify an asset only after its owner, definition, quality checks, lineage and intended use are validated. Deprecate assets that are replaced, misleading or no longer supported, and provide a replacement reference.

## 8. Practical implementation sequence

1. Create the technical catalogs and schemas.
2. Register and validate Bronze, Silver and Gold assets.
3. Assign owners and apply access controls.
4. Create Domains and Subdomains for business discovery.
5. Add table descriptions and table Wikis.
6. Create Pages for authoritative business concepts.
7. Apply approved tags.
8. Implement Metric Views from validated Gold data.
9. Evaluate certification and deprecation signals.
10. Configure Genie using curated assets and verified business context.

## 9. Documentation references

- [Unity Catalog Semantics](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/)
- [Domains and Subdomains](https://learn.microsoft.com/en-us/azure/databricks/uc-semantic/domains)
- [Pages](https://learn.microsoft.com/en-us/azure/databricks/uc-semantic/pages)
- [Unity Catalog Wikis](https://learn.microsoft.com/en-us/azure/databricks/uc-semantic/wikis)
- [Unity Catalog metric views](https://learn.microsoft.com/en-us/azure/databricks/metric-views/)
- [What is Unity Catalog?](https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog)
- [Unity Catalog best practices](https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog/best-practices)

Feature availability and preview status can change. Validate the current Azure Databricks workspace before implementation.
