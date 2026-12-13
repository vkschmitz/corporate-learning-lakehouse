# Data Governance Model

## Purpose

Define the minimum governance controls for a trustworthy corporate learning analytics product.

## Roles and accountability

| Role | Accountability |
|---|---|
| Business data owner | Approves purpose, definitions, access expectations and quality thresholds |
| Data steward | Maintains business glossary, metadata, issue triage and rule alignment |
| Data platform owner | Operates storage, access, reliability and platform controls |
| Data engineer / analytics engineer | Implements ingestion, transformations, tests and technical lineage |
| Analytics consumer | Uses metrics within documented definitions and access conditions |

These are proposed accountabilities for the portfolio model, not assigned real people.

## Governance domains

### Ownership and stewardship
Assign an owner and steward to each critical entity and published metric. Record escalation paths and review cadence.

### Metadata and business glossary
Document business definitions for learner, enrollment, completion, active learner, learning event and learning track.

### Data quality
Link each critical data element to validation rules, thresholds, issue ownership and remediation status.

### Classification and privacy
Learner records can contain personal information. Minimize identifiers, avoid publishing names in broad-access analytical layers, and restrict free-text feedback. Apply purpose limitation, retention and deletion rules before using real data.

### Access control
Apply least privilege by role and dataset. Separate administrative access from consumption access. Review permissions periodically.

### Lineage and traceability
Track source file, ingestion batch, transformation version and downstream products. Consumers should be able to trace a KPI back to its source entities and definition.

### Metric governance
Every certified metric should have a name, definition, grain, calculation, owner, refresh expectation and known limitations.

## Databricks governance target

Unity Catalog is a target implementation option for catalog, schema, table, permission, lineage and audit controls. No Unity Catalog configuration is included in the current repository.

## Governance operating cycle

1. Define business purpose and owner.
2. Classify the data and approve access.
3. Document the data contract and metric definition.
4. Implement quality and lineage controls.
5. Monitor issues and consumer feedback.
6. Review definitions, access and retention periodically.

## Status

Governance model documented. No production governance configuration is deployed through this repository.
