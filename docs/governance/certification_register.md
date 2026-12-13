# Corporate Learning Certification Register

## Purpose and evidence provenance

This register records the asset-level certification workflow. It is not a live connection to Databricks and does not grant certification approval.

**Baseline:** owner-supplied Genie Code read-only audit dated 2026-12-13, run `c13555b6`, reports 11 objects in `dev_learning.gold`: 9 MANAGED tables and 2 METRIC_VIEW objects. All 11 are reported associated with `corporate_learning/learning_operations`. The audit reports no native certification tags and no eligible assets.

The audit's technical owner field resolves to an individual workspace account. This is not a formal Business Owner or Data Steward assignment. Both roles remain Pending for every asset.

## Audited inventory

| Asset | Fully qualified name | Live type | Internal state | Native status | Business Owner | Data Steward | Certification eligibility / blockers |
|---|---|---|---|---|---|---|---|
| Learner dimension | `dev_learning.gold.dim_learner` | MANAGED | In Validation | Not applied | Pending | Pending | Conditional. Personal-data classification, purpose/minimization, masking for `name`, access review and formal approvals required. |
| Course dimension | `dev_learning.gold.dim_course` | MANAGED | In Validation | Not applied | Pending | Pending | High priority. Comment, declared key/constraints, freshness/monitoring and approved definitions required. |
| Enrollment fact | `dev_learning.gold.fact_enrollment` | MANAGED | In Validation | Not applied | Pending | Pending | High priority. Grain/key constraints, comment, freshness, continuous monitoring and approved completion rules required. |
| Learning event fact | `dev_learning.gold.fact_learning_event` | MANAGED | In Validation | Not applied | Pending | Pending | Event taxonomy and qualifying-event definition require business decision; constraints, comment and monitoring also pending. |
| Feedback fact | `dev_learning.gold.fact_feedback` | MANAGED | In Validation | Not applied | Pending | Pending | Response-bias caveat, consumption restrictions, privacy review, constraints, comment and monitoring required. |
| Course feedback mart | `dev_learning.gold.mart_course_feedback` | MANAGED | In Validation | Not applied | Pending | Pending | Approve grain and aggregation definitions; document privacy/consumer restrictions; add constraints/comment and monitoring. |
| Course performance mart | `dev_learning.gold.mart_course_performance` | MANAGED | In Validation | Not applied | Pending | Pending | High priority. Approve measures and aggregation definitions; add constraints/comment and monitoring. |
| Learning engagement mart | `dev_learning.gold.mart_learning_engagement` | MANAGED | In Validation | Not applied | Pending | Pending | High priority. Approve Active Learner/engagement definitions; add constraints/comment and monitoring. |
| Data quality results | `dev_learning.gold.data_quality_results` | MANAGED | In Validation | Not applied | Pending | Pending | Operational support asset. Retain in inventory, not a consumer-facing certification candidate under current policy. |
| Course performance Metric View | `dev_learning.gold.mv_course_performance` | METRIC_VIEW | In Validation | Not applied | Pending | Pending | Assess after source tables; validate semantic definitions, aggregation and GL-010 non-additivity behavior. |
| Learning engagement Metric View | `dev_learning.gold.mv_learning_engagement` | METRIC_VIEW | In Validation | Not applied | Pending | Pending | Assess after source tables; validate semantic definitions, aggregation and GL-010 non-additivity behavior. |

## Audit-wide findings

| Control | Audit result | Interpretation |
|---|---|---|
| Object inventory | 11/11 objects confirmed | 9 MANAGED tables + 2 METRIC_VIEW objects |
| Domain/Subdomain association | 11/11 reported associated | `corporate_learning/learning_operations` |
| Pages | All 11 assets reported related to Overview and conceptual matrix | Eight Pages exist; do not interpret as 11 Pages |
| Table Wiki | Drafts reported for 9 tables | Eight table drafts plus `data_quality_results`; Metric Views do not support Wiki in the reported workflow |
| Data quality | 17/17 PASS | Single manual run only; not continuous monitoring |
| Lineage | Notebooks 01→04 reported | Silver upstream lineage |
| Freshness / DQM | `HEALTH_STATUS_UNMONITORED` | No freshness monitoring evidenced |
| Constraints | 0 declared catalog constraints | Keys/grain inspected from columns, not declared as constraints |
| Classification | No `data_sensitivity` tag | Classification not applied |
| Privacy | `dim_learner` exposes `name`; masking not documented | Privacy remediation required |
| Owners / Stewards | No formal assignments | Technical creator/owner is not an accountable business role |
| Change management | Not evidenced | Process and ownership required |
| Native certification | 0 `system.certification_status` tags in Gold | None certified or deprecated |
| Grants / permissions | Not fully auditable in this run | `information_schema.grants` unavailable; do not infer grants are absent |

## Eligibility decision

**Eligible for certification now: none.**

The 17/17 passing checks and technical existence are not equivalent to business approval. No asset may move to Approved for Certification until a named Business Owner and Data Steward have reviewed the asset-specific evidence and explicitly approved it. No native tag may be applied before that approval and confirmation of supported object type and permissions.

## Remediation priority

1. Assign formal Business Owners and Data Stewards for all assets in scope.
2. Prioritize `dim_course`, `fact_enrollment` and `mart_learning_engagement`.
3. Approve business definitions, including Active Learner and Completion.
4. Define freshness SLOs and configure scheduled pipeline execution plus Data Quality Monitoring.
5. Apply data classification and privacy controls, prioritizing `dim_learner` and its `name` field.
6. Declare keys/constraints and complete object comments.
7. Validate remaining facts and marts, then validate Metric Views after their source tables, including GL-010 non-additivity.
8. Re-run the read-only readiness audit and collect per-asset approvals.
9. Only then request native certification tag application by an authorized principal.

## Change log

| Date | Change | Evidence |
|---|---|---|
| 2026-12-13 | Initial register reconciled to the supplied read-only audit; all 11 assets set to In Validation | Genie Code audit run `c13555b6` |

## Update rules

- Keep one row per actual workspace object and refresh this register after any rename, replacement or deletion.
- Preserve audit provenance and date; distinguish owner-supplied workspace evidence from independently reproduced evidence.
- Never infer Business Owner or Data Steward from the technical owner/creator account.
- Keep internal workflow state separate from native Databricks status.
- `data_quality_results` remains operational, not a certification candidate under the current policy.
- Mark Approved for Certification only after explicit Business Owner and Data Steward approvals.
- Mark Certified only after an authorized operator applies the native tag and reads it back successfully.
