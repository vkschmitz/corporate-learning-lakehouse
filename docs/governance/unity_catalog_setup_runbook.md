# Unity Catalog Semantics Setup Runbook

## Purpose and boundary

This runbook translates the project's business taxonomy into Azure Databricks Unity Catalog Semantics. The repository includes Page and table Wiki drafts, read-only tag inventory SQL and Metric View definitions. These are implementation assets and templates. Domains, Pages and Wikis must still be created or published in the target workspace. Do not mark this runbook as executed until workspace objects are verified.

## Prerequisites

- Unity Catalog enabled in the target Azure Databricks workspace.
- Catalog, schemas and Gold tables created by the pipeline.
- A named business owner and technical steward for each business asset.
- Permissions to create or manage the relevant semantic objects.
- An approved environment boundary distinguishing development from production.
- An approved enterprise tag vocabulary and classification policy.
- Confirm the relevant Unity Catalog Semantics features are enabled for the account/workspace. Wikis are Beta and may be subject to preview availability and regional limitations.

## 1. Create the business Domain and Subdomains

### Target configuration for this workspace

Create the business taxonomy objects, subject to feature availability and permission checks:

- Domain display name: **Corporate Learning**
- Suggested technical slug: `corporate_learning` (use only if the UI/API requires a slug; preserve the display name).
- Subdomain: **Learning Operations**
- Subdomain: **Data Literacy**
- Subdomain: **AI Enablement**

Do not create a second domain if an equivalent object already exists. Inspect existing Domains and Subdomains first, match by stable ID/name, and report any collision.

The current workspace inventory reported only the default **General** domain. Reconfirm this live before creation.

In this project, the current catalog is dev_learning. The user explicitly approved a project-scoped DEV exception: associate every eligible asset in dev_learning.gold with Corporate Learning > Learning Operations. This includes data_quality_results as an operational quality asset. This exception does not apply to Bronze or Silver and does not imply that DEV is production.

- Create the Domain and all three Subdomains if supported.
- Enumerate the live Gold schema first and reconcile the actual inventory with the eight Wiki drafts and the reported baseline of eight Gold tables (seven business/analytical assets plus data_quality_results).
- Associate 100% of eligible Gold tables/views with Learning Operations. Do not omit assets that lack a Wiki draft.
- Associate Metric Views and the Genie Agent with the same business context only if the feature supports those object types; report them separately from Gold tables.
- If the UI/API supports only certain securable types, report unsupported types rather than inventing a workaround.

The proposed taxonomy is:

| Domain | Subdomain | Scope |
|---|---|---|
| Corporate Learning | Learning Operations | Learners, courses, enrollments, learning events and feedback |
| Corporate Learning | Data Literacy | Data learning journeys, assessments and competency evidence, when added |
| Corporate Learning | AI Enablement | AI learning, usage adoption and outcome evidence, when added |

Assign assets to the most accurate business area. All current Gold assets belong to Learning Operations, including the quality results asset as operational metadata. Do not assign assets to Data Literacy or AI Enablement solely because a course title mentions those topics.

Domain/Subdomain availability and administration experience may vary by workspace rollout. Validate current UI and account permissions.

## 2. Create and publish Pages

There are eight Page drafts in [governance/pages](pages/). Import them using the supported bulk-import workflow if the workspace exposes it. If the exact **Bulk import pages** action is available in the current chat/UI, use it; otherwise report the supported import mechanism and do not simulate an unavailable action.

Before publishing, check for existing Pages by title and stable identifier to avoid duplicates. Preserve the eight source files as version-controlled source of truth. Create/update the Pages with their current content, and keep draft status where business owner/steward approval or provisional definitions are still missing.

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

Each Page must link to its relevant Gold assets using the Page's supported related-assets/related-objects capability. The Overview Page must link to every live Gold asset. Use the Page-to-asset matrix in data_governance.md as the initial mapping, but validate against live schemas, joins and Metric Views. Each Page requires an accountable business owner and steward before publication. Validate provisional definitions, especially qualifying event types and eligible enrollment denominator. Keep the content in Draft until the business review is complete.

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

Publish each Wiki only after the corresponding table exists and its grain, source, columns, owner and steward have been validated. Azure Databricks Wiki support is Beta and availability may vary.

## 4. Classification tags and Domain association

For this Corporate Learning project, the approved DEV exception applies only to Domain/Subdomain association of all eligible dev_learning.gold assets. It does not change the separate policy for production certification or security classification. Do not apply business Domain/Subdomain associations to Bronze or Silver. Do not treat dev_learning as production.

The starter [sql/30_classification_tags.sql](../../sql/30_classification_tags.sql) is deliberately read-only. It inventories current tags and candidate Gold tables. It contains a commented future production example; it does not apply tags.

After an approved production boundary exists:
1. Confirm the exact production catalog and approved Gold assets.
2. Obtain business owner and steward approval.
3. Confirm the enterprise tag vocabulary and whether tags are governed.
4. For Corporate Learning DEV, associate every eligible dev_learning.gold table/view with Corporate Learning > Learning Operations; for production environments, follow the approved production policy.
5. Associate serving views, Metric Views, dashboards and Genie Agents only when they are governed consumption assets based on approved production Gold data.
6. Validate tag visibility and record the SQL, principal, timestamp and results.

Tags support classification and discovery. They do not grant or deny access. Enforce access with Unity Catalog privileges, row filters and column masks as required. Do not classify sensitivity without approval from the data owner/privacy function.

## 5. Access control

Design access by group and least privilege. Review effective catalog, schema and object privileges rather than assuming ownership is an adequate access model. Do not add broad grants to learner identifiers or free-text feedback. Test both allowed and denied access paths with representative consumer identities.

## 6. Create Metric Views

Metric Views are reusable semantic objects that define governed business KPIs. They are distinct from ordinary SQL views and are governed as Unity Catalog securable objects.

The repository includes [sql/20_metric_views.sql](../../sql/20_metric_views.sql):
- `mv_course_performance`: weighted completion rate and feedback-count-weighted average rating.
- `mv_learning_engagement`: event count, distinct active learners and recorded minutes, with course and learner dimensions.

Run only after all eight Gold business objects exist and pass validation. Confirm Metric View support, required compute/runtime and permissions in the target workspace. Run [sql/40_metric_view_validation.sql](../../sql/40_metric_view_validation.sql) and preserve the actual query results.

## 7. Certification after semantic setup

Certification is separate from Domains, Pages, Wikis, tags, Metric Views and access controls. Apply native `system.certification_status=certified` only after all criteria in the [Data Asset Certification Policy](data_asset_certification.md) have evidence and named approval. Never certify automatically because an asset is in Gold.

## 8. Verification checklist

- [ ] Current Domain inventory captured, including IDs and parent-child relationships.
- [ ] Corporate Learning Domain exists exactly once.
- [ ] Learning Operations, Data Literacy and AI Enablement Subdomains exist under Corporate Learning.
- [ ] Project-scoped DEV exception applied: every eligible dev_learning.gold table/view is associated with Corporate Learning > Learning Operations; no Bronze/Silver associations.
- [ ] Eight Pages imported without duplicates; publication status and owner/steward gaps recorded.
- [ ] Approved DEV/PRD environment boundary exists.
- [ ] Live Gold inventory reconciled against repository drafts; 100% of eligible Gold assets associated and linked from at least one Page.
- [ ] Corporate Learning Overview Page links to every live Gold asset.
- [ ] Every other Page links to relevant Gold assets per the approved mapping.
- [ ] Core Pages are published with named owners and stewards.
- [ ] Table Wikis are published only for validated tables where feature availability permits.
- [ ] Classification tags follow the approved vocabulary and production-only business association rule.
- [ ] Access grants are configured and tested with least privilege.
- [ ] Metric Views are created and queried successfully.
- [ ] Certification status is applied only to individually approved assets.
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

## Implementation boundary

This repository documents policy and implementation templates. It does not create Databricks Domains, Pages, Wikis, tags, grants, Metric Views or certification state. See [Implementation Status](../delivery/implementation_status.md).
