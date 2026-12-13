# Corporate Learning Certification Readiness Audit

**Assessment date:** 2026-12-13  
**Source:** owner-supplied Genie Code audit  
**Run ID:** `c13555b6`  
**Mode:** read-only  
**Workspace scope:** `dev_learning.gold`

## 1. Executive decision

**No asset is eligible for native certification at this time.** The audit reports 11 existing objects, 9 managed tables and 2 Metric Views. All 11 remain in the internal state **In Validation**. No native `system.certification_status` tag was found in Gold, and no tag was applied during the audit.

Technical existence, Domain association and 17/17 passing quality checks do not constitute business approval. Formal Business Owners and Data Stewards are not assigned. Freshness/monitoring, classification, privacy, declared constraints and approved business definitions remain incomplete.

## 2. Inventory

The audit reports the following live inventory in `dev_learning.gold`:

| Object | Type | Rows reported | Internal state | Native status |
|---|---|---:|---|---|
| `dim_learner` | MANAGED | 10 | In Validation | Not applied |
| `dim_course` | MANAGED | 8 | In Validation | Not applied |
| `fact_enrollment` | MANAGED | 10 | In Validation | Not applied |
| `fact_learning_event` | MANAGED | 10 | In Validation | Not applied |
| `fact_feedback` | MANAGED | 5 | In Validation | Not applied |
| `mart_course_feedback` | MANAGED | 4 | In Validation | Not applied |
| `mart_course_performance` | MANAGED | 8 | In Validation | Not applied |
| `mart_learning_engagement` | MANAGED | 5 | In Validation | Not applied |
| `data_quality_results` | MANAGED | 17 | In Validation | Not applied |
| `mv_course_performance` | METRIC_VIEW | Not reported | In Validation | Not applied |
| `mv_learning_engagement` | METRIC_VIEW | Not reported | In Validation | Not applied |

The audit reports the technical owner as an individual workspace account. The account is not a formal Business Owner or Data Steward assignment.

## 3. Evidence reviewed

| Area | Audit result | Qualification |
|---|---|---|
| Existence and type | 11/11 confirmed | 9 MANAGED tables and 2 METRIC_VIEW objects |
| Domain/Subdomain | 11/11 tagged/associated | `corporate_learning/learning_operations` |
| Pages | 11/11 assets related to Overview and conceptual matrix | Eight Pages, not eleven Pages |
| Wiki | Nine table drafts reported | Eight table drafts plus a new `data_quality_results` draft; Metric Views do not have Wiki in the reported workflow |
| Grain and keys | Key columns inspected | 0 declared catalog constraints |
| Data quality | 17/17 PASS, severity ERROR | Single manual run only |
| Quality-check coverage | users (1), courses (2), enrollments (6), learning_events (4), feedback (4) | Does not demonstrate continuous quality |
| Lineage | Notebooks 01→04 reported | Silver upstream |
| Freshness and monitoring | `HEALTH_STATUS_UNMONITORED` | No monitoring evidence |
| Classification | No `data_sensitivity` tag | Classification not applied |
| Privacy | `dim_learner` exposes `name`; masking not documented | Privacy control gap |
| Ownership | No formal Business Owner/Data Steward | Technical owner is not equivalent |
| Grants | Programmatic review incomplete | `information_schema.grants` unavailable; absence of grants was not established |
| Change management | Not evidenced | Process remains to be defined |
| Native certification | 0 `system.certification_status` tags in Gold | No certified or deprecated asset reported |

## 4. Asset-level disposition

| Asset | Disposition | Required remediation |
|---|---|---|
| `dim_learner` | Conditional; not eligible now | Assign owner/steward; classify personal data; approve purpose and minimization; document masking for `name`; review access |
| `dim_course` | High priority; not eligible now | Assign owner/steward; add comment; declare key/constraints; define freshness and monitoring; approve definitions |
| `fact_enrollment` | High priority; not eligible now | Assign owner/steward; add comment; declare grain/key constraints; define freshness and continuous monitoring; approve completion rules |
| `fact_learning_event` | Not eligible now | Assign owner/steward; approve qualifying-event taxonomy; add comment/constraints; define freshness and monitoring |
| `fact_feedback` | Conditional; not eligible now | Assign owner/steward; document response bias and consumption restrictions; review privacy; add comment/constraints and monitoring |
| `mart_course_feedback` | Not eligible now | Assign owner/steward; approve grain and aggregation; document privacy/consumer restrictions; add constraints/comment and monitoring |
| `mart_course_performance` | High priority; not eligible now | Assign owner/steward; approve measures and aggregation; add constraints/comment; define freshness and monitoring |
| `mart_learning_engagement` | High priority; not eligible now | Assign owner/steward; approve Active Learner and engagement definitions; add constraints/comment; define freshness and monitoring |
| `data_quality_results` | Operational asset; not a certification candidate | Retain in inventory for operational traceability; do not position as consumer-facing certified data product under current policy |
| `mv_course_performance` | Assess after source tables | Assign owner/steward; validate semantic definitions, aggregation and GL-010 non-additivity |
| `mv_learning_engagement` | Assess after source tables | Assign owner/steward; validate semantic definitions, aggregation and GL-010 non-additivity |

## 5. Native Databricks certification capability

Microsoft's current public documentation lists catalogs, schemas, tables, views, volumes, functions, registered models, dashboards, Genie Agents, Databricks Apps and notebooks as supported objects. Metric Views and Pages are not explicitly listed. The owner-supplied audit reports Metric Views as supported and a curator-permission path for Pages, but this capability claim is not confirmed by the public support list. Treat both as **unconfirmed in this implementation** until the exact UI/API operation is demonstrated in the target workspace and validated with the platform owner.

For supported Unity Catalog securable objects, Microsoft documents the `ASSIGN` permission on the governed `system.certification_status` tag and object ownership or the combination of `APPLY TAG`, `USE SCHEMA` and `USE CATALOG` for tag assignment. The audit did not apply any tag. Do not attempt native certification on Metric Views or Pages until the capability discrepancy is resolved.

## 6. Remediation sequence

1. Assign a formal Business Owner and Data Steward for each asset in scope.
2. Prioritize `dim_course`, `fact_enrollment` and `mart_learning_engagement`.
3. Approve business definitions, especially Active Learner, Completion and qualifying learning events.
4. Define freshness expectations and implement scheduled pipeline execution plus Data Quality Monitoring.
5. Apply data classification and privacy controls, starting with `dim_learner` and its `name` field.
6. Declare key constraints and complete object comments.
7. Validate facts and marts, then validate Metric Views after source tables, including GL-010 non-additivity.
8. Complete effective-access review. The current audit could not establish grants through `information_schema.grants`.
9. Rerun the read-only readiness assessment and complete a separate evidence record for each asset.
10. Obtain explicit Business Owner and Data Steward approval before any native tag operation.

## 7. Audit limitations

- This report transcribes the owner-supplied Genie Code audit; it is not an independent Databricks query executed by the GitHub integration.
- The assessment was read-only.
- 17/17 passing checks reflect one manual run and do not establish ongoing monitoring.
- No catalog constraints were declared.
- Effective grants were not programmatically audited.
- Business definitions remain provisional where identified.
- No asset was approved or natively certified.

## 8. Related governance artifacts

- [Certification Policy](../governance/data_asset_certification.md)
- [Certification Register](../governance/certification_register.md)
- [Certification Evidence Template](../governance/certification_evidence.md)
- [Implementation Status](implementation_status.md)
