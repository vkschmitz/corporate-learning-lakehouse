# Certification Evidence Record

## Purpose

Use this template to capture the evidence for one asset. Create one completed record per asset being assessed. Store links to approved test runs, query results, metadata, documentation and approval records; do not paste sensitive row-level data or secrets into GitHub.

## Asset identification

| Field | Value |
|---|---|
| Asset name (fully qualified) | Pending |
| Catalog / schema | Pending |
| Object type | Pending |
| Workspace / environment | Pending |
| Immutable object identifier (if available) | Pending |
| Related Domain / Subdomain | Corporate Learning / Learning Operations (verify) |
| Related Page | Pending |
| Repository commit / version | Pending |
| Assessment date | Pending |
| Internal readiness state | Draft |

## Evidence checklist

| Control | Result (Pass / Fail / N/A / Pending) | Evidence reference | Reviewer | Notes / remediation |
|---|---|---|---|---|
| Business purpose and scope | Pending | | | |
| Business Owner identified and approval recorded | Pending | | | |
| Data Steward identified and review recorded | Pending | | | |
| Technical owner identified | Pending | | | |
| Grain, keys and business definitions | Pending | | | |
| Schema and technical validation | Pending | | | |
| Data quality checks mapped to this asset | Pending | | | |
| Latest relevant quality run and result | Pending | | | |
| Lineage and source traceability | Pending | | | |
| Freshness expectation and monitoring | Pending | | | |
| Classification and privacy review | Pending | | | |
| Effective access / least privilege review | Pending | | | |
| Wiki and related Page completeness | Pending | | | |
| Downstream consumers and dependencies | Pending | | | |
| Change and deprecation plan | Pending | | | |
| Formal certification approval | Pending | | | |

## Metric View supplement

Complete when the asset is a Metric View:

- Measures and definitions:
- Dimensions:
- Aggregation semantics:
- Filters and default behavior:
- Additive/non-additive measure checks:
- Comparison queries and expected results:
- Known limitations:

## Approval record

| Role | Name | Decision | Date | Approval reference |
|---|---|---|---|---|
| Business Owner | Pending | Pending | Pending | |
| Data Steward | Pending | Pending | Pending | |
| Technical Owner | Pending | Reviewed / Pending | Pending | |
| Platform/Security Owner | Pending | Reviewed / Pending | Pending | |

## Native status application record

Do not complete this section until approval has been granted and an authorized operator has applied the status.

| Field | Value |
|---|---|
| Native status requested | Not applied |
| Supported object type verified | Pending |
| Required privileges verified | Pending |
| Applying principal | Pending |
| Application timestamp | Pending |
| Read-back evidence | Pending |
| Change / approval reference | Pending |

## Decision

- Decision: Pending
- Rationale:
- Outstanding conditions:
- Next review date:


## Owner-supplied workspace audit snapshot (2026-12-13)

This snapshot is a shared baseline for planning only. It does not replace the asset-specific evidence checklist above and must not be interpreted as certification approval for any asset.

| Field | Value |
|---|---|
| Source | Genie Code audit supplied by project owner |
| Assessment mode | Read-only; no workspace changes |
| Run ID | `c13555b6` |
| Catalog / schema | `dev_learning.gold` |
| Inventory | 11 objects: 9 MANAGED tables + 2 METRIC_VIEW objects |
| Domain / Subdomain | `corporate_learning/learning_operations`, reported 11/11 associated |
| Native certification | 0 `system.certification_status` tags in Gold |
| Internal status | All 11 assets In Validation |
| Eligibility | No asset eligible for certification at audit time |

### Audit-wide evidence and limitations

| Control | Result | Evidence interpretation |
|---|---|---|
| Data quality | 17/17 PASS, severity ERROR | One manual execution; not continuous monitoring |
| DQM health | `HEALTH_STATUS_UNMONITORED` | Monitoring/freshness not configured or not evidenced |
| Lineage | Notebooks 01→04 reported, Silver upstream | Preserve notebook/run references per asset when completing records |
| Grain and keys | Key columns inspected | 0 declared catalog constraints |
| Domain association | 11/11 reported | `corporate_learning/learning_operations` |
| Pages | Eight Pages; all 11 assets reported related to Overview and conceptual matrix | Do not confuse asset links with Page count |
| Table Wiki | Nine table drafts reported | Eight table drafts plus `data_quality_results`; Metric Views have no Wiki in the reported workflow |
| Classification | `data_sensitivity` not applied | Security classification remains open |
| Privacy | `dim_learner` exposes `name`; masking not documented | Privacy review and field treatment required |
| Ownership | Formal Business Owner and Data Steward absent | Individual technical owner does not satisfy governance accountability |
| Permissions | Programmatic grants review incomplete | `information_schema.grants` unavailable; do not conclude grants are absent |
| Change management | Not evidenced | Define change/review process |

The reported quality-check coverage by source was: users (1), courses (2), enrollments (6), learning_events (4), feedback (4). The single passing run is useful technical evidence but cannot establish sustained quality, freshness or business fitness.

### Asset-specific blockers from the audit

| Asset | Internal state | Key open evidence |
|---|---|---|
| `dim_learner` | In Validation | Owner/steward; privacy classification; minimization and purpose; masking for `name`; access review |
| `dim_course` | In Validation | Owner/steward; comment; freshness; declared constraints |
| `fact_enrollment` | In Validation | Owner/steward; comment; freshness; constraints; continuous monitoring; approved completion rules |
| `fact_learning_event` | In Validation | Owner/steward; event taxonomy decision; comment; freshness; constraints; monitoring |
| `fact_feedback` | In Validation | Owner/steward; response-bias caveat; consumption restrictions; privacy; comment; freshness; constraints |
| `mart_course_feedback` | In Validation | Owner/steward; approved aggregation and grain; privacy/consumer restrictions; monitoring |
| `mart_course_performance` | In Validation | Owner/steward; approved measures/aggregation; comment; freshness; constraints; monitoring |
| `mart_learning_engagement` | In Validation | Owner/steward; approved Active Learner definition; comment; freshness; constraints; monitoring |
| `data_quality_results` | In Validation | Operational asset; retain in inventory, not a consumer-facing certification candidate |
| `mv_course_performance` | In Validation | Owner/steward; semantic validation; GL-010 non-additivity behavior |
| `mv_learning_engagement` | In Validation | Owner/steward; semantic validation; GL-010 non-additivity behavior |

### Decision

No asset was eligible for certification at the time of this audit. No native tag was applied. The audit did not complete a programmatic grants review and did not demonstrate continuous monitoring. Each asset still requires its own completed evidence record, designated Business Owner and Data Steward, and explicit approval before the internal state can become Approved for Certification.
