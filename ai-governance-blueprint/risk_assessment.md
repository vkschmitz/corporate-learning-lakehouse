# AI Risk Assessment

## 1. Assessment dimensions

Assess the complete use case, not only the underlying model.

| Dimension | Assessment prompts |
|---|---|
| Intended purpose | Is the purpose specific, legitimate, documented and bounded? |
| Affected stakeholders | Who uses, is evaluated by, or may be affected by the system? |
| Consequence | Could outputs affect rights, safety, livelihood, finances or access to services? |
| Autonomy | Does the system recommend, decide or execute actions? |
| Scale and exposure | How many people, records, processes or decisions are affected? |
| Reversibility | Can an incorrect output or action be detected and reversed? |
| Data | Are personal, sensitive, confidential, copyrighted or regulated data involved? |
| Model and supplier | Are provenance, terms, limitations, hosting and change practices understood? |
| Security | Could prompt injection, data exfiltration, model abuse or tool misuse occur? |
| Reliability | What happens when the system is wrong, unavailable or manipulated? |
| Transparency | Can users understand that AI is involved and what its limitations are? |
| Human oversight | Is a qualified person able to review, override and escalate? |

## 2. Practical triage

Use this as an internal screening aid, not as a legal classification.

| Internal tier | Indicative characteristics | Governance route |
|---|---|---|
| Tier 1: Limited | Internal productivity, low consequence, no sensitive data, no autonomous external action | Standard intake, acceptable-use controls, basic testing and owner approval |
| Tier 2: Material | Business process support, broad user population, confidential data, customer-facing content or consequential recommendations | Formal risk assessment, privacy/security review, documented evaluation, human oversight and monitoring |
| Tier 3: High impact | Potential significant effect on individuals, essential services, employment, financial access, safety, rights or autonomous consequential action | Enhanced impact assessment, legal/compliance review, independent validation, senior risk acceptance and continuous monitoring |
| Prohibited or unacceptable | Purpose or behavior prohibited by law or organizational policy, or risks cannot be mitigated to approved appetite | Do not deploy; suspend or redesign |

Legal categories must be determined separately under applicable law. Internal tiers do not replace statutory classifications.

## 3. Risk scoring

For each risk, record:
- Likelihood: 1 (rare) to 5 (almost certain).
- Impact: 1 (negligible) to 5 (severe).
- Inherent score: likelihood multiplied by impact.
- Existing controls and their tested effectiveness.
- Residual likelihood and impact after controls.
- Risk owner, treatment, due date and acceptance authority.

Suggested internal bands: 1-4 low, 5-9 moderate, 10-16 high, 17-25 critical. Organizations must approve their own scoring thresholds and escalation rules.

## 4. Risk register fields

| Field | Description |
|---|---|
| Risk ID | Unique identifier |
| AI use case / system | Link to inventory record |
| Risk scenario | Specific cause, event and consequence |
| Risk category | Privacy, security, bias, safety, reliability, IP, transparency, misuse, compliance |
| Affected stakeholders | People, groups or processes exposed |
| Inherent likelihood / impact | Before controls |
| Existing controls | Implemented and evidenced controls |
| Residual likelihood / impact | After controls |
| Treatment | Mitigate, avoid, transfer or accept |
| Owner and approver | Named accountable roles |
| Due date / status | Tracking and escalation |
| Evidence | Test, review or monitoring record |

## 5. Reassessment triggers

Reassess when intended purpose, model, provider, prompt, retrieval corpus, data source, agent tool, permissions, user population, geography, decision context or applicable law changes. Reassess after material incidents, recurring complaints, performance degradation or unexplained output shifts.
