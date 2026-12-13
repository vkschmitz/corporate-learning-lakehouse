# Databricks Asset Inventory and Reconciliation

## Purpose

This inventory reconciles assets across the Corporate Learning Lakehouse repository, Azure Databricks Workspace and Unity Catalog. The latest workspace inventory was supplied in a read-only compliance audit dated 2026-12-13. Because this repository connection does not query Databricks, workspace details are marked **workspace-reported** and must be supported by exported metadata or reproducible query evidence before being treated as independently verified.

## Asset status vocabulary

| Status | Meaning |
|---|---|
| Reported | Mentioned in the user-supplied audit; not independently queried by this repository connection |
| Found | Located with an exact identifier and type in a live workspace query or export |
| Versioned | Definition or source artifact is committed to GitHub |
| Validated | Executed successfully and checked against an expected result |
| Published | Approved for its intended consumer audience |
| Deprecated | Replacement and retirement have been approved and documented |
| Blocked | Cannot proceed because of missing permission, dependency or evidence |

## Inventory fields

For every asset, record:
- Project / subject area.
- Exact fully qualified identifier or workspace path.
- Asset type.
- Catalog, schema or workspace folder.
- Medallion layer / consumption role.
- Environment boundary (DEV, TEST, PRD or unconfirmed).
- Business purpose and intended consumers.
- Owner and steward.
- Upstream and downstream dependencies.
- Unity Catalog grants / access group.
- Domain and Subdomain, when eligible under the production association policy.
- Repository path and source revision.
- Validation evidence, date and reviewer.
- Status, issue and next action.

## Corporate Learning Lakehouse

Catalog: `dev_learning`. Workspace audit reports:
- 5 managed Bronze tables: `users`, `courses`, `enrollments`, `learning_events`, `feedback`.
- 5 managed Silver tables with the same entity names.
- Gold contains only `data_quality_results`, with 17 checks passing in run `c13555b6`.
- Volume: `dev_learning.bronze.landing`, containing five CSV files.
- Notebooks: 00 project overview and notebooks 01–04.
- Notebook 04 is blocked by Auto Mode; eight expected Gold business objects are not yet validated.
- Corporate Metric Views and Corporate Learning Genie Agent are not created.
- No Jobs, alerts or saved queries were reported.

Reported sample baselines: 10 enrollments, 7 completed, 70.0% completion, 5 feedback submissions, weighted rating 4.6, 10 events, 6 active learners and 1,025 recorded learning minutes. These are synthetic sample expectations, not production KPIs.

## Gaming & Academic Analytics

Catalog: `workspace`. The 2026-12-13 audit reports a schema-per-layer migration and 24 objects:

| Schema | Reported contents | Count |
|---|---|---:|
| `learning_bronze` | Bronze source table | 1 |
| `learning_silver` | Silver cleaned table | 1 |
| `learning_gold` | Gold analytical tables | 4 |
| `learning_serving` | Serving tables, SQL views and one Metric View | 15 |
| `learning_ops` | Quality and observability objects | 3 |
| **Total** | | **24** |

Reported key objects:
- Bronze: `bronze_gaming_academic_performance`.
- Silver: `silver_gaming_academic_clean`.
- Gold: `gold_grades_by_genre`, `gold_sleep_performance`, `gold_behavior_segments`, `gold_performance_levels`.
- Serving Metric View: `learning_serving.gaming_academic_metric_view`.
- Operational objects: `quality_gaming_academic_checks`, `pipeline_observability_metrics`, `pipeline_observability_summary`.

The audit reports that serving views depend on serving tables and the Metric View depends on `learning_silver.gaming_academic_clean`; a validation query returned 8,000 rows. Exact names and definitions for the other serving assets must be exported to complete this inventory.

### Workspace-only artifacts and validation

| Asset | Reported state | Next action |
|---|---|---|
| Notebooks 01–08 | Workspace-only | Export, review and run end to end |
| Dashboard `.lvdash.json` | Workspace-only; dataset points to `learning_serving.gaming_academic_metric_view` | Export, version and verify widget rendering |
| Metric View YAML | Workspace-only | Export and commit reviewed definition |
| Source CSV | `data/raw/Gaming_Academic_Performance.csv` absent from repository | Confirm provenance and redistribution rights before export |
| Gaming Academic Performance Assistant | Deleted at user's request | Do not recreate without new approval |
| Fleet and Bakehouse Genie assets | In Trash | Permanent deletion not confirmed |
| `learning_analytics` schema | Empty, 0 objects | Retain pending dependency check and explicit drop approval |

The audit reports zero remaining legacy `learning_analytics` references in the repository, eight Gaming notebooks and dashboard definition. It also reports 88 reference updates. Re-run automated searches and notebooks to preserve reproducible evidence.

The catalog name `workspace` does not establish a production boundary. No separate production catalog or DEV/PRD boundary was reported.

## Genie and dashboard references

The audit reports no active Genie Spaces. The Gaming Academic Performance Assistant was deleted. Corporate Learning Genie has not been created. The previous five legacy dashboard references were reported unresolved; the current dashboard reportedly points to the serving Metric View. Keep dashboard resources separate from queryable Unity Catalog tables and views.

## Unity Catalog governance state

The audit reports:
- 0 custom tags applied.
- 0 explicit table grants.
- Schema privileges limited to factory defaults.
- Domains and Subdomains not configured.
- 8 Page drafts and 7 Table Wiki drafts, none published.
- No assets certified.
- No DEV/PRD catalog boundary.

Apply official business Domain/Subdomain associations only to approved production Gold business assets. Do not associate Bronze, Silver, development Gold or operational objects by default. Serving assets, dashboards and Genie Agents may be associated only when they are governed consumption assets based on approved production Gold data.

## Reconciliation workflow

1. Export or query live Workspace and Unity Catalog inventories.
2. Resolve exact object types and fully qualified locations.
3. Record environment, owner, grants, lineage and dependencies.
4. Compare live assets with repository paths and definitions.
5. Identify missing, stale, duplicated and workspace-only assets.
6. Agree the canonical source location for each code artifact.
7. Export and review notebooks, SQL, Metric View definitions and dashboard definitions where supported.
8. Validate assets in the target workspace.
9. Update this register and [Implementation Status](../delivery/implementation_status.md).
10. Retire old objects only after downstream validation, approval and a rollback window.

## Evidence standard

A row may move to **Found** only with a live identifier and object type. It may move to **Versioned** only after the source artifact is committed. It may move to **Validated** only with execution evidence and expected-result checks. Preserve links to workspace runs, query history, screenshots or exported metadata where available.

Workspace-reported information must not be described as independently verified. The catalog name, a committed document or generated code is not proof of deployment, production readiness or certification.
