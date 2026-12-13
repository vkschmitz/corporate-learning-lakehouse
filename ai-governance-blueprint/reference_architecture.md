# AI Governance Reference Architecture: Azure and Databricks

## 1. Architecture principle

Governance controls span the full AI system lifecycle. They should not be implemented as a single approval form or a single platform feature. The architecture combines organizational workflow, metadata and evidence, data controls, AI runtime controls, monitoring and human oversight.

## 2. Logical architecture

```text
BUSINESS AND GOVERNANCE
  AI policy | Use-case intake | Risk assessment | RACI | Approvals
                         |
                         v
AI INVENTORY AND EVIDENCE
  System cards | Model/provider inventory | Data lineage
  Risk register | Evaluation records | Exceptions | Audit evidence
                         |
                         v
DATA AND KNOWLEDGE FOUNDATION
  Azure / Databricks data platforms
  Unity Catalog | Access control | Classification | Lineage | Quality
  Approved documents | Retrieval corpus | Data minimization
                         |
                         v
AI APPLICATION AND MODEL LAYER
  Azure AI Foundry / approved model endpoints
  Databricks Mosaic AI / Model Serving
  Copilots | RAG applications | Agents | Third-party models
                         |
                         v
RUNTIME CONTROL PLANE
  Identity | Secrets | Network | Content safety
  Prompt and tool boundaries | Rate limits | Human approval
  Logging | Evaluation | Version and deployment controls
                         |
                         v
OBSERVABILITY AND OVERSIGHT
  Quality | Groundedness | Safety | Bias indicators
  Latency | Cost | Drift | User feedback | Incidents
  Review | Rollback | Suspension | Retirement
```

## 3. Control mapping

| Governance requirement | Azure / Microsoft examples | Databricks examples | Evidence |
|---|---|---|---|
| Identity and access | Microsoft Entra ID, managed identities, RBAC | Unity Catalog privileges, workspace permissions, service principals | Access review and test results |
| Data governance | Azure data controls and Purview capabilities where adopted | Unity Catalog, lineage, tags, row filters and column masks | Data inventory, lineage, grants |
| Model and application inventory | Azure AI Foundry project and deployment records | Model Registry / MLflow and serving endpoint inventory | AI system card and model record |
| Evaluation | Azure AI Foundry evaluation capabilities | MLflow evaluation and model/application evaluation workflows | Versioned evaluation dataset and results |
| Runtime security | Approved endpoint controls, network and identity configuration | Model Serving controls and platform security configuration | Threat model and runtime tests |
| Agent tool governance | Tool allowlists, identity, approval workflows in the selected agent runtime | Agent and serving architecture controls, Unity Catalog governed data access | Tool inventory, permissions, action logs |
| Monitoring | Azure Monitor and application telemetry | Inference tables and platform monitoring capabilities where configured | Dashboards, alerts, incident records |
| Human oversight | Application workflow and business review | Application workflow and business review | Review logs and override evidence |

Product capabilities and availability vary by cloud, region, SKU and release. Validate current documentation and workspace entitlements before designing implementation commitments.

## 4. Databricks governance boundary

Unity Catalog is a foundational control plane for data and supported AI assets. It supports discovery, access governance and lineage for supported objects. It does not replace enterprise AI policy, impact assessment, human oversight, legal review or end-to-end agent governance.

For AI systems using Databricks:
- Govern source tables, feature data, retrieval corpora and outputs.
- Use least-privilege identities for serving and agent tools.
- Record model, prompt, code and evaluation versions.
- Restrict tools and downstream actions.
- Monitor production behavior and preserve incident evidence.
- Review the current Databricks AI governance documentation for feature-specific controls.

## 5. Microsoft governance boundary

Azure AI Foundry provides capabilities for building, evaluating and operating AI applications. Microsoft Responsible AI guidance provides principles and practices. Neither product configuration nor a successful evaluation alone establishes organizational compliance. Connect platform telemetry and configuration evidence to the enterprise AI inventory and risk process.

## 6. Architecture decision record

For each deployment, document:
- System boundary and intended purpose.
- Hosting and model provider.
- Data sources, regions and classifications.
- Identity and access model.
- Retrieval and tool dependencies.
- Human approval points.
- Logging, retention and monitoring.
- Evaluation strategy and acceptance thresholds.
- Rollback, incident and retirement procedures.
- Control owner and evidence location.
