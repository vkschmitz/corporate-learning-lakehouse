# Corporate Learning Certification Register

## Purpose and interpretation

This is the initial governance register for certification candidates. It is not a live Databricks inventory and does not grant certification approval.

**Baseline supplied on 2026-12-13:** workspace audit reported 9 tables and 2 Metric Views in `dev_learning.gold`, 11/11 assets associated with Corporate Learning / Learning Operations, and no certified assets. The exact inventory and object names must be reconciled with live metadata before any status change.

Internal states are workflow states, not native Databricks tag values. The initial state is Draft / assessment pending. Native status is recorded separately.

## Initial candidate register

| Asset name | Expected type | Internal state | Native status | Owner | Steward | Notes |
|---|---|---|---|---|---|---|
| `dim_learner` | Table | Draft | Not applied | Pending | Pending | Privacy and purpose review required |
| `dim_course` | Table | Draft | Not applied | Pending | Pending | Course key and lifecycle |
| `fact_enrollment` | Table | Draft | Not applied | Pending | Pending | Enrollment grain and completion rules |
| `fact_learning_event` | Table | Draft | Not applied | Pending | Pending | Event taxonomy and duration validation |
| `fact_feedback` | Table | Draft | Not applied | Pending | Pending | Rating validation and free-text protection |
| `mart_course_performance` | Table or view, verify | Draft | Not applied | Pending | Pending | Verify live object type and metric logic |
| `mart_learning_engagement` | Table or view, verify | Draft | Not applied | Pending | Pending | Verify live object type and engagement definitions |
| `mart_course_feedback` | Table or view, verify | Draft | Not applied | Pending | Pending | Verify live existence, grain and privacy handling |
| `data_quality_results` | Table, verify | Draft | Not applied | Pending | Pending | Operational quality evidence, not automatically business-certified |
| `mv_course_performance` | Metric View | Draft | Not applied | Pending | Pending | Semantic definitions and aggregation validation |
| `mv_learning_engagement` | Metric View | Draft | Not applied | Pending | Pending | Semantic definitions and aggregation validation |

**Important reconciliation note:** this initial list combines names reported across project documentation and the supplied workspace summary. It must not be interpreted as independent confirmation that every row is currently present. The live inventory may identify different names, types or counts. Correct this register after read-only workspace reconciliation.

## Status definitions

| Internal state | Meaning |
|---|---|
| Draft | Candidate identified; evidence not yet complete |
| In Validation | Evidence collection and review underway |
| Blocked | Mandatory evidence or control is missing or failing |
| Approved for Certification | Business Owner and Data Steward approvals recorded |
| Certified | Native Databricks tag applied and read back successfully |
| Deprecated | Approved lifecycle decision; native deprecated status applied where supported |

## Change log

| Date | Change | Evidence |
|---|---|---|
| 2026-12-13 | Initial register created from owner-supplied workspace summary | Report stated 9 tables, 2 Metric Views, 11 associated assets and zero certified assets |

## Update rules

- Update one row per actual workspace object using its fully qualified name and immutable identifier where available.
- Never infer Owner or Steward from the creator ID.
- Keep native status separate from internal workflow state.
- Add evidence references and approval dates before changing an asset to Approved for Certification.
- Mark Certified only after the native tag is applied by an authorized operator and read back successfully.
