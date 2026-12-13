# Gaming & Academic Analytics: Workspace Migration Target

## 1. Purpose and scope

This document records the target organization for the existing Gaming & Academic Analytics workload reported in `workspace.learning_analytics`. It complements, but does not silently replace, the core Corporate Learning Lakehouse starter pipeline documented in [Architecture](../architecture.md).

The target is a schema-per-layer organization in one Unity Catalog catalog. Unity Catalog uses the three-level namespace `catalog.schema.object`; schemas are siblings, not nested folders.

This is an approved design target, not evidence that the Databricks migration has completed. Record actual execution evidence in [Implementation Status](../delivery/implementation_status.md) and reconcile assets in the [Asset Inventory](asset_inventory.md).

## 2. Current inventory reported from the workspace

The current schema `workspace.learning_analytics` was reported to contain 24 objects across multiple responsibilities:

| Responsibility | Reported objects |
|---|---|
| Bronze | `bronze_gaming_academic_performance` |
| Silver | `silver_gaming_academic_clean` |
| Gold marts | `gold_grades_by_genre`, `gold_sleep_performance`, `gold_behavior_segments`, `gold_performance_levels` |
| Dashboard / consumption | 6 `dashboard_*` objects |
| SQL queries | 2 `sql_*` objects |
| SQL views | 5 `vw_*` views |
| Semantic layer | `gaming_academic_metric_view` |
| Quality / observability | `quality_gaming_academic_checks`, `pipeline_observability_metrics`, `pipeline_observability_summary` |

This inventory is user/Genie-reported and must be revalidated against the live workspace before migration or deletion. See the [Asset Inventory](asset_inventory.md).

## 3. Target Unity Catalog organization

Target catalog: `workspace`.

| Target schema | Responsibility | Object types |
|---|---|---|
| `workspace.learning_bronze` | Source-aligned ingestion and raw history | Bronze tables |
| `workspace.learning_silver` | Standardization, cleaning and integration | Silver tables |
| `workspace.learning_gold` | Curated business entities and analytical marts | Gold tables |
| `workspace.learning_serving` | Consumption and semantic interface | SQL views and Metric Views, where supported |
| `workspace.learning_ops` | Data quality, pipeline monitoring and operational evidence | Quality and observability tables/views |

The schema communicates technical responsibility, so layer prefixes should be removed from object names where the rename is safe and unambiguous. For example, `silver_gaming_academic_clean` becomes `gaming_academic_clean` inside `learning_silver`; `gold_grades_by_genre` becomes `grades_by_genre` inside `learning_gold`.

Do not use nested schema notation such as `workspace.learning.silver`. It is not a valid Unity Catalog namespace.

### Environment boundary

The name `workspace` alone does not prove that the catalog is a production boundary. Do not call an asset production or apply production-only governance merely because it resides in `workspace.learning_gold`.

If development and production share this catalog, establish an explicit environment boundary before production publication. Prefer environment-specific catalogs (for example, `learning_dev` and `learning_prd`) when isolation, access or lifecycle requirements justify them. Otherwise document and enforce an equivalent controlled promotion process.

## 4. Domain and Subdomain assignment policy

Domains and Subdomains are business-discovery taxonomy, not Medallion layers and not a folder hierarchy.

For this project, apply the official Domain/Subdomain association only to approved business assets published in the **production Gold boundary**. A table in a development Gold schema is not automatically eligible.

| Asset / object | Domain/Subdomain association |
|---|---|
| Bronze tables | No, not by default |
| Silver tables | No, not by default |
| Gold development tables | No official production association |
| Gold production tables | Yes, after business-purpose and ownership validation |
| Serving views / Metric Views | Associate only when they expose approved production Gold business assets and have a clear business owner |
| Dashboards | Associate when they are governed business products whose authoritative data sources are approved Gold production assets |
| Genie Agents | Associate when their governed instructions and attached data assets are based on approved Gold production assets |
| Quality and observability assets | Keep in operational governance; do not classify as business consumption assets by default |

A dashboard or Genie Agent does not become a Gold asset because it consumes Gold. Its association is a discovery relationship to the relevant business Domain/Subdomain, justified by its governed production data sources.

For Gaming & Academic Analytics, choose the Domain/Subdomain according to the real business purpose and data meaning. Do not reuse Corporate Learning subdomains such as Data Literacy or AI Enablement unless the asset actually represents those capabilities.

## 5. Migration sequence and safety controls

1. Export or record the complete inventory, object types, owners, grants, dependencies and current definitions.
2. Confirm the target catalog and environment boundary.
3. Create the five target schemas.
4. Move/rename managed tables only after checking supported operation semantics, dependencies, grants, history, ownership and downstream consumers. Do not assume every rename preserves every integration or permission.
5. Recreate SQL views and Metric Views with fully qualified references to the new schemas; validate definitions and grants.
6. Update dashboard datasets and SQL references; test each dashboard.
7. Update the eight project notebooks and validate them end to end.
8. Reattach the new production data assets to the Gaming Academic Genie Agent and run its evaluation questions.
9. Validate row counts, schemas, quality checks, lineage, permissions and downstream results.
10. Retain the old objects until the new path is verified and consumers have migrated. Delete old objects only after explicit approval and a documented rollback window.

A table rename/move must not be described as preserving all history, metadata, grants or dependencies without verification in the target workspace. Use the live operation result and post-migration checks as evidence.

## 6. Genie Agent issue: unresolved legacy resource references

The user reported a warning from the Gaming Academic Performance Assistant stating that these identifiers do not exist:

- `workspace.learning_analytics.dashboard_performance_distribution`
- `workspace.learning_analytics.dashboard_sleep_grade_analysis`
- `workspace.learning_analytics.dashboard_study_gaming_matrix`
- `workspace.learning_analytics.dashboard_gaming_profile_distribution`
- `workspace.learning_analytics.dashboard_executive_summary`

This establishes that the configured references are unresolved at those exact identifiers. It does not establish whether similarly named assets exist elsewhere or whether the names refer to dashboards rather than Unity Catalog tables/views.

Required remediation:
1. Inspect the Genie Agent's configured Sources.
2. Search Unity Catalog for each exact name and record the object type and fully qualified identifier.
3. Search Databricks workspace dashboard resources separately.
4. Map a legacy reference only to a verified, queryable table, view or Metric View when the Genie Agent needs it as a data source.
5. Keep dashboards as separate consumption assets and validate their underlying datasets.
6. Do not mechanically replace `learning_analytics` with `learning_serving`.
7. Remove or replace stale references only after reviewing the proposed mapping and dependencies.
8. Re-run the evaluation set and record generated SQL, results and visualization checks.

The five reported names and their verification state are tracked in [Asset Inventory](asset_inventory.md). Current replacement locations are **not yet verified**.

### Temporal analysis constraint

The agent was also reported to fail on a request to compare results across months in the current year. Before configuring a monthly comparison, inspect the source schema and data coverage for a meaningful observation date or timestamp. If the dataset is cross-sectional and lacks a valid time dimension, the request is unsupported. Do not fabricate dates or present category comparisons as monthly trends.

Use [Genie Evaluation Set](../consumption/genie_evaluation.md) to record the temporal support check and alternative valid questions.

## 7. Git versioning boundary

The repository is the versioned source of truth for committed code and documentation. Workspace-only notebooks are not automatically versioned here.

The initial documentation update records the target architecture and governance rules. The eight Gaming & Academic notebooks should be added under `notebooks/gaming-academic/` only after they are exported/reviewed and their Git ownership is agreed. Avoid maintaining two divergent editable copies.

Version the Metric View definition, SQL queries and dashboard definition where export is supported and the artifact is reviewed. Do not commit data extracts until source license, redistribution rights, privacy and data provenance are confirmed. A Bronze table export is not automatically equivalent to the original source file.

## 8. Completion evidence

Mark the migration complete only after recording:
- Actual catalog and schema names.
- Before/after object inventory.
- Table and view validation results.
- Metric View validation.
- Dashboard and Genie consumer validation.
- Permissions and lineage checks.
- Workspace run links or equivalent evidence.
- Approval and date for any retired objects.
- Git commit references for exported and reviewed source artifacts.

Until then, this document describes the target state and known issues, not a completed migration.
