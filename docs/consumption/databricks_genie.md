# Databricks Genie Agents

## Purpose and scope

This document defines the curation, governance and validation approach for natural-language analytics in the Corporate Learning Lakehouse repository. Databricks documentation now uses **Genie Agent**; older workspace and project references may still say **Genie Space**.

This page covers two distinct subject areas:

1. **Corporate Learning Analytics**: the repository starter model under `dev_learning`.
2. **Gaming & Academic Analytics**: a separate workspace workload with a reported Genie Agent named `Gaming Academic Performance Assistant`.

Do not combine their datasets, metrics, schemas or implementation status.

## How a Genie Agent is governed

A Genie Agent should be treated as a governed analytical interface, not as a substitute for data modeling or semantic governance.

Its trusted context consists of:
- Explicitly attached Unity Catalog tables, views and Metric Views.
- Accurate table and column descriptions.
- Verified join relationships and metric definitions.
- Focused example SQL queries with expected behavior.
- Concise instructions for business terminology, filters and analytical limitations.
- A repeatable evaluation set with reviewed SQL and results.
- Appropriate Unity Catalog and SQL warehouse permissions.

Only attached data sources are available to the agent. A name mentioned in an instruction does not make an object queryable. Databricks documents support for Unity Catalog tables, views and Metric Views as Genie Agent sources, and requires a Pro or serverless SQL warehouse with the appropriate permissions. See [Create and manage a Genie Agent](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/set-up).

Prefer well-documented, focused sources over attaching many overlapping objects. Define reusable business measures through Metric Views or SQL expressions, and use verified example SQL for recurring questions. Keep free-text instructions concise and non-conflicting. See [Curate an effective Genie Agent](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/best-practices) and [Tune Genie Agent quality](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/tune-quality).

## Corporate Learning Analytics

### Intended subject area

**Corporate Learning Analytics**

Potential assets, once created and validated in the workspace:
- `dev_learning.gold.mv_course_performance`
- `dev_learning.gold.mv_learning_engagement`
- `dev_learning.gold.dim_course`
- `dev_learning.gold.dim_learner`
- `dev_learning.gold.fact_enrollment`

Prefer Metric Views for governed KPIs. Do not configure a live Genie Agent against these proposed assets until the pipeline and Metric Views have been deployed and validated.

### Example business questions

- Which learning tracks had the most enrollments in the selected period?
- What is the weighted completion rate by department?
- Which courses have high enrollment but low completion?
- How does the feedback-weighted average rating vary by course level?
- Which departments have the highest share of active learners in a selected month?

### Guardrails

- Define active learner and completion rate explicitly.
- Require a valid date dimension and period context for trend questions.
- Do not sum distinct active learner counts across non-additive groups.
- Avoid unsupported conclusions about skill gains or productivity.
- Do not expose personal comments or learner-level data unless authorized.
- Validate generated SQL and results before treating answers as trusted.

## Gaming & Academic Analytics

### Reported agent

- Name: `Gaming Academic Performance Assistant`
- Reported warehouse: `Serverless Starter Warehouse`
- Reported catalog / legacy schema context: `workspace.learning_analytics`
- Current status: the user reports that the Genie Agent was created. A configuration warning indicates five unresolved resource references at the legacy schema path. The current source list and any corrected mappings still require live verification.

### Stale resource warning

The following references were reported as missing:

- `workspace.learning_analytics.dashboard_performance_distribution`
- `workspace.learning_analytics.dashboard_sleep_grade_analysis`
- `workspace.learning_analytics.dashboard_study_gaming_matrix`
- `workspace.learning_analytics.dashboard_gaming_profile_distribution`
- `workspace.learning_analytics.dashboard_executive_summary`

This warning confirms only that those identifiers are unresolved at that location. It does not prove that equivalent resources exist elsewhere. Resolve each name by searching the live workspace and Unity Catalog, confirming its resource type and exact location.

**Do not mechanically change the schema name to `learning_serving`.** Databricks dashboards are workspace consumption assets; they are not automatically tables or views that can be attached as Genie data sources. The Genie Agent should attach only verified, queryable Unity Catalog tables, views or Metric Views. Keep dashboard resources in the dashboard inventory and validate their underlying datasets separately.

### Troubleshooting sequence

1. Inspect the agent's configured Sources and remove or replace only references confirmed to be stale.
2. Search Unity Catalog for each exact object name and record the actual object type and fully qualified name.
3. Search workspace dashboard resources separately; do not confuse dashboard IDs or workspace paths with three-level Unity Catalog identifiers.
4. Verify that the replacement source is queryable, has the expected grain and contains the columns required by the questions.
5. Check the selected SQL warehouse, the configuring user's `CAN USE` permission and data permissions for consumers.
6. Inspect the generated SQL and query history for a failed question to distinguish context-generation problems from SQL execution, permissions or visualization failures.
7. Add focused SQL examples and concise instructions only after the source model is stable.
8. Run the Gaming & Academic evaluation set and record SQL, result, visualization and reviewer.
9. Keep the old resources until replacements and downstream consumers have been validated; do not delete or recreate assets as a shortcut.

See [Troubleshoot Genie Agents](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/troubleshooting).

### Temporal analysis guardrail

A request such as “compare with other months in this year” is valid only when the attached data contains a trustworthy date or timestamp representing the observation period, with sufficient records across the requested months.

Gaming hours, grades, sleep profiles and study behavior can be compared across categories when those dimensions exist. They cannot be presented as monthly trends merely because a user asks for months. Do not fabricate dates, infer event chronology from row order or label a static cross-sectional dataset as a time series.

If a valid date dimension is absent, offer a supported cross-sectional comparison such as:
- average academic performance by gaming profile;
- average grades by study and gaming profile;
- student distribution by sleep profile;
- gaming hours by academic performance level.

### Suggested curation structure

| Configuration area | Required content |
|---|---|
| About | Scope, population represented, available measures and limitations |
| Sources | Only verified queryable Unity Catalog assets |
| Instructions | Definitions, grain, date behavior, ambiguity handling and unsupported inferences |
| Examples | Validated SQL for common analytical questions |
| Warehouse | Supported Pro or serverless SQL warehouse with correct permissions |
| Evaluation | Representative prompts, expected SQL logic, expected results and pass/fail evidence |

## Evaluation and release gate

Use [Genie Evaluation Set](genie_evaluation.md) for the Corporate Learning starter and Gaming & Academic checks. Do not mark an agent as trusted or production-ready until:
- Its sources have been verified and documented.
- Metric definitions and joins are validated.
- Critical questions return correct SQL and expected results.
- Permissions and privacy tests pass.
- Visualizations represent the returned data accurately.
- A named owner approves the subject area and evaluation cadence.

## Repository status

The repository contains the Corporate Learning evaluation baseline and Gaming & Academic migration documentation. The reported Gaming & Academic Genie Agent and its stale-reference warning are workspace-reported facts, not a successful technical validation. Update [Implementation Status](../delivery/implementation_status.md) only when live evidence is available.
