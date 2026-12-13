# Genie Code and Agent-Assisted Development

## Purpose

This document defines how Databricks Genie Code may be used as a development assistant for the Corporate Learning Lakehouse and Gaming & Academic Analytics projects. Genie Code and Genie Agents have different responsibilities:

- **Genie Code** assists builders with development tasks in the Databricks workspace, such as understanding data, authoring and revising SQL or Python, investigating errors and supporting multi-step workflows.
- **Genie Agents** provide governed natural-language analytics experiences to business users over curated data assets.

Genie Code is not a production data product and does not replace code review, testing, Unity Catalog governance or release approvals.

## Recommended use cases

| Workstream | Genie Code use | Required human control |
|---|---|---|
| Notebook 04 Gold models | Inspect dependencies, propose corrections, explain transformations and help execute the approved notebook | Review code and target objects before execution; validate all eight expected outputs |
| Metric Views | Draft and review metric definitions and YAML | Validate grain, joins, aggregation behavior and supported runtime |
| Data quality | Explain failures and propose additional checks | Review rule semantics and inspect actual failing records |
| Unity Catalog | Help inspect schemas, columns, descriptions and metadata | Apply grants, tags, ownership and certification only through approved governance procedures |
| Genie Agent configuration | Prepare source recommendations, instructions and example SQL | Attach only verified queryable sources; evaluate before release |
| Documentation | Explain implemented code and draft technical documentation | Reconcile every claim against actual workspace evidence |
| Debugging | Interpret errors and suggest fixes | Do not accept a fix that changes business semantics without review |

## Safe operating workflow

1. **Inspect:** ask Genie Code to inventory the relevant notebooks, schemas, tables and dependencies in read-only mode.
2. **Plan:** request a proposed change list, affected objects, assumptions and rollback approach.
3. **Review:** inspect generated SQL/Python, write operations, overwrite behavior, deletes and permission changes.
4. **Execute narrowly:** run only the approved notebook or statement in the development environment.
5. **Validate:** query object existence, schema, row counts, grain, keys, quality results and lineage.
6. **Record:** capture run IDs, SQL outputs, errors, screenshots or exported definitions.
7. **Version:** commit reviewed source files and update implementation status.
8. **Promote:** use a separate approval and controlled release process for production.

## Project-specific execution boundary

For the Corporate Learning project, the current audit reports:
- Bronze and Silver tables are implemented.
- The quality run reports 17/17 PASS.
- The Gold modeling notebook 04 remains blocked by Auto Mode.
- Eight Gold business objects are expected but not yet validated.
- Corporate Metric Views and the Corporate Learning Genie Agent are not yet created.

The first authorized execution target is notebook 04 in the development environment. The execution must stop and report results and errors before creating any Metric Views, Genie Agents, dashboards, jobs or other assets.

For Gaming & Academic Analytics, the migration to schema-per-layer is workspace-reported. Re-run notebooks 01–08 and render the dashboard before declaring the workload fully validated.

## Prompt template: read-only diagnosis

> Inspect the specified project and report the current state of notebooks, catalogs, schemas, tables, views, Metric Views, dashboards, Genie Agents and jobs. Do not execute SQL or Python, modify files, create objects, change permissions or delete anything. Separate directly observed facts from assumptions. Include exact object identifiers and evidence.

## Prompt template: pre-execution review

> Review the specified notebook or SQL script without executing it. List every object it may create, replace, update or delete; its dependencies; write modes; business rules; expected row counts; failure modes; and rollback considerations. Identify any operation that may overwrite existing data or change permissions. Provide a step-by-step execution plan and acceptance tests.

## Prompt template: controlled execution

> Execute only the explicitly named notebook or statement in the development environment. Do not create downstream assets. Stop on the first critical error or unexpected overwrite. After execution, report the run identifier, each created or modified object, row counts, schema, grain, key checks, quality results, warnings and full error details. Do not claim success without queryable validation evidence.

## Prohibited shortcuts

- Do not infer that a catalog named `workspace` is production.
- Do not create production catalogs, grants or certifications without approved architecture and ownership.
- Do not attach unverified or nonexistent objects to a Genie Agent.
- Do not fabricate dates or time-series behavior.
- Do not export workspace data to Git until provenance, privacy and redistribution rights are checked.
- Do not drop empty schemas or permanently delete trashed assets without explicit approval and dependency checks.
- Do not treat generated code or a successful notebook cell as proof that all downstream assets are correct.

## Evidence record

For every Genie Code-assisted change, record:
- Project, environment and notebook/script.
- Prompt or task description.
- Generated code review outcome.
- Databricks run ID and timestamp.
- Objects created or modified.
- Validation SQL and results.
- Errors and remediation.
- Reviewer and approval.
- Git commit SHA.

A Genie Code interaction is not itself deployment evidence. Only reproducible workspace results and versioned artifacts establish implementation status.
