# Databricks Asset Inventory and Reconciliation

## Purpose

This inventory is the reconciliation register for assets across the Corporate Learning Lakehouse repository, Azure Databricks Workspace and Unity Catalog. It is a controlled template until each row is populated from a live workspace export or verified query.

Do not interpret a proposed name, target schema or reported resource as proof that the object exists.

## Asset status vocabulary

| Status | Meaning |
|---|---|
| Reported | Mentioned by a user or workspace assistant; not independently verified |
| Found | Located in the live workspace or Unity Catalog with its exact identifier and type |
| Versioned | Definition or source artifact is committed to GitHub |
| Validated | Executed successfully and checked against an expected result |
| Published | Approved for its intended consumer audience |
| Deprecated | Replacement and retirement have been approved and documented |
| Blocked | Cannot proceed because of missing permission, dependency or evidence |

## Inventory fields

For every asset, record:

- Project / subject area.
- Exact fully qualified identifier or workspace path.
- Asset type (table, view, Metric View, notebook, dashboard, Genie Agent, SQL query, job, volume, Page, tag or other).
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

## Known project boundaries

### Corporate Learning Lakehouse

The repository starter uses catalog `dev_learning` with sibling schemas `bronze`, `silver` and `gold`. Its source files and code are committed, but the implementation status document must be consulted for workspace execution evidence.

### Gaming & Academic Analytics

The reported migration target uses sibling schemas under catalog `workspace`:

- `learning_bronze`
- `learning_silver`
- `learning_gold`
- `learning_serving`
- `learning_ops`

This is a target architecture, not proof that all schemas or objects have been migrated. The environment represented by catalog `workspace` remains unconfirmed until verified.

## Reported Gaming & Academic inventory

The following inventory was reported during project work and must be revalidated in the live workspace. It is not a verified current-state catalog.

| Reported asset group | Reported examples | Verification |
|---|---|---|
| Bronze | `bronze_gaming_academic_performance` | Pending live inventory |
| Silver | `silver_gaming_academic_clean` | Pending live inventory |
| Gold | `gold_grades_by_genre`, `gold_sleep_performance`, `gold_behavior_segments`, `gold_performance_levels` | Pending live inventory |
| SQL views | Five `vw_*` views | Exact names and definitions pending |
| SQL queries | Two `sql_*` resources | Exact names and paths pending |
| Metric View | `gaming_academic_metric_view` | Location and definition pending |
| Quality / observability | `quality_gaming_academic_checks`, `pipeline_observability_metrics`, `pipeline_observability_summary` | Pending live inventory |
| Notebooks | Eight notebooks in `Learning/gaming-academic/01–08` | Workspace paths and exports pending |
| Dashboards | Dashboard assets reported in the workspace | Exact names, types and exports pending |
| Genie Agent | Gaming Academic Performance Assistant | Agent exists by user report; resource validation pending |

## Known stale Genie references

A Genie configuration warning reported that these five names do not exist at the specified legacy location:

- `workspace.learning_analytics.dashboard_performance_distribution`
- `workspace.learning_analytics.dashboard_sleep_grade_analysis`
- `workspace.learning_analytics.dashboard_study_gaming_matrix`
- `workspace.learning_analytics.dashboard_gaming_profile_distribution`
- `workspace.learning_analytics.dashboard_executive_summary`

The warning establishes that the references are unresolved at those identifiers. It does not establish whether equivalent dashboards, tables or views exist elsewhere. Search by exact name and distinguish Unity Catalog objects from Databricks dashboard resources before proposing replacements.

Do not mechanically replace `learning_analytics` with `learning_serving`. A dashboard is a workspace consumption asset, not automatically a Unity Catalog table or view.

## Reconciliation workflow

1. Export or query the live Workspace and Unity Catalog inventories.
2. Resolve exact object types and fully qualified locations.
3. Record environment, owner, grants, lineage and dependencies.
4. Compare live assets with repository paths and definitions.
5. Identify missing, stale, duplicated and workspace-only assets.
6. Agree the canonical source location for each code artifact.
7. Export and review notebooks, SQL, Metric View definitions and dashboard definitions where supported.
8. Validate assets in the target workspace.
9. Update this register and `docs/delivery/implementation_status.md`.
10. Retire old objects only after downstream validation, approval and a rollback window.

## Domain / Subdomain policy

For Gaming & Academic, official business Domain/Subdomain association is reserved for approved business assets in a verified production Gold boundary. Serving views, dashboards and Genie Agents may be associated when they are governed consumption assets based on those approved production Gold assets. Bronze, Silver, development Gold and operational assets are not automatically associated.

A dashboard or Genie Agent is not a Gold table. Its association expresses business context and discovery, not physical layer membership.

## Evidence standard

A row may move to **Found** only with a live identifier and object type. It may move to **Versioned** only after the source artifact is committed. It may move to **Validated** only with execution evidence and expected-result checks. Preserve links to workspace runs, query history, screenshots or exported metadata where available.
