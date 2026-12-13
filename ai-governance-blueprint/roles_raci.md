# AI Governance Roles and RACI

## Roles

- **Executive sponsor:** provides mandate, resources and risk appetite.
- **AI governance forum:** approves policy, resolves exceptions and oversees portfolio risk.
- **Business / use-case owner:** accountable for purpose, value, users, operating process and residual business risk.
- **AI product or system owner:** accountable for system lifecycle and product controls.
- **Data owner / steward:** governs data definitions, quality, access, provenance and permitted use.
- **AI / data engineering:** implements model, data, retrieval, prompt, evaluation and operational controls.
- **Platform / security:** identity, network, secrets, logging, threat protection and resilience.
- **Privacy / legal / compliance / risk:** specialist assessment and advice within their mandates.
- **Human reviewer / operator:** performs assigned oversight, escalation and override.
- **Internal audit:** independently evaluates governance design and evidence, without owning operational controls.

## RACI matrix

R = Responsible, A = Accountable, C = Consulted, I = Informed.

| Activity | Executive / Forum | Business owner | System owner | Data owner | Engineering / Platform | Risk, Legal, Privacy |
|---|---|---|---|---|---|---|
| AI policy and risk appetite | A | C | C | C | I | R/C |
| Use-case intake and purpose | I | A/R | C | C | C | C |
| Risk and impact assessment | I | A | R | C | C | R/C |
| Data approval and lineage | I | C | C | A/R | R | C |
| Architecture and security controls | I | C | A | C | R | C |
| Evaluation and validation | I | A | R | C | R | C |
| Production release | I or A by tier | A | R | C | R | C |
| Monitoring and incident response | I | A | R | C | R | C |
| Material change approval | A for high tier | A | R | C | R | C |
| Retirement | I | A | R | C | R | C |

## Accountability rules

1. Every AI system has one named business owner and one named system owner.
2. Accountability cannot be assigned to a model vendor or delegated entirely to an AI governance committee.
3. Specialist functions provide documented review; approval authority follows the organization's delegated authority matrix.
4. High-impact systems require separation between implementation and independent validation where feasible.
5. RACI must be adapted to the organization's actual structure and local regulatory obligations.
