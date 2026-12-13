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

Databricks documents certification/deprecation support for governed data and selected workspace asset types. Support may vary by object type and workspace version. Before applying a tag, verify the current support matrix and permissions for the exact object type in the target Azure Databricks workspace. Do not assume that every object discoverable in the UI supports the same certification operation.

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

## 5. Corporate Learning candidate scope

The 2026-12-13 owner-supplied inventory reports 9 tables and 2 Metric Views in `dev_learning.gold`. The following names are candidates based on project documentation and must be reconciled against live workspace metadata before a decision:

| Candidate | Initial priority | Additional review before certification |
|---|---|---|
| `dim_course` | High | Stable course key, attributes, lifecycle and owner |
| `fact_enrollment` | High | One row per enrollment, status mapping, dates and completion definition |
| `mart_course_performance` | High | Grain, metric definitions, filters and aggregation behavior |
| `mart_learning_engagement` | High | Qualifying events, time windows, grain and duration caveats |
| `mv_course_performance` | High | Governed measures, dimensions, aggregation semantics and query validation |
| `mv_learning_engagement` | High | Governed measures, dimensions, aggregation semantics and query validation |
| `dim_learner` | Conditional | Data minimization, privacy classification, restricted identifiers and purpose |
| `fact_learning_event` | Conditional | Event taxonomy, unique key, duplicates and duration validation |
| `fact_feedback` | Conditional | Rating scale, duplicates, response bias and restricted free-text access |
| `mart_course_feedback` | Conditional | Confirm live existence, grain, aggregation and sensitive content handling |
| `data_quality_results` | Operational | Confirm live existence, rule definitions, run traceability and operational purpose |

The table above is a candidate register, not proof that every named object exists or is eligible. The live workspace inventory is authoritative. Resolve any discrepancy before changing the register or applying a native status.

Do not certify Bronze raw landing tables by default. Silver assets may be certified only when they have a clear reusable consumer contract and meet the same evidence criteria. Gold is a sensible starting point, not an automatic certification tier. Metric Views require semantic validation in addition to their underlying data checks.

## 6. Native tag application boundary

Applying a native certification or deprecation status is a governed change. It requires:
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

## 9. Implementation boundary

This policy and its supporting register are documentation. They do not create Databricks objects, execute SQL, apply system tags, configure permissions, or certify assets. Workspace states are marked as owner-reported unless accompanied by independently reproducible evidence. See [Implementation Status](../delivery/implementation_status.md), [Certification Criteria](certification_criteria.md), [Certification Register](certification_register.md), [Certification Evidence](certification_evidence.md), and [Deprecation Procedure](certification_deprecation.md).
