# Databricks Genie Agents

## Purpose and scope

This document defines the curation, governance and validation approach for natural-language analytics in the Corporate Learning Lakehouse repository. Databricks documentation uses **Genie Agent**; older workspace and project references may say **Genie Space**.

Keep the following subject areas separate:
1. Corporate Learning Analytics under `dev_learning`.
2. Gaming & Academic Analytics under the `workspace.learning_*` schemas.

Do not combine their datasets, metrics, schemas or implementation status.

## Genie Agent as a governed analytical interface

A Genie Agent is a curated natural-language interface over explicitly attached data assets. It is not a substitute for data modeling, semantic governance, access controls or evaluation.

Its trusted context should include:
- Explicitly attached Unity Catalog tables, views and Metric Views.
- Accurate table and column descriptions.
- Verified join relationships, grain and metric definitions.
- Focused example SQL queries with expected behavior.
- Concise instructions for business terminology, filters and analytical limitations.
- A repeatable evaluation set with reviewed SQL and results.
- Appropriate Unity Catalog and SQL warehouse permissions.

Only attached supported data sources are available to the agent. Mentioning an object in an instruction does not make it queryable. See [Create and manage a Genie Agent](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/set-up), [best practices](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/best-practices) and [quality tuning](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/tune-quality).

## Corporate Learning Analytics

### Intended subject area

**Corporate Learning Analytics Assistant**

Intended audience: learning leaders, HR, Corporate Education and authorized data analysts.

Expected questions:
- Which learning tracks had the most enrollments?
- What is the weighted completion rate by department?
- Which courses have high enrollment but low completion?
- How does feedback-weighted average rating vary by course level?
- Which departments have the highest share of active learners in a supported period?

### Source readiness

The read-only workspace audit dated 2026-12-13 reports Bronze and Silver tables and a successful quality run, but only `data_quality_results` in Gold. The eight Gold business models have not been completed because notebook 04 is blocked by Auto Mode. Corporate Metric Views have not been created.

**Status: not created.** Do not configure a live agent until the Gold models and Metric Views exist and pass validation.

Potential source names in prior design documents are proposals, not current objects. Resolve exact fully qualified names from the live workspace before attaching sources.

### Semantic and privacy guardrails

- Define active learner and completion rate explicitly.
- Require a valid date dimension and period context for trend questions.
- Do not sum distinct active-learner counts across non-additive groups.
- Avoid unsupported conclusions about skill gains or productivity.
- Do not expose learner-level identifiers or free-text feedback unless authorized.
- Validate generated SQL and results before treating answers as trusted.

## Gaming & Academic Analytics

### Current status from the 2026-12-13 audit

The `Gaming Academic Performance Assistant` was deleted at the user's request. The audit reports no active Genie Spaces in the workspace. Do not describe the Gaming agent as active or recreate it without a new explicit decision.

The workspace audit reports:
- 24 objects across `learning_bronze`, `learning_silver`, `learning_gold`, `learning_serving` and `learning_ops`.
- `learning_serving.gaming_academic_metric_view` as the dashboard's reported dataset reference.
- No active Genie Spaces.
- Fleet and Bakehouse Genie assets in Trash; permanent deletion not confirmed.

These are workspace-reported facts, not independently queried by this repository connection.

### Temporal analysis guardrail

A request to compare months is valid only when an attached source has a trustworthy observation date or timestamp, documented business meaning and sufficient records across the requested months. Do not fabricate dates, infer chronology from row order or present a cross-sectional dataset as a time series.

## Proposed agent portfolio

Create agents by governed business subject area, not by technology stack. This is a proposal, not a record of deployed agents.

| Proposed agent | Audience | Readiness / dependency |
|---|---|---|
| Corporate Learning Analytics Assistant | Learning leaders, HR, Corporate Education, analysts | First priority; blocked on Gold and Metric Views |
| Data Governance Assistant | Data Owners, Data Stewards, data platform teams | Requires reliable metadata, approved policies, ownership and access evidence |
| Data Literacy & Enablement Assistant | Employees and learning-program participants | Requires curated learning content, curriculum and approved learning data |

Do not create all three at once. Start with Corporate Learning after the semantic data layer is validated. Data Literacy and AI Enablement remain distinct business capabilities and should not be inferred from generic course data.

## Suggested curation structure

| Configuration area | Required content |
|---|---|
| About | Scope, population represented, available measures and limitations |
| Sources | Only verified, queryable Unity Catalog assets |
| Instructions | Definitions, grain, date behavior, ambiguity handling and unsupported inferences |
| Examples | Validated SQL for common analytical questions |
| Warehouse | Supported Pro or serverless SQL warehouse with correct permissions |
| Evaluation | Representative prompts, expected SQL logic, expected results and pass/fail evidence |

## Evaluation and release gate

Use [Genie Evaluation Sets](genie_evaluation.md). Do not mark an agent as trusted or production-ready until:
- Its sources have been verified and documented.
- Metric definitions and joins are validated.
- Critical evaluation questions return correct SQL and expected results.
- Permissions and privacy tests pass.
- Visualizations represent returned data accurately.
- A named business owner approves the subject area and evaluation cadence.

## Repository status

This document records the intended design and workspace-reported state as of 2026-12-13. It does not prove a live Genie Agent configuration. Update [Implementation Status](../delivery/implementation_status.md) only when live evidence is available.
