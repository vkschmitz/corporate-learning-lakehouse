# Gaming & Academic Analytics: Workspace Migration Target

## 1. Purpose and scope

This document records the target organization for the existing Gaming & Academic Analytics workload currently found in `workspace.learning_analytics`. It complements, but does not silently replace, the core Corporate Learning Lakehouse starter pipeline documented in [Architecture](../architecture.md).

The target is a schema-per-layer organization in one Unity Catalog catalog. Unity Catalog uses the three-level namespace `catalog.schema.object`; schemas are siblings, not nested folders.

This is an approved design target, not evidence that the Databricks migration has completed. Record actual execution evidence in [Implementation Status](../delivery/implementation_status.md).

## 2. Current inventory reported from the workspace

The current schema `workspace.learning_analytics` contains 24 objects across multiple responsibilities:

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

This inventory is user/Genie-reported and should be revalidated against the live workspace before migration or deletion.

## 3. Target Unity Catalog organization

Target catalog: `workspace`.

| Target schema | Responsibility | Object types |
|---|---|---|
| `workspace.learning_bronze` | Source-aligned ingestion and raw history | Bronze tables |
| `workspace.learning_silver` | Standardization, cleaning and integration | Silver tables |
| `workspace.learning_gold` | Curated business entities and analytical marts | Gold tables |
| `workspace.learning_serving` | Consumption and semantic interface | SQL views and Metric Views, where supported |
| `workspace.learning_ops` | Data quality, pipeline monitoring and operational evidence | Quality and observability tables/views |

The schema communicates the technical responsibility, so layer prefixes should be removed from object names where the rename is safe and unambiguous. For example, `silver_gaming_academic_clean` becomes `gaming_academic_clean` inside `learning_silver`; `gold_grades_by_genre` becomes `grades_by_genre` inside `learning_gold`.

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
| Genie Spaces | Associate when their governed instructions and attached data assets are based on approved Gold production assets |
| Quality and observability assets | Keep in operational governance; do not classify as business consumption assets by default |

A dashboard or Genie Space does not become a Gold asset because it consumes Gold. Its association is a discovery relationship to the relevant business Domain/Subdomain, justified by its governed production data sources.

For Gaming & Academic Analytics, choose the Domain/Subdomain according to the real business purpose and data meaning. Do not reuse Corporate Learning subdomains such as Data Literacy or AI Enablement unless the asset actually represents those capabilities.

## 5. Migration sequence and safety controls

1. Export or record the complete inventory, object types, owners, grants, dependencies and current definitions.
2. Confirm the target catalog and environment boundary.
3. Create the five target schemas.
4. Move/rename managed tables only after checking supported operation semantics, dependencies, grants, history, ownership and downstream consumers. Do not assume every rename preserves every integration or permission.
5. Recreate SQL views and Metric Views with fully qualified references to the new schemas; validate definitions and grants.
6. Update dashboard datasets and SQL references; test each dashboard.
7. Update the eight project notebooks and validate them end to end.
8. Reattach the new production data assets to the Gaming Academic Genie Space and run its evaluation questions.
9. Validate row counts, schemas, quality checks, lineage, permissions and downstream results.
10. Retain the old objects until the new path is verified and consumers have migrated. Delete old objects only after explicit approval and a documented rollback window.

A table rename/move must not be described as preserving all history, metadata, grants or dependencies without verification in the target workspace. Use the live operation result and post-migration checks as evidence.

## 6. Git versioning boundary

The repository is the versioned source of truth for committed code and documentation. Workspace-only notebooks are not automatically versioned here.

The initial documentation update records the target architecture and governance rules. The eight Gaming & Academic notebooks should be added under `notebooks/gaming-academic/` only after they are exported/reviewed and their Git ownership is agreed. Avoid maintaining two divergent editable copies.

## 7. Completion evidence

Mark the migration complete only after recording:
- Actual catalog and schema names.
- Before/after object inventory.
- Table and view validation results.
- Metric View validation.
- Dashboard and Genie consumer validation.
- Permissions and lineage checks.
- Workspace run links or equivalent evidence.
- Approval and date for any retired objects.

Until then, this document describes the target state, not a completed migration.
