# AI Governance Blueprint

A reusable, implementation-oriented blueprint for governing AI systems across their lifecycle. The project connects organizational accountability, risk management, data governance, technical controls, human oversight and evidence.

## Purpose

Provide a practical operating model for organizations that develop, procure, configure or use AI systems. The blueprint is technology-aware but vendor-neutral. Azure AI, Microsoft Copilot, Databricks Mosaic AI and third-party models can be mapped to the same governance controls.

## Project contents

| Document | Purpose |
|---|---|
| [Governance Framework](framework.md) | Principles, scope, governance pillars and reference standards |
| [AI Lifecycle Controls](lifecycle_controls.md) | Stage gates from idea and intake to retirement |
| [AI Risk Assessment](risk_assessment.md) | Risk classification, impact assessment and treatment |
| [Roles and RACI](roles_raci.md) | Accountability across business, data, technology, risk and legal |
| [Reference Architecture](reference_architecture.md) | Governance architecture across Azure and Databricks |
| [Monitoring and Incident Management](monitoring_incidents.md) | Performance, drift, safety, incidents and escalation |
| [AI Use Case Register](templates/ai_use_case_register.md) | Reusable intake and inventory template |
| [AI System Card](templates/ai_system_card.md) | Reusable system documentation template |

## Operating principles

1. Accountability remains with the organization deploying or using the system.
2. Risk classification precedes production approval.
3. Data governance and AI governance are connected but distinct disciplines.
4. Human oversight must be meaningful and proportionate to risk.
5. Security, privacy, transparency, fairness, robustness and traceability are lifecycle requirements.
6. Approval is evidence-based, time-bounded and subject to reassessment.
7. Generative AI and agentic systems require controls for prompts, tools, retrieval, actions and human escalation.

## Relationship to Corporate Learning Lakehouse

This blueprint is a separate governance workstream from the Corporate Learning Lakehouse implementation. The Lakehouse can be used as a case study for governed data products and AI-enabled analytics, but AI system governance applies more broadly to models, agents, copilots and automated decision-support systems.

## Implementation status

This repository contains a reference framework and templates. It does not certify an organization, approve a specific AI use case or configure controls in Azure, Databricks or another platform. Organization-specific policies, owners, risk appetite and legal obligations must be approved before operational adoption.

## Reference standards and guidance

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST AI RMF Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
- [OECD AI Principles](https://oecd.ai/en/ai-principles)
- [EU AI Act](https://artificialintelligenceact.eu/)
- [Microsoft Responsible AI](https://www.microsoft.com/ai/responsible-ai)
- [Azure AI Foundry documentation](https://learn.microsoft.com/azure/ai-foundry/)
- [Databricks AI Governance](https://docs.databricks.com/aws/en/machine-learning/)
