# Unity Catalog Semantics Setup Runbook

## Purpose and boundary

This runbook translates the project's business taxonomy into Azure Databricks Unity Catalog Semantics. The repository includes Page and table Wiki content drafts, a classification-tag SQL script and Metric View definitions. These are deployment assets and templates. Domains, Pages and Wikis must still be created or published in the target workspace. Do not mark this runbook as executed until workspace objects are verified.

## Prerequisites

- Unity Catalog enabled in the target Azure Databricks workspace.
- Catalog, schemas and Gold tables created by the pipeline.
- Business owner and technical steward identified.
- Permissions to create or manage the relevant semantic objects.
- Confirm that the relevant Unity Catalog Semantics features are enabled for the account/workspace. Wikis are Beta and may be subject to preview availability and regional limitations.

## 1. Create the business Domain and Subdomains

In the workspace, open the Discover experience and use the Domains management capability available to your account. Create:

| Domain | Subdomain | Scope |
|---|---|---|
| Corporate Learning | Learning Operations | Learners, courses, enrollments, learning events and feedback |
| Corporate Learning | Data Literacy | Future capability and data learning evidence |
| Corporate Learning | AI Enablement | Future AI learning and adoption evidence |

Assign assets to the most accurate subdomain. The five current synthetic source entities belong to Learning Operations. Do not assign assets to Data Literacy or AI Enablement solely because a course title mentions those topics.

Domain/Subdomain availability and administration experience may vary by workspace rollout. Validate the current UI and account permissions.

## 2. Create and publish Pages

Create Pages from the drafts in [governance/pages](pages/):

| Page | Draft file | Main concept |
|---|---|---|
| Corporate Learning Overview | [corporate_learning_overview.md](pages/corporate_learning_overview.md) | Domain scope and business questions |
| Learner | [learner.md](pages/learner.md) | Learner identity and privacy |
| Course | [course.md](pages/course.md) | Course identity and attributes |
| Enrollment | [enrollment.md](pages/enrollment.md) | Enrollment grain and lifecycle |
| Course Completion | [course_completion.md](pages/course_completion.md) | Completion definition and denominator |
| Active Learner | [active_learner.md](pages/active_learner.md) | Qualifying activity |
| Learning Engagement | [learning_engagement.md](pages/learning_engagement.md) | Events and recorded duration |
| Learning Feedback | [learning_feedback.md](pages/learning_feedback.md) | Ratings and response bias |

Each Page should have an accountable business owner and steward before publication. Validate the provisional definitions, especially qualifying event types and eligible enrollment denominator.

Pages represent concepts that can span multiple tables. Do not use a Page as a substitute for table-specific documentation.

## 3. Publish table Wikis

Wikis document one table each. They are distinct from Pages: a Wiki documents one table; a Page defines a business concept that can span many assets.

Drafts are available under [governance/table_wikis](table_wikis/):
- [dim_learner](table_wikis/dim_learner.md)
- [dim_course](table_wikis/dim_course.md)
- [fact_enrollment](table_wikis/fact_enrollment.md)
- [fact_learning_event](table_wikis/fact_learning_event.md)
- [fact_feedback](table_wikis/fact_feedback.md)
- [mart_course_feedback](table_wikis/mart_course_feedback.md)
- [mart_course_performance](table_wikis/mart_course_performance.md)
- [mart_learning_engagement](table_wikis/mart_learning_engagement.md)

Azure Databricks currently documents Wiki support for managed, external, foreign and streaming tables. The feature is Beta and has availability/region limitations. Verify workspace availability before relying on it operationally.

Publish the Wiki only after owner/steward review. Keep column-level definitions in table comments or schema documentation where appropriate.

## 4. Apply classification tags

The starter SQL is [sql/30_classification_tags.sql](../../sql/30_classification_tags.sql). Run it after the Bronze, Silver and Gold tables exist.

The script applies these ordinary object tags:
- `business_domain=corporate_learning`
- `business_subdomain=learning_operations`
- `medallion_layer=bronze|silver|gold`
- `data_product=learning_analytics`

These are ungoverned classification tags in the starter script. If the enterprise requires governed tags, an account-level administrator must define the governed keys, allowed values and permissions first, then align the SQL to those governed definitions. Do not create duplicate or conflicting tag keys.

Tags support classification and discovery. They do not grant or deny access. Enforce access with Unity Catalog privileges, row filters and column masks as required. The SQL script does not classify sensitivity because that classification must be approved by the data owner/privacy function.

## 5. Create Metric Views

Metric Views are reusable semantic objects that define governed business KPIs. They are distinct from ordinary SQL views and are governed as Unity Catalog securable objects.

The repository includes [sql/20_metric_views.sql](../../sql/20_metric_views.sql):
- `mv_course_performance`: weighted completion rate and feedback-count-weighted average rating.
- `mv_learning_engagement`: event count, distinct active learners and recorded minutes, with course and learner dimensions.

Run this SQL only after Gold tables exist and after confirming Metric View support and required compute/runtime in the target workspace. Azure Databricks documentation states Metric View creation is supported from Databricks Runtime 16.4; individual YAML features may require a later runtime. Validate the current feature-availability matrix.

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
- [ ] Evidence links and dates are recorded in implementation status.

## Official Azure Databricks references

- [Unity Catalog Semantics overview](https://learn.microsoft.com/en-us/azure/databricks/business-semantics/)
- [Create a Metric View](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/metric-views/create)
- [Domains and Subdomains](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/domains)
- [Pages](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/pages)
- [Unity Catalog Wikis](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/wikis)
- [Apply tags to Unity Catalog securable objects](https://learn.microsoft.com/en-us/azure/databricks/database-objects/tags)
- [SET TAG SQL reference](https://learn.microsoft.com/en-us/azure/databricks/sql/language-manual/sql-ref-syntax-ddl-set-tag)
- [Mark data as certified or deprecated](https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog/)
