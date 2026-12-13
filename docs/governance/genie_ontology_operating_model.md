# Genie Ontology Operating Model

## Purpose

This document defines how the Corporate Learning Lakehouse should govern business context for the Azure Databricks Genie experience. It complements, rather than replaces, the Genie Agent curation and Unity Catalog Semantics runbooks.

**Feature status (December 2026):** Azure Databricks announced Genie Ontology general availability on November 9, 2026. Confirm the feature and dependent Unity Catalog Semantics capabilities are available in the target Azure region and workspace, and verify any account-specific prerequisites. This operating model is a design reference, not evidence that the feature is configured in this project workspace. [Azure Databricks November 2026 release notes](https://learn.microsoft.com/en-us/azure/databricks/release-notes/product/2026/november).

Official references:
- [Genie Ontology](https://learn.microsoft.com/en-us/azure/databricks/genie/genie-ontology/)
- [Unity Catalog Semantics](https://learn.microsoft.com/en-us/azure/databricks/business-semantics/)
- [Answer business questions with Genie Ontology](https://learn.microsoft.com/en-us/azure/databricks/getting-started/starter-journey/genie-ontology/)

## 1. What Genie Ontology changes

Genie Ontology is a unified context layer for the Genie family. It combines:

- **Modeled knowledge:** business context explicitly defined and governed through Unity Catalog Semantics, including Metric Views, Domains/Subdomains, Pages and certification/deprecation signals.
- **Learned knowledge:** context snippets automatically inferred from existing assets and usage, including Metric Views, dashboards, SQL queries and Genie Agents.

Genie One and Genie Code use the same ontology context. Genie Agents remain domain-specific conversational interfaces curated with their own supported sources, examples and instructions. Do not assume that configuring a Genie Agent automatically creates or completes the modeled business ontology.

Modeled knowledge is the authoritative layer for business-critical definitions and takes precedence over conflicting learned context. Learned snippets are not edited directly; improve them by correcting their source assets or by defining the concept as modeled knowledge.

## 2. Relationship between the governance assets

| Asset | Governance role | Corporate Learning example |
|---|---|---|
| Domain | Business-aligned grouping for discovery | Corporate Learning |
| Subdomain | More specific business grouping | Learning Operations |
| Page | Authoritative definition of a business concept | Course Completion |
| Metric View | Reusable executable KPI definition | mv_course_performance |
| Table Wiki | Table-specific purpose, grain, sources and usage | mart_course_performance |
| Certification | Trust signal for approved assets | Approved Gold production asset |
| Dashboard | Consumption experience and source of learned context | Learning performance dashboard |
| Genie Agent | Curated conversational interface | Corporate Learning Analytics Agent |

These assets are complementary. A Page does not replace a Metric View; a Metric View does not replace table-level documentation; a dashboard is not a Unity Catalog table; and a Genie Agent is not itself proof that its underlying data is certified.

## 3. Proposed Corporate Learning ontology

The current synthetic data supports Learning Operations only. Keep Data Literacy and AI Enablement as planned subdomains until dedicated data sources and accountable owners are available.

Proposed organization:

```text
Corporate Learning (Domain)
└── Learning Operations (Subdomain)
    ├── Learner
    ├── Course
    ├── Enrollment
    ├── Course Completion
    ├── Active Learner
    ├── Learning Engagement
    └── Learning Feedback

Future, subject to data and owner readiness:
├── Data Literacy
└── AI Enablement
```

Recommended Pages should define the business concepts, their scope, owners, inclusion/exclusion rules, authoritative measures, related Metric Views and known limitations.

## 4. Production taxonomy policy

For the Gaming & Academic workload, the project policy reserves official Domain/Subdomain association for approved business assets in a verified production Gold boundary.

- Bronze, Silver and development Gold are not automatically assigned production business taxonomy.
- Production Gold assets can be associated after business purpose, ownership, quality and publication are approved.
- Serving views and Metric Views can be associated when they expose approved production Gold assets.
- Dashboards and Genie Agents can be associated as governed consumption products when their authoritative sources are approved production Gold assets.
- Operational quality and observability assets remain operational by default.

The catalog name `workspace` does not prove a production environment. Confirm environment boundaries first.

## 5. Curation workflow

1. Confirm Unity Catalog Semantics and Genie Ontology feature availability in the target Azure workspace.
2. Verify the technical asset inventory, object types, environment and permissions.
3. Confirm business Domain/Subdomain and accountable owner.
4. Define critical business concepts in Pages, with clear definitions and exclusions.
5. Define reusable KPIs in Metric Views and validate their grain, filters, joins and aggregation behavior.
6. Document each important table with a Wiki where supported.
7. Apply certification only after the documented approval criteria are met.
8. Curate Genie Agents with verified queryable data sources, instructions and SQL examples.
9. Validate dashboards, SQL queries and Genie Agent behavior against the same modeled definitions.
10. Inspect ontology context used in answers where the feature is available; correct source metadata or model missing authoritative concepts.
11. Record changes, owners, validation evidence and review dates in the repository.

## 6. Quality and conflict controls

- Model business-critical definitions explicitly; do not rely only on automatically learned snippets.
- Keep table, column, Page and Metric View definitions consistent.
- Remove or restrict obsolete and experimental assets so stale context does not compete with trusted assets.
- Use Unity Catalog permissions to control access to source assets; ontology context must not be treated as an access-control substitute.
- Avoid duplicate metrics with different names or inconsistent denominators.
- Keep examples and agent instructions aligned with the authoritative metric definitions.
- Record the provenance and review date for important business definitions.

## 7. Current project status

The repository contains draft Page content, Metric View SQL, governance policies and Genie Agent evaluation criteria. These are versioned design artifacts. The current repository does not prove that Pages, Domains, Metric Views, certification, Genie Ontology or a Corporate Learning Genie Agent have been deployed and validated in a live workspace.

For the Gaming & Academic Agent, a warning about five unresolved legacy resource references has been documented. Resolve those references using the [Genie Agent guide](../consumption/databricks_genie.md) and [evaluation set](../consumption/genie_evaluation.md) before treating its answers as trusted.

## 8. Operational ownership

| Responsibility | Accountable role |
|---|---|
| Business concept and KPI definition | Business data owner |
| Glossary, Pages, Wikis and metadata quality | Data steward |
| Metric View implementation and technical validation | Analytics / data engineering |
| Unity Catalog permissions and platform availability | Data platform owner |
| Genie Agent examples and evaluation | Analytics owner / designated agent curator |
| Certification approval | Authorized data owner / governance process |

Review critical definitions when source schemas, business rules, regulatory requirements or consumer needs change.
