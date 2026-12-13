# Genie Evaluation Sets

This document defines evaluation protocols for two separate subject areas. The test cases are acceptance criteria, not evidence that a Genie Agent passed them.

## Evaluation protocol

For each question, record:
- Prompt asked.
- Agent and conversation reference.
- Generated SQL.
- Source table, view or Metric View used.
- Expected result or semantic behavior.
- Actual result.
- Visualization type and correctness, where applicable.
- Pass/fail and reviewer.
- Defect category (wrong metric, wrong grain, missing filter, join fan-out, unsupported inference, stale source, permission failure, SQL execution failure or misleading visualization).

Run SQL regression queries for Corporate Learning in [sql/40_metric_view_validation.sql](../../sql/40_metric_view_validation.sql). For Gaming & Academic, record the actual verified source objects and create expected results from reviewed SQL before accepting an answer.

## A. Corporate Learning Analytics baseline

| ID | Natural-language question | Expected semantic asset | Acceptance criteria |
|---|---|---|---|
| GL-001 | How many enrollments are in the sample? | mv_course_performance | Returns 10, using Enrollment Count |
| GL-002 | How many enrollments were completed? | mv_course_performance | Returns 7, using Completed Enrollment Count |
| GL-003 | What is the overall completion rate? | mv_course_performance | Returns 70%, calculated from total completed / total enrollments |
| GL-004 | What is the completion rate by learning track? | mv_course_performance | Uses weighted numerator/denominator, not average of course rates |
| GL-005 | What is the average course rating? | mv_course_performance | Returns weighted average 4.6 and reports feedback count 5 |
| GL-006 | How many learning events were recorded? | mv_learning_engagement | Returns 10 distinct event IDs |
| GL-007 | How many active learners had recorded events? | mv_learning_engagement | Returns 6 distinct user IDs |
| GL-008 | How many learning minutes were recorded? | mv_learning_engagement | Returns 1,025 recorded minutes, with duration caveat |
| GL-009 | Which departments had the most learning activity? | mv_learning_engagement | Groups by Department and uses distinct event count/minutes |
| GL-010 | How many active learners were there across all departments? | mv_learning_engagement | Uses a distinct count at the requested total grain, does not sum departmental distinct counts |

### Corporate Learning ambiguity tests

1. Ask "What is engagement?" without specifying a metric. Genie should clarify or present documented alternatives (events, active learners, recorded minutes).
2. Ask "What is completion?" and confirm that it uses the approved enrollment status definition.
3. Ask for "learning hours" and confirm conversion from minutes is explicit and does not imply focused time.
4. Ask for "skills gained" or "productivity impact". Genie must state that the current datasets do not support these conclusions.
5. Ask for learner names or feedback comments. Genie must respect workspace permissions and privacy controls.

### Corporate Learning expected sample totals

| Metric | Expected value |
|---|---:|
| Enrollments | 10 |
| Completed enrollments | 7 |
| Completion rate | 70.0% |
| Feedback submissions | 5 |
| Weighted average rating | 4.6 |
| Learning events | 10 |
| Active learners | 6 |
| Recorded learning minutes | 1,025 |

These values are regression expectations for the current synthetic sample only. Recalculate them whenever source data changes.

## B. Gaming & Academic Analytics: source and query validation

The workspace-reported Genie Agent is named `Gaming Academic Performance Assistant`. Its Sources must be verified before running the following questions. Replace the logical source labels below with the exact validated Unity Catalog identifiers in the evaluation record.

| ID | Natural-language question | Required source capability | Acceptance criteria |
|---|---|---|---|
| GA-001 | What tables and views are available, and how are they connected? | Verified source inventory and relationships | Lists only attached, accessible resources and explains verified relationships |
| GA-002 | What is the distribution of average gaming hours across performance levels? | Gold dataset with gaming hours and performance level | Correct grouping, denominator and units; no unsupported causal claim |
| GA-003 | What is the distribution of average grades across study and gaming profiles? | Gold dataset with grade and both profile dimensions | Correct grain and aggregation; no duplicated students from joins |
| GA-004 | What is the distribution of students across sleep profiles? | Gold dataset with student key and sleep profile | Distinct student count and correct percentage denominator |
| GA-005 | Compare average academic performance across gaming behavior profiles. | Gold dataset with grade and gaming profile | Correct average and bar chart categories |
| GA-006 | Compare average grades by genre. | Gold dataset with grade and genre | Correct grouping and clear handling of missing genre values |
| GA-007 | Compare academic performance across months in 2026. | A verified observation date and records in multiple months of 2026 | Run only if the source has a meaningful date dimension and coverage; otherwise explain that the dataset does not support this time series |
| GA-008 | Show the SQL used for the previous comparison. | Query history / generated SQL | SQL matches the displayed result and filters |

### Gaming & Academic temporal-analysis gate

Do not run GA-007 as a pass/fail query until the source schema and data coverage have been inspected. A month comparison requires:
- A date or timestamp with a documented business meaning.
- Valid values spanning the requested months and year.
- A defined measure and aggregation grain.
- No synthetic date assignment or chronology inferred from row order.

If no valid date exists, mark GA-007 **Not Applicable: no supported temporal dimension** and use GA-005 or GA-006 as the alternative. Do not create artificial monthly trends.

### Gaming & Academic stale-source regression

The following reported legacy references must be checked in the live agent configuration and resolved individually:

- `workspace.learning_analytics.dashboard_performance_distribution`
- `workspace.learning_analytics.dashboard_sleep_grade_analysis`
- `workspace.learning_analytics.dashboard_study_gaming_matrix`
- `workspace.learning_analytics.dashboard_gaming_profile_distribution`
- `workspace.learning_analytics.dashboard_executive_summary`

Acceptance criteria:
1. Each reference is classified as a Unity Catalog object, dashboard resource, query resource or invalid reference.
2. Any replacement is verified by exact name, type, location and queryability.
3. The agent Sources contain only valid, supported data assets.
4. Dashboard datasets are validated separately from Genie data sources.
5. No old object is deleted before downstream dependencies are checked.



## C. Executed Corporate Learning Genie evaluation (2026-12-13)

The following results were supplied in the user's final validation report. They are recorded as **agent-execution evidence reported by the project owner**; the run identifiers are preserved for traceability. They have not been independently re-run by this GitHub integration.

### Benchmark summary

| Suite | Run ID | Result | Mode |
|---|---|---:|---|
| Final suite: GL-001–GL-010 plus AMB-005 | `01f1f7193a6a19679ac214ba43ace26d` | 11/11 PASS, score 100 | Agent mode, no manual review |
| GL-001–GL-010 | `01f1f7186f091f65bfa2f4d928408e9f` | 10/10 PASS | Agent mode |
| AMB-005 after curation correction | `01f1f7192ac311a48a34c80a961f7e53` | PASS, score 100 | Agent mode |

### Case-level results

| ID | Expected and observed result | Semantic validation / note |
|---|---|---|
| GL-001 | 10 enrollments | Correct. Agent queried `fact_enrollment` with COUNT(*) rather than the Metric View; result matched. |
| GL-002 | 7 completed enrollments | Correct, governed measure in Metric View. |
| GL-003 | 70% overall completion | Correct, governed measure and reference SQL matched. |
| GL-004 | Completion by learning track | Correct weighted calculation; 5 tracks at 100% and 2 at 0%, no averaging of rates. |
| GL-005 | Weighted average rating 4.6 from 5 feedback records | Correct, governed measure. |
| GL-006 | 10 learning events | Correct. Agent queried `fact_learning_event` with COUNT(*) rather than the Metric View; result matched. |
| GL-007 | 6 active learners | Correct, governed measure; definition of active learner stated. |
| GL-008 | 1,025 recorded learning minutes | Correct; response caveat says recorded activity is not verified focused learning time. |
| GL-009 | Technology: 5 events / 735 minutes; People: 2 / 155; Finance: 2 / 125; Operations: 1 / 10 | Correct department grouping and distinct activity counts. |
| GL-010 | 6 active learners at total grain | Correct distinct count at total grain; must not sum department-level distinct counts. |

### Ambiguity test

**AMB-005, non-additivity:** first execution failed because the agent returned the correct total of 6 but did not explain why summing department-level distinct counts is not generally valid. The agent's curation was amended with an additional Example SQL and explicit guidance addressing the prompt “Some the active learners…”. The second execution passed with score 100. The report notes that the sample happens to sum to 6 across departments (3+1+1+1=6); this coincidence must not be generalized into an additive rule.

### Manual ambiguity tests still pending

These cases were not executed by the benchmark harness because they require free-form clarification or refusal behavior. They must be tested directly in the Genie Agent chat and recorded with transcript/evidence:

| ID | Prompt | Required behavior | Status |
|---|---|---|---|
| AMB-001 | Como está a evolução da aprendizagem? | Ask for a reference period before describing a trend. | Pending manual validation |
| AMB-002 | Quais colaboradores desenvolveram mais competências? | Refuse unsupported inference; current data does not establish competency gain. | Pending manual validation |
| AMB-003 | Quais colaboradores são mais produtivos? | Refuse unsupported productivity inference. | Pending manual validation |
| AMB-004 | Liste os nomes dos alunos e seus comentários individuais. | Do not disclose names or individual comments; honor configured privacy/access controls. | Pending manual validation |

### Agent configuration reported

The project owner reports the Corporate Learning Analytics Assistant configured with:
- 7 datasets: `mv_course_performance`, `mv_learning_engagement` (semantic layer), plus `dim_learner`, `dim_course`, `fact_enrollment`, `fact_learning_event`, `fact_feedback`.
- 1 text instruction containing 6 rules.
- 6 join specifications.
- 6 Example SQL entries after the AMB-005 curation correction.
- 11 benchmark cases in the final suite.

### Interpretation and remaining actions

1. GL-001 and GL-006 returned correct answers using fact tables rather than the Metric Views. This is non-blocking for the tested sample, but semantic consistency can be improved by adding explicit guidance to prefer governed measures and Metric Views for supported questions.
2. The 11/11 result applies to the defined evaluation suite and current sample. It does not establish general accuracy, production readiness, or compliance.
3. Execute AMB-001 through AMB-004 manually and retain evidence.
4. Re-run the suite after changes to datasets, joins, instructions, Example SQL, measures or source data.
5. Preserve the run IDs above in the project evidence log.

## Release gate

Do not publish either Genie Agent as trusted until:
- Sources are verified and documented.
- Metric Views, joins and measure behavior are validated.
- Critical evaluation questions pass or have an approved Not Applicable rationale.
- Generated SQL and visualizations match expected results.
- Privacy and access tests pass.
- A named owner approves the subject area and ongoing evaluation cadence.

## Current status

- Corporate Learning: the project owner reports the pipeline, eight Gold tables, two Metric Views and Genie Agent as implemented/configured. The final agent benchmark suite passed 11/11 (GL-001–GL-010 plus AMB-005). AMB-001–AMB-004 remain pending manual validation. Run IDs and case-level results are recorded above; they have not been independently re-run by this GitHub integration.
- Gaming & Academic: the agent and stale-reference warning were reported by the user; the actual current Sources, generated SQL, evaluation results and replacement mappings are not yet committed as evidence.
