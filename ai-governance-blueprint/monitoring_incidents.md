# AI Monitoring and Incident Management

## 1. Monitoring dimensions

| Dimension | Example signals | Response |
|---|---|---|
| Quality and utility | Task success, accuracy, groundedness, completion rate | Investigate regression, update evaluation or restrict use |
| Safety | Unsafe output rate, policy violations, harmful content | Block, route to review, suspend if material |
| Fairness | Outcome differences across relevant groups where lawful and appropriate to measure | Investigate data, design and contextual causes |
| Privacy and security | Sensitive data exposure, unauthorized access, prompt injection, tool misuse | Contain, revoke access, investigate and notify as required |
| Reliability | Availability, latency, errors, dependency failures | Fail safely, fallback or rollback |
| Drift and change | Input distribution, output behavior, model or provider version changes | Revalidate and approve changes |
| Cost and capacity | Token usage, inference cost, rate limits | Apply budgets, quotas and optimization |
| Human oversight | Review completion, overrides, escalations, unresolved cases | Adjust staffing, workflow or autonomy |

Metrics must be selected for the intended use case. Do not collect sensitive attributes merely to create a fairness dashboard. Establish lawful basis, minimization and access restrictions first.

## 2. Incident severity

- **SEV 1, Critical:** credible risk of serious harm, major sensitive-data exposure, unauthorized consequential action or widespread unsafe behavior. Immediately contain or disable the system and escalate to executive, security, privacy and legal response.
- **SEV 2, High:** material degradation, repeated policy violations, significant affected population or loss of required oversight. Restrict functionality and initiate formal investigation.
- **SEV 3, Moderate:** localized issue with bounded impact and available workaround. Track remediation and reassess risk.
- **SEV 4, Low:** minor defect or user experience issue without material risk. Handle through normal backlog and monitoring.

The organization must align severity definitions with its enterprise incident framework.

## 3. Incident response workflow

1. Detect and record the event.
2. Triage severity, affected system, users, data and actions.
3. Contain: disable tools, revoke credentials, restrict access, pause endpoint or revert version.
4. Preserve relevant evidence with appropriate privacy and retention safeguards.
5. Notify security, privacy, legal, business owner and regulators or affected parties when required.
6. Investigate root cause and contributing sociotechnical factors.
7. Remediate, test and obtain reapproval before resuming.
8. Communicate lessons learned and update risk assessment, controls and training.

## 4. Change management

Revalidation is required for material changes to model/provider, model version, system prompt, retrieval corpus, connected tools, permissions, data source, user population, geography, intended purpose or autonomy level.

## 5. Minimum operational record

Capture system ID, event ID, timestamp, severity, detection source, affected components, impact, containment action, notifications, root cause, corrective action, owner, closure approval and evidence references. Avoid indiscriminate retention of raw prompts or personal data.
