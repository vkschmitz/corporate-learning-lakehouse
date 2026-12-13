# Data Asset Deprecation Procedure

## Purpose

Define a controlled process for marking an asset as deprecated and protecting downstream consumers from silent breakage.

The native Databricks `system.certification_status=deprecated` signal is a lifecycle warning. It does not delete the asset, revoke access, stop jobs, or migrate consumers.

## Entry conditions

Start deprecation only when there is a documented reason, such as:
- A supported replacement is available.
- The asset is no longer maintained or its purpose has ended.
- Its definition is materially incorrect and cannot be remediated.
- A security, privacy, legal or operational decision requires withdrawal from new use.

Do not deprecate an asset solely because it has low usage without checking business dependencies and retention obligations.

## Required procedure

1. **Open a change record.** Identify the asset by fully qualified name and object identifier.
2. **Record the reason.** Describe the issue, risk, effective date and proposed timeline.
3. **Identify the replacement.** Record the replacement asset and migration guidance, or explicitly state that none exists.
4. **Assess dependencies.** Review lineage and consumers, including Pages, Wikis, Metric Views, dashboards, Genie Agents, SQL queries, notebooks, jobs, applications and APIs.
5. **Obtain approvals.** The Business Owner approves the business lifecycle decision; the Data Steward coordinates metadata and communication; technical and platform owners assess dependencies and permissions.
6. **Communicate.** Notify affected consumers and publish migration instructions and dates.
7. **Update documentation.** Update the register, related Pages, Wikis, metric definitions and repository references.
8. **Verify native support.** Confirm that the exact object type supports the native deprecated signal and that the applying principal has the required privileges.
9. **Apply only after approval.** An authorized operator applies the native status in the target workspace.
10. **Read back and monitor.** Verify the status, monitor remaining usage and resolve migration issues.
11. **Retain or remove separately.** Handle deletion, retention and access changes through their own approved procedures.

## Minimum change record

| Field | Required value |
|---|---|
| Asset name and immutable identifier | |
| Object type and environment | |
| Deprecation reason | |
| Business Owner approval | |
| Data Steward review | |
| Technical impact assessment | |
| Known downstream consumers | |
| Replacement and migration guidance | |
| Consumer notification date | |
| Effective date | |
| Native status support and permission check | |
| Applying principal and timestamp | |
| Read-back evidence | |
| Retention / deletion decision | |

## Guardrails

- Never delete an asset as part of the deprecation tag operation.
- Never assume deprecation revokes access.
- Never apply the native status from an automated bulk action without per-asset review and approval.
- Do not deprecate upstream assets until downstream dependencies and replacement readiness are understood.
- Keep the native status separate from internal workflow states.
