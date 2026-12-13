# Data Asset Certification and Deprecation Policy

## 1. Purpose and scope

This policy defines how Corporate Learning Lakehouse assets become trusted for business use in Azure Databricks. It separates the native Databricks certification signal from the project's internal readiness workflow.

**Workspace-reported baseline (2026-12-13):** Corporate Learning has a reported inventory of 9 tables and 2 Metric Views in `dev_learning.gold`. The project Domain and Subdomain structure and eight Pages are reported as published. No asset has been reported as natively certified. This repository records owner-supplied workspace evidence; it does not independently query the workspace.

## 2. Native Databricks certification signal

The managed system tag `system.certification_status` represents the native trust/lifecycle signal:

- `certified`: reviewed and approved for trusted use.
- `deprecated`: outdated, replaced, or not recommended for new use.

This is not a maturity scale. Do not use native tag values for Draft, In Validation, or Approved for Certification.

The system tag is distinct from Databricks product/professional certifications, custom business metadata tags, and the internal approval workflow.

Microsoft's current public support list names catalogs, schemas, tables, views, volumes, functions, registered models, dashboards, Genie Agents, Databricks Apps and notebooks. It does not explicitly list Metric Views or Pages. The owner-supplied 2026-12-13 workspace audit reported Metric Views as supported and described a curator-permission path for Pages, but this conflicts with or goes beyond the public support list. Treat Metric View and Page certification capability as **unconfirmed** until the exact operation is demonstrated in the target workspace and validated with the platform owner. Do not use SQL `SET TAG` on Metric Views or Pages based solely on the audit narrative. For supported Unity Catalog securables, Microsoft documents `ASSIGN` on the governed system tag and object ownership or the required `APPLY TAG`, `USE SCHEMA` and `USE CATALOG` privileges.

Official documentation: [Azure Databricks data governance and certification](https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog/).

## 3. Internal readiness workflow

Use these internal states in the GitHub register or governance workflow:

1. **Draft:** asset is being designed or documented.
2. **In Validation:** technical, data-quality, security, and business checks are underway.
3. **Approved for Certification:** required evidence has been reviewed and the designated Business Owner and Data Steward have explicitly approved.
4. **Certified:** the native Databricks `system.certification_status=certified` signal has been applied by an authorized principal after approval.
5. **Deprecated:** the asset is no longer recommended for new use; apply the native `deprecated` signal where supported and approved.

The first three states are internal workflow states, not native system-tag values. Never invent custom values for the managed system tag.

## 4. Minimum certification criteria

An asset is eligible only when all applicable criteria have documented evidence:

| Criterion | Required evidence |
|---|---|
| Business accountability | Named Business Owner and Data Steward, with explicit approval |
| Purpose and scope | Intended use, consumers, exclusions, limitations, and support contact |
| Business definition | Approved definition, grain, keys, and metric logic where applicable |
| Technical validity | Schema, data types, keys, relationship and referential-integrity checks |
| Data quality | Automated critical checks, passing results, thresholds, exceptions, and remediation path |
| Lineage | Traceable source and transformation path |
| Freshness and operations | Agreed refresh expectation, monitoring, failure handling, and operational owner |
| Security and privacy | Classification, least-privilege access, sensitive-field treatment, and approved purpose |
| Consumer readiness | Table Wiki or equivalent documentation, related Page, and downstream-use context |
| Change management | Versioning, change review, support contact, and replacement/deprecation approach |

A passing pipeline run is evidence, not automatic certification of every output. Map tests to individual assets and review each asset independently. Certification does not replace access control, privacy review, data contracts, or ongoing monitoring. Reassess after material changes to schema, logic, source, purpose, or risk.

## 5. Corporate Learning audited inventory and eligibility

The owner-supplied, read-only Unity Catalog audit dated 2026-12-13 (run `c13555b6`) reports 11 objects in `dev_learning.gold`: 9 managed tables and 2 Metric Views. All 11 are reported associated with `corporate_learning/learning_operations`. The audit reports zero declared catalog constraints, no formal Business Owners or Data Stewards, no `data_sensitivity` classification, no native certification tags, and no eligible assets at this time.

| Asset | Live type reported | Internal state | Certification disposition / principal blockers |
|---|---|---|---|
| `dim_learner` | MANAGED table | In Validation | Conditional. Assign owner/steward; classify personal data; approve purpose and minimization; document masking for `name`; review access. |
| `dim_course` | MANAGED table | In Validation | High priority. Assign owner/steward; add comment; declare key/constraints; define freshness and monitoring; approve business definitions. |
| `fact_enrollment` | MANAGED table | In Validation | High priority. Assign owner/steward; add comment; declare grain/key constraints; define freshness and continuous monitoring; approve completion rules. |
| `fact_learning_event` | MANAGED table | In Validation | Assign owner/steward; document event taxonomy and qualifying-event definition; add constraints/comment; define freshness and monitoring. |
| `fact_feedback` | MANAGED table | In Validation | Assign owner/steward; document response-bias caveat and consumption restrictions; review privacy; add constraints/comment and monitoring. |
| `mart_course_feedback` | MANAGED table | In Validation | Assign owner/steward; approve aggregation and grain; document privacy/consumer restrictions; add constraints/comment and monitoring. |
| `mart_course_performance` | MANAGED table | In Validation | High priority. Assign owner/steward; approve measures and aggregation definitions; add constraints/comment; define freshness and monitoring. |
| `mart_learning_engagement` | MANAGED table | In Validation | High priority. Assign owner/steward; approve Active Learner and engagement definitions; add constraints/comment; define freshness and monitoring. |
| `data_quality_results` | MANAGED table | In Validation | Operational support asset. Keep in inventory, but not a consumer-facing certification candidate under the current policy. |
| `mv_course_performance` | METRIC_VIEW | In Validation | Assess after source tables. Assign owner/steward; validate measures, aggregation and non-additivity behavior (GL-010). |
| `mv_learning_engagement` | METRIC_VIEW | In Validation | Assess after source tables. Assign owner/steward; validate measures, aggregation and non-additivity behavior (GL-010). |

The audit reports 17/17 quality checks passing in one manual execution. This is a point-in-time result, not continuous monitoring or asset-level certification. Data Quality Monitoring returned `HEALTH_STATUS_UNMONITORED`. The audit also reports that grain/key columns were inspected but no catalog constraints were declared. Active Learner and Completion definitions remain provisional in Pages and require business approval.

Metric Views remain in the inventory and internal readiness workflow, but native certification support is unresolved: the supplied workspace audit reports support, while Microsoft's public supported-object list does not explicitly include Metric Views. Validate the exact workspace capability before planning native tag application. Semantic validation, including additive/non-additive behavior, and source-table readiness are required regardless.

The operational `data_quality_results` table remains in the inventory with internal state In Validation for governance tracking, but is not a certification candidate unless its business purpose changes and the policy is formally revised.

## 6. Native tag application boundary

Applying a native certification or deprecation status is a governed change. The 2026-12-13 audit reports no `system.certification_status` tags in Gold and confirms that no tag was applied during the read-only assessment. It requires:
- Confirmed object existence and supported object type.
- Completed evidence record.
- Explicit approval by the designated Business Owner and Data Steward.
- Confirmation of the authorized principal and required workspace privileges.
- A recorded change/commit or approval reference.

Illustrative SQL only; do not execute without the preceding approvals and permission checks:

```sql
SET TAG ON TABLE dev_learning.gold.fact_enrollment
  `system.certification_status` = `certified`;
```

The exact syntax, supported object types, tag privileges, and required object privileges must be checked against the current workspace documentation and configuration. This policy does not authorize applying tags.

## 7. Deprecation procedure

Before marking an asset deprecated:

1. Record the reason and approving owner.
2. Identify a replacement, if one exists.
3. Identify downstream Pages, Wikis, Metric Views, dashboards, Genie instructions, jobs, queries, and applications.
4. Notify known consumers and update documentation.
5. Obtain approval and verify native tag support and permissions.
6. Apply the native `deprecated` status where supported.
7. Retain or remove the asset according to retention, audit, and platform policies. Deprecation alone does not delete data or revoke access.

## 8. Roles and review

- **Business Owner:** approves business definition, intended use, and fitness.
- **Data Steward:** coordinates metadata, evidence, review, and consumer communication.
- **Technical Owner:** supplies lineage, tests, freshness, and operational evidence.
- **Platform/Security Owner:** validates permissions, security controls, and supported workspace capabilities.

A creator or technical owner ID is not automatically a formally designated Business Owner or Data Steward. Record unassigned roles as pending; do not infer them from the account that created an object.

Define a review cadence and escalation path before production rollout. Reassess certification after material changes or recurring quality incidents.

## 9. Audit reference and implementation boundary

The detailed owner-supplied audit snapshot, including evidence, per-object status, limitations and remediation sequence, is recorded in [Certification Readiness Audit](../delivery/certification_readiness_audit.md). The audit is read-only and does not constitute business approval or native certification.



This policy and its supporting register are documentation. They do not create Databricks objects, execute SQL, apply system tags, configure permissions, or certify assets. Workspace states are marked as owner-reported unless accompanied by independently reproducible evidence. See [Implementation Status](../delivery/implementation_status.md), [Certification Criteria](certification_criteria.md), [Certification Register](certification_register.md), [Certification Evidence](certification_evidence.md), and [Deprecation Procedure](certification_deprecation.md).
