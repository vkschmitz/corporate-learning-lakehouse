# Data Asset Certification Criteria

## Purpose

Use this checklist to decide whether an individual Corporate Learning asset is ready for formal approval and, subsequently, the native Databricks `system.certification_status=certified` signal.

A candidate must pass every applicable mandatory criterion. A Gold-layer location, a successful pipeline run, a published Page, or a creator account is not sufficient on its own.

## Gate checklist

| Gate | Validation question | Evidence to retain | Required approver |
|---|---|---|---|
| Business ownership | Is a named Business Owner formally accountable? | Name/role and recorded approval | Business Owner |
| Stewardship | Is a named Data Steward assigned? | Name/role and review record | Governance lead |
| Purpose | Are intended use, audience, exclusions and limitations explicit? | Approved description | Business Owner |
| Definition | Are grain, keys, dimensions, measures and business rules defined? | Wiki/Page and data contract | Business Owner + Technical Owner |
| Technical quality | Do schema, type, uniqueness, nullability and relationship checks pass? | Test results tied to asset | Technical Owner |
| Data quality | Are critical rules, thresholds, exceptions and remediation documented? | Quality run and rule mapping | Data Steward |
| Lineage | Can sources and transformations be traced? | Lineage output or reviewed pipeline documentation | Technical Owner |
| Freshness | Is expected refresh frequency defined and monitored? | SLA/SLO and operational evidence | Technical Owner |
| Security/privacy | Is classification appropriate and access least-privilege? | Classification and access review | Security/Platform Owner |
| Consumer readiness | Is documentation complete and is the asset connected to the right Page? | Wiki, Page and consumer references | Data Steward |
| Change lifecycle | Is versioning, support, change review and replacement strategy defined? | Repository/change-management record | Technical Owner |
| Formal approval | Have the required roles explicitly approved certification? | Dated approval record | Business Owner + Data Steward |

## Asset-specific checks

### Tables and views
- Confirm exact catalog, schema, object name and object type.
- Document row grain, keys, column definitions, null handling and joins.
- Validate source-to-target lineage and transformation logic.
- Confirm critical quality checks map to this object.

### Metric Views
- Validate every measure, dimension, aggregation and filter.
- Check additive and non-additive behavior at different grains.
- Compare representative Metric View queries with independently validated results.
- Document intended use and known limitations.

### Learner and feedback assets
- Apply data minimization and purpose limitation.
- Review direct identifiers, comments/free text and sensitive attributes.
- Confirm masking, filtering and grants where applicable.
- Do not certify while privacy purpose or access treatment remains unresolved.

### Operational quality assets
- Define the meaning of each check result, run identifier, timestamp and status.
- Confirm retention, observability purpose and operational ownership.
- Do not present operational monitoring tables as business-certified datasets unless they have a distinct approved consumer contract.

## Decision outcomes

- **Draft:** evidence collection has not started or the asset is incomplete.
- **In Validation:** evidence is being collected or reviewed.
- **Blocked:** one or more mandatory controls fail or are missing.
- **Approved for Certification:** all gates pass and approvals are recorded.
- **Certified:** native status was applied and independently read back.
- **Not applicable:** the asset type or use case is outside this certification policy; document the reason.

These are internal register states except for the native status explicitly identified as Certified. Do not write internal states into the managed system tag.

## Final verification

After an authorized operator applies certification:
1. Read the asset metadata back from the workspace.
2. Confirm the native status is exactly `certified`.
3. Record timestamp, principal, object identifier, approval reference and evidence links.
4. Confirm the asset appears in the expected certified discovery filter.
5. Reconcile the GitHub register with the workspace result.

A failed read-back means the asset is not recorded as certified.
