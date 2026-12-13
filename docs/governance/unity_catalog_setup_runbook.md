# Unity Catalog Semantics Setup Runbook

## Purpose and boundary

This runbook translates the project's business taxonomy into Azure Databricks Unity Catalog Semantics. The repository provides the definitions and metadata templates. Domains, Pages and Wikis are workspace semantic objects and must be created or updated in the target workspace. Do not mark this runbook as executed until the workspace objects are verified.

## Prerequisites

- Unity Catalog enabled in the target Azure Databricks workspace.
- Catalog, schemas and Gold tables created by the pipeline.
- Business owner and technical steward identified.
- Permissions to create or manage the relevant semantic objects.
- Confirm that the relevant Unity Catalog Semantics features are enabled for the account/workspace. Wikis are Beta and may be subject to preview availability and regional limitations.

## 1. Create the business Domain and Subdomains

In the workspace, open the Discover experience and use the Domains management capability available to your account. Create the following taxonomy:

| Domain | Subdomain | Scope |
|---|---|---|
| Corporate Learning | Learning Operations | Learners, courses, enrollments, learning events and feedback |
| Corporate Learning | Data Literacy | Future capability and data learning evidence |
| Corporate Learning | AI Enablement | Future AI learning and adoption evidence |

Assign assets to the most accurate subdomain. The five current synthetic source entities belong to Learning Operations. Do not assign assets to Data Literacy or AI Enablement solely because a course title mentions those topics.

Domain/Subdomain availability and administration experience may vary by workspace rollout. Validate the current UI and account permissions.

## 2. Create Pages for shared business concepts

Create these initial Pages. Each Page should have a named owner, a steward, an approved definition, scope, inclusion/exclusion rules, related assets and known limitations.

| Page | Definition to govern | Related assets |
|---|---|---|
| Corporate Learning Overview | Domain purpose, scope and key business questions | All project assets |
| Learner | Definition and handling of learner identity | dim_learner |
| Course | Course identity and lifecycle | dim_course |
| Enrollment | Enrollment grain, statuses and lifecycle | fact_enrollment |
| Course Completion | Authoritative completion rule and exclusions | fact_enrollment, mv_course_performance |
| Active Learner | Distinct learner with qualifying activity in selected period | mv_learning_engagement |
| Learning Engagement | Event semantics and duration caveats | fact_learning_event, mv_learning_engagement |
| Learning Feedback | Rating scale, response bias and free-text restrictions | fact_feedback, mv_course_performance |

Pages represent concepts that can span multiple tables. Do not use a Page as a substitute for table-specific documentation.

## 3. Publish table Wikis

Wikis document one table each. The feature is Beta and supports managed, external, foreign and streaming tables according to the current Azure documentation. Verify preview availability and regional restrictions before planning production dependency.

Recommended first Wikis:
- `dev_learning.gold.dim_course`
- `dev_learning.gold.fact_enrollment`
- `dev_learning.gold.fact_learning_event`
- `dev_learning.gold.mart_course_performance`
- `dev_learning.gold.mart_learning_engagement`

Use this template:

### Description
One-sentence purpose and intended use.

### Business context
- Domain / Subdomain:
- Business owner:
- Data steward:
- Technical owner:

### Data contract
- Grain:
- Primary key:
- Source:
- Refresh expectation:
- Important columns:

### Quality and limitations
- Quality rules:
- Known exceptions:
- Privacy classification:
- Approved use:
- Prohibited or misleading interpretations:

### Relationships
- Upstream assets:
- Downstream assets:
- Related Pages:
- Related Metric Views:

Publish the Wiki only after the owner/steward review. Keep column-level definitions in table comments or schema documentation where appropriate.

## 4. Apply classification tags

Use the approved enterprise tag vocabulary. Proposed project values:

| Key | Value examples |
|---|---|
| business_domain | corporate_learning |
| business_subdomain | learning_operations |
| medallion_layer | gold |
| data_sensitivity | internal, confidential, restricted |
| data_product | learning_analytics |

Apply tags to the relevant securable objects using the workspace's governed-tag policy. Tags classify and support discovery; they do not grant access. Use Unity Catalog privileges, row filters and column masks for enforcement.

Do not apply the native certification tag as part of this bulk classification step. Certification requires the separate evidence and approval workflow in [Data Asset Certification Policy](data_asset_certification.md).

## 5. Create Metric Views

Metric Views are reusable semantic objects governed by Unity Catalog privileges. The repository includes [sql/20_metric_views.sql](../../sql/20_metric_views.sql), which defines:
- `mv_course_performance`: weighted completion rate and feedback-weighted average rating.
- `mv_learning_engagement`: event count, distinct active learners and recorded minutes, with course and learner dimensions.

Run this SQL only after Gold tables exist and after confirming Metric View support and required compute/runtime in the target workspace. The current Azure documentation states Metric View creation is supported from Databricks Runtime 16.4; the example features and workspace capabilities may require a later runtime. Validate the current feature-availability matrix.

## 6. Certification after semantic setup

Certification is not a substitute for Domains, Pages, Wikis, tags or Metric Views. It is an additional trust/lifecycle signal. Apply `system.certification_status=certified` only after the policy's evidence criteria and owner approval are complete.

## 7. Verification checklist

- [ ] Corporate Learning Domain exists.
- [ ] Learning Operations, Data Literacy and AI Enablement Subdomains exist.
- [ ] Current source and Gold assets are assigned to the correct business area.
- [ ] Core Pages are published and have owners.
- [ ] Table Wikis are published where feature availability permits.
- [ ] Classification tags follow the approved vocabulary.
- [ ] Access grants are independently configured and tested.
- [ ] Metric Views are created and queried successfully.
- [ ] Certification status is applied only to approved assets.
- [ ] Evidence links and dates are recorded in the implementation status.

## Official Azure Databricks references

- [Unity Catalog Semantics overview](https://learn.microsoft.com/en-us/azure/databricks/business-semantics/)
- [Create a Metric View](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/create)
- [Domains and Subdomains](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/domains)
- [Pages](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/pages)
- [Unity Catalog Wikis](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/wikis)
