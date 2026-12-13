# Corporate Learning Lakehouse

A portfolio project for designing a corporate learning analytics platform using Lakehouse architecture, Azure Databricks, PySpark, SQL and Unity Catalog governance.

The project connects **Corporate Learning, Data Literacy and AI Enablement** to a governed analytical foundation. Its current source data represents Learning Operations through synthetic learners, courses, enrollments, learning events and feedback.

> **Implementation status (2026-12-13):** the project owner reports the Corporate Learning pipeline and eight Gold tables published, two Metric Views created and tested, and the Corporate Learning Analytics Genie Agent configured. The pipeline quality run passed 17/17 checks, and the Genie evaluation suite passed 11/11 cases (GL-001–GL-010 plus AMB-005). AMB-001–AMB-004 still require manual validation. These are owner-reported workspace results, not an independent live query by this GitHub integration. See [Implementation Status](docs/delivery/implementation_status.md) and [Genie Evaluation](docs/consumption/genie_evaluation.md).

## Business questions

- Who is participating in learning initiatives?
- Which courses and learning tracks attract engagement?
- What proportion of enrollments reach completion?
- Where do learners pause or abandon a learning journey?
- How do participation and completion vary by department and persona?
- What additional evidence is needed to evaluate competency development and AI adoption?

Course completion is not treated as proof of competency or business impact.

## Current synthetic sources

| Dataset | Grain | Purpose |
|---|---|---|
| users.csv | One row per learner | Department, persona and country |
| courses.csv | One row per course | Track, level, duration and language |
| enrollments.csv | One row per enrollment | Status and enrollment dates |
| learning_events.csv | One row per learning event | Event type, timestamp and duration |
| feedback.csv | One row per feedback submission | Rating and learner comment |

The sample is small and supports prototyping, not statistical inference or production decisions.

## Target architecture

The project separates two complementary models:

1. **Unity Catalog technical namespace:** metastore, catalog, schema and securable objects.
2. **Unity Catalog Semantics and Genie Ontology:** Domains/Subdomains, Pages, table Wikis, custom tags, Metric Views and native certification/deprecation signals provide modeled business context; Genie Ontology combines governed context with learned context from existing assets and usage.

The initial target pattern is one environment-specific catalog such as `dev_learning`, with `bronze`, `silver` and `gold` schemas. Business discovery taxonomy is Corporate Learning > Learning Operations, Data Literacy and AI Enablement. The current CSVs belong to Learning Operations; the other subdomains require additional sources.

See [Architecture](docs/architecture.md), the [Documentation Index](docs/README.md), the [Unity Catalog Setup Runbook](docs/governance/unity_catalog_setup_runbook.md), the [Genie Ontology Operating Model](docs/governance/genie_ontology_operating_model.md) and the [Data Asset Certification Policy](docs/governance/data_asset_certification.md).

## Implemented starter artifacts

| Layer | Artifact | Responsibility |
|---|---|---|
| Bootstrap | `sql/00_environment_setup.sql` | Catalog, schemas and landing volume |
| Bronze | `notebooks/01_bronze_ingestion.py` | Full-refresh CSV ingestion with metadata |
| Silver | `notebooks/02_silver_standardization.py` | Standardized, typed Delta entities |
| Quality | `notebooks/03_quality_checks.py` | Blocking checks and persisted quality results |
| Gold | `notebooks/04_gold_models.py` | Dimensions, facts and analytical marts |
| Consumption | `sql/10_gold_consumption_views.sql` | Ordinary SQL consumption views |
| Semantics | `sql/20_metric_views.sql` | Unity Catalog Metric Views |
| Governance | `sql/30_classification_tags.sql` | Read-only tag inventory and production-only classification template |
| Validation | `sql/40_metric_view_validation.sql` | Metric View regression queries and expected sample totals |
| Semantic documentation | `docs/governance/pages/` and `docs/governance/table_wikis/` | Draft content for Unity Catalog Pages and table Wikis |
| Genie evaluation | `docs/consumption/genie_evaluation.md` | Evaluation protocol, expected baselines, executed GL results and pending manual ambiguity tests |
| Genie Code | `docs/consumption/genie_code_and_agents.md` | Safe development workflow, prompts and execution evidence standards |
| Automation | `databricks.yml` | Databricks Asset Bundle job |
| Tests | `tests/` | Source contracts, Gold notebook safety and governance guardrails |
| CI | `.github/workflows/quality-checks.yml` | Automated tests on push and pull request |

The Bronze starter is full refresh only. Incremental ingestion, CDC, schema evolution, quarantine and production observability are future hardening tasks.

## Run local source tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the source contract tests and compiles the notebook Python files. The latest verified run passed, including sample metric baseline regression checks and notebook syntax compilation: [workflow run #64](https://github.com/vkschmitz/corporate-learning-lakehouse/actions/runs/49124023189).

## Deploy to Azure Databricks

1. Review and execute `sql/00_environment_setup.sql` with an authorized principal.
2. Upload the five CSVs from `data/raw/` to `/Volumes/dev_learning/bronze/landing/raw/`.
3. Authenticate the Databricks CLI to the target workspace.
4. From the repository root, validate and deploy the bundle:

```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run learning_lakehouse_pipeline -t dev
```

5. Inspect `dev_learning.gold.data_quality_results` and validate Gold outputs.
6. Run the SQL consumption and Metric View scripts after the pipeline succeeds and workspace feature requirements are confirmed.
7. Do not apply business Domain/Subdomain tags to Bronze, Silver or DEV Gold. After an approved PRD boundary and named business approvals exist, follow the [Unity Catalog Setup Runbook](docs/governance/unity_catalog_setup_runbook.md). The current `sql/30_classification_tags.sql` is read-only.

Deployment requires a configured Azure Databricks workspace and appropriate permissions. No credentials or tokens belong in this repository.

## Repository structure

```text
corporate-learning-lakehouse/
├── .github/workflows/       # CI checks
├── assets/                  # Diagrams and implementation evidence
├── data/raw/                # Synthetic source CSVs
├── data/process/            # Reserved intermediate outputs
├── data/curated/            # Reserved curated extracts
├── databricks/resources/    # Asset Bundle job definitions
├── docs/                    # Business, engineering, governance and consumption docs
├── notebooks/               # PySpark pipeline notebooks
├── sql/                     # Bootstrap, consumption and Metric View SQL
└── tests/                   # Local source contract tests
```

## Roadmap

- [x] Commit starter Bronze/Silver/Quality/Gold code.
- [x] Commit local source contract tests and CI workflow.
- [x] Commit Databricks Asset Bundle job definition.
- [x] Document certification policy and Unity Catalog Semantics setup.
- [x] Pass source contracts, metric baseline regression tests and notebook syntax compilation in GitHub Actions ([run #64](https://github.com/vkschmitz/corporate-learning-lakehouse/actions/runs/49124023189)).
- [ ] Validate and deploy the Databricks Asset Bundle.
- [x] Execute Corporate Learning pipeline and pass 17/17 quality checks (workspace-reported run `c13555b6`).
- [x] Publish and validate eight Corporate Learning Gold tables (owner-reported).
- [x] Create and test two Corporate Learning Metric Views (owner-reported).
- [x] Configure Corporate Learning Analytics Genie Agent and pass 11/11 benchmark cases (owner-reported; see evaluation run IDs).
- [ ] Manually validate Genie ambiguity cases AMB-001–AMB-004 and retain transcripts.
- [ ] Configure Domains, Subdomains, Pages, Wikis and classification tags.
- [ ] Validate Genie Ontology availability and curate modeled business context.
- [ ] Apply native certification status only to approved assets.
- [ ] Add production-grade incremental ingestion, quarantine, monitoring and infrastructure automation.

## Author

VK Schmitz

Focus: Data Governance, Data Literacy, AI Enablement, corporate learning and data platforms.

## AI Governance Blueprint

A companion governance project is included in [ai-governance-blueprint/](ai-governance-blueprint/). It contains an AI governance framework, lifecycle controls, risk assessment, RACI, Azure and Databricks reference architecture, monitoring and incident guidance, and reusable inventory and system-card templates. It is a reference blueprint, not an approved corporate policy or a deployed control environment.

## Gaming & Academic workspace architecture

The Gaming & Academic Analytics workload has a separate documented migration target using sibling Unity Catalog schemas: `learning_bronze`, `learning_silver`, `learning_gold`, `learning_serving` and `learning_ops`. This target does not replace the core starter pipeline's `dev_learning` catalog model.

The production business taxonomy rule is explicit: associate Domains/Subdomains with approved business assets in the production Gold boundary. Serving views, dashboards and Genie Spaces may be associated when they are governed consumption assets based on those approved Gold production assets. Bronze, Silver, development Gold and operational assets are not assigned the production Domain/Subdomain association by default.

Read the [Gaming & Academic Workspace Migration](docs/architecture/gaming_academic_workspace_migration.md) for the reported post-migration inventory, schema responsibilities, validation status and safety controls. The current implementation status distinguishes workspace-reported facts from independently reproducible evidence.
