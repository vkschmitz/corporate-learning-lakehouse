# Data Asset Certification and Deprecation Policy

## 1. Purpose and scope

This policy defines when a Corporate Learning Lakehouse asset may be presented as trusted for business use in Azure Databricks. It distinguishes the native Databricks certification signal from the project's internal readiness workflow.

**Current state:** this document defines a target policy. The repository contains synthetic CSVs and documentation only. No asset in this project is currently certified in a live Unity Catalog workspace.

## 2. Native Databricks certification signal

Azure Databricks uses the managed system tag `system.certification_status` with these documented values:

- `certified`: the asset has been reviewed and meets the organization's standards for trusted use.
- `deprecated`: the asset is outdated, replaced, or should no longer be selected for new use.

This is a binary trust/lifecycle signal, not a maturity scale. Do not use the native tag for intermediate states such as draft, in validation or pending approval.

The system tag is distinct from:
- Databricks product or professional certifications.
- Custom business metadata tags.
- The project's internal approval workflow.

The Azure Databricks documentation identifies support for governed data and workspace asset types, including catalogs, schemas, tables, views, volumes, functions, registered models, dashboards, Genie agents, Databricks apps and notebooks. Support can evolve. Confirm the current supported object types in the target Azure workspace before applying the tag to an object type beyond tables and views.

Official documentation:
- [Mark data as certified or deprecated, Azure Databricks](https://learn.microsoft.com/en-us/azure/databricks/data-governance/unity-catalog/)

## 3. Project readiness workflow

Use the following internal workflow before applying a native status:

1. **Draft:** asset is being designed or built.
2. **In validation:** technical and business checks are running.
3. **Approved for certification:** owner and steward have reviewed the evidence.
4. **Certified:** apply the native Databricks system tag `certified`.
5. **Deprecated:** apply the native Databricks system tag `deprecated` when the asset is no longer recommended for new use.

The first three states are internal project workflow states. They are not native values of `system.certification_status`. Track them in delivery records, issues or a governance register, not by inventing values for the system tag.

## 4. Minimum certification criteria

An asset is eligible only when all applicable criteria have evidence:

| Criterion | Required evidence |
|---|---|
| Business accountability | Named business owner and technical steward |
| Purpose and scope | Intended use, consumers, exclusions and limitations documented |
| Business definition | Approved definition, grain, keys and metric logic where applicable |
| Technical validity | Schema, types, primary key and relationship checks |
| Data quality | Automated checks for critical rules, with passing results and remediation path |
| Lineage | Traceable source and transformation path |
| Freshness | Agreed refresh expectation and monitoring or operational evidence |
| Security and privacy | Classification, least-privilege grants and treatment of sensitive fields |
| Consumer readiness | Table description/Wiki, related Page and downstream use documented |
| Change management | Versioning, support contact and deprecation/replacement approach |

Certification is not a substitute for access control, privacy review, data contracts or ongoing monitoring. Reassess certification after material schema, logic, source or purpose changes.

## 5. Candidate assets for this project

The following are proposed names in the target Gold model, not deployed tables. Certification is conditional on implementation and evidence.

| Candidate asset | Recommendation | Conditions before certification |
|---|---|---|
| `gold.dim_course` | High priority | Stable course key, validated attributes, owner and documented course lifecycle |
| `gold.fact_enrollment` | High priority | One row per enrollment, validated status mapping, date rules and completion definition |
| `gold.mart_learning_engagement` | High priority | Agreed qualifying events, grain, time-window logic and clear duration caveats |
| `gold.fact_learning_event` | Later | Unique event key, event taxonomy, duplicate handling and duration validation |
| `gold.fact_feedback` | Conditional | Rating scale validation, duplicate handling, response-bias caveat and restricted free-text access |
| `gold.dim_learner` | Conditional | Data minimization, privacy classification, restricted identifiers and approved consumer purpose |

Do not certify Bronze raw landing tables by default. Bronze assets should prioritize source fidelity, traceability and controlled access. Silver assets may be certified only where there is a clear, reusable consumer contract and the same evidence criteria are met. Gold is a sensible starting point, not an automatic certification tier.

## 6. Certification SQL examples

After the target object exists and the approval evidence is complete, an authorized principal can apply the native system tag. Example:

```sql
SET TAG ON TABLE dev_learning.gold.fact_enrollment
  `system.certification_status` = `certified`;

SET TAG ON TABLE dev_learning.gold.old_enrollment_summary
  `system.certification_status` = `deprecated`;
```

These are illustrative commands. The referenced objects must exist, and the executing principal must have the required privileges. Azure Databricks documents the `ASSIGN` privilege on the governed system tag; object ownership or the required `APPLY TAG`, `USE SCHEMA` and `USE CATALOG` privileges may also be required, depending on the operation and workspace configuration. Validate exact permissions in the target workspace.

For discovery, Databricks documents search filtering such as:

```text
type:table certificationStatus:certified
```

Search syntax and supported object types should be verified against the workspace UI/version.

## 7. Deprecation procedure

Before marking an asset deprecated:

1. Identify the reason and approving owner.
2. Identify a replacement asset, if one exists.
3. Notify known downstream consumers and update related Pages, Wikis and Metric Views.
4. Assess dashboards, Genie instructions, jobs and queries that depend on the asset.
5. Apply the native `deprecated` status where supported.
6. Retain or remove the asset according to retention, audit and platform policies. Deprecation alone does not delete data or revoke access.

## 8. Ownership and review

- **Business owner:** approves definition, intended use and business fitness.
- **Data steward:** coordinates metadata, evidence, review and consumer communication.
- **Technical owner:** provides lineage, tests, freshness and operational evidence.
- **Platform/security owner:** validates permissions and supported workspace capabilities.

Review certified assets at a defined cadence and after material changes or recurring quality incidents. The organization should define the review interval and escalation path before production rollout.

## 9. Implementation boundary

This repository documents the proposed policy and candidate assets. It does not create Databricks tables, execute SQL, apply system tags, configure permissions or certify any asset. See [Implementation Status](../delivery/implementation_status.md).
