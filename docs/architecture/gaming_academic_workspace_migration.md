# Gaming & Academic Analytics: Workspace Migration Target and Audit

## 1. Purpose and scope

This document records the schema-per-layer organization and the reported post-migration state of the Gaming & Academic Analytics workload. It complements, but does not silently replace, the Corporate Learning starter pipeline documented in [Architecture](../architecture.md).

Unity Catalog uses the three-level namespace `catalog.schema.object`. Schemas are siblings, not nested folders.

The target design was documented before migration. The read-only compliance audit dated 2026-12-13 reports that the migration has since been performed in the workspace. This repository records that state as **workspace-reported**, not independently verified through a live Databricks connection.

## 2. Reported post-migration inventory

Catalog: `workspace`.

| Schema | Reported objects | Responsibility |
|---|---:|---|
| `learning_bronze` | 1 | Source-aligned ingestion |
| `learning_silver` | 1 | Standardized and cleaned data |
| `learning_gold` | 4 | Curated analytical marts |
| `learning_serving` | 15 | 8 tables, 6 SQL views and 1 Metric View |
| `learning_ops` | 3 | Quality and observability |
| **Total** | **24** | |

Reported core objects:
- Bronze: `bronze_gaming_academic_performance`.
- Silver: `silver_gaming_academic_clean`.
- Gold: `gold_grades_by_genre`, `gold_sleep_performance`, `gold_behavior_segments`, `gold_performance_levels`.
- Serving Metric View: `learning_serving.gaming_academic_metric_view`.
- Operational assets: quality and pipeline observability objects.

The audit reports that serving views depend on serving tables and the Metric View depends on `learning_silver.gaming_academic_clean`. A validation query reportedly returned 8,000 rows. Exact object definitions and dependencies should be exported and committed to make the state reproducible.

## 3. Schema organization

| Schema | Responsibility | Expected content |
|---|---|---|
| `workspace.learning_bronze` | Raw ingestion | Source-aligned Bronze tables |
| `workspace.learning_silver` | Standardization | Cleaned and integrated Silver tables |
| `workspace.learning_gold` | Business analytics | Curated dimensions and analytical marts |
| `workspace.learning_serving` | Consumption and semantics | Serving tables, SQL views and Metric Views |
| `workspace.learning_ops` | Operations | Quality checks and observability |

The schema communicates technical responsibility. Object names should not redundantly repeat the layer where renaming is safe and unambiguous. Unity Catalog does not support nested schema notation such as `workspace.learning.silver`.

## 4. Environment boundary

The name `workspace` does not establish that the catalog is production. The audit reports that no separate production catalog exists and no DEV/PRD boundary has been implemented.

Do not describe `workspace.learning_gold` as production Gold, assign production certification or apply production-only Domain/Subdomain associations until an explicit environment boundary and promotion model are approved.

Separate catalogs such as `learning_dev` and `learning_prd` may be appropriate when isolation, access or lifecycle requirements justify them. Otherwise document and enforce an equivalent controlled promotion process.

## 5. Domain and Subdomain assignment policy

Domains and Subdomains are business-discovery taxonomy, not Medallion layers and not a folder hierarchy.

Apply official business Domain/Subdomain association only to approved business assets published in the production Gold boundary.

| Asset | Official production Domain/Subdomain |
|---|---|
| Bronze tables | No, not by default |
| Silver tables | No, not by default |
| Gold development tables | No |
| Gold production tables | Yes, after business-purpose and ownership validation |
| Serving views / Metric Views | Only when they expose approved production Gold data and have a clear business owner |
| Dashboards | When they are governed business products based on approved production Gold sources |
| Genie Agents | When their governed instructions and attached data assets are based on approved production Gold sources |
| Quality and observability assets | Operational governance, not business consumption taxonomy by default |

A dashboard or Genie Agent does not become a Gold asset because it consumes Gold. Its association is a discovery relationship to the relevant business Domain/Subdomain.

For Gaming & Academic Analytics, choose the taxonomy based on actual business purpose and data meaning. Do not reuse Corporate Learning subdomains such as Data Literacy or AI Enablement unless the asset represents those capabilities.

## 6. Post-migration validation status

The 2026-12-13 audit reports:

| Validation | Reported result | Remaining work |
|---|---|---|
| Legacy schema references | 0 references in repository, 8 Gaming notebooks and dashboard | Preserve automated grep/search evidence |
| Dashboard dataset | Points to `learning_serving.gaming_academic_metric_view` | Open dashboard and verify widget rendering |
| Serving view dependencies | Views point to serving tables | Re-run dependency and query checks |
| Metric View dependency | Uses `learning_silver.gaming_academic_clean` | Revalidate definition and measures |
| Metric View query | 8,000 rows returned by validation query | Preserve exact SQL and output |
| Notebooks 01–08 | 88 references reportedly updated; sample code checked | Execute notebooks 01–08 end to end |
| Genie Agent | Gaming Academic Performance Assistant deleted at user's request | No active agent to evaluate; recreate only with new approval |
| `learning_analytics` schema | Empty, 0 objects | Retain pending explicit approval to drop |
| Fleet and Bakehouse Genie assets | In Trash | Permanent deletion not confirmed |

These are audit-reported results. Do not upgrade them to independently validated status without run URLs, query outputs, exported definitions or other reproducible evidence.

## 7. Genie and dashboard behavior

The Gaming Academic Performance Assistant was deleted at the user's request. The audit reports zero active Genie Spaces. Fleet and Bakehouse are in Trash, but permanent deletion is not confirmed.

The dashboard is a separate workspace consumption asset. It is not automatically a Unity Catalog table or view and should not be attached to a Genie Agent as if it were a queryable table. Validate its underlying dataset and widget rendering separately.

A monthly comparison requires a trustworthy observation date or timestamp with meaningful business semantics and coverage across multiple months. If the data is cross-sectional, monthly trend questions are unsupported. Do not fabricate dates or infer chronology from row order.

## 8. Git versioning and reproducibility

The audit reports that the eight Gaming notebooks, dashboard definition and Metric View YAML are workspace-only and not committed to this repository. The original source file `data/raw/Gaming_Academic_Performance.csv` is also absent.

Before committing:
1. Export the notebooks, dashboard definition, Metric View YAML and relevant SQL.
2. Review for credentials, personal data, workspace-specific IDs and environment-specific paths.
3. Confirm data provenance, synthetic-data status and redistribution rights before committing any CSV extract.
4. Prefer a documented synthetic generator or approved sample when reproducibility can be achieved without exporting workspace data.
5. Commit reviewed artifacts under stable paths and add a reproducible setup sequence.

A workspace table export is not automatically equivalent to the original source file.

## 9. Deferred and approval-gated actions

The following actions must remain pending until their own checks and approvals are complete:
- Drop the empty `workspace.learning_analytics` schema only after dependency checks and explicit approval.
- Permanently delete Genie assets in Trash only after retention and recovery requirements are confirmed.
- Create a production catalog or declare production status only after architecture approval.
- Apply production Domains/Subdomains, tags, grants and certification only after ownership, environment and asset approval.
- Create a new Gaming Genie Agent only after source and evaluation readiness and explicit approval.

## 10. Completion evidence

The migration may be considered operationally validated only after recording:
- Actual catalog and schema names.
- Before/after object inventory and exact object types.
- Table/view/Metric View definitions and validation results.
- Notebook execution results for 01–08.
- Dashboard render and dataset validation.
- Permissions and lineage checks.
- Genie configuration and evaluation, if an agent is recreated.
- Approval and date for any retired objects.
- Git commit references for exported and reviewed source artifacts.

Until that evidence is committed, this document distinguishes the reported migration state from a reproducible, independently verified delivery.
