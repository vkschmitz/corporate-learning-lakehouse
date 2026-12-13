# AI Lifecycle Controls

## Lifecycle and stage gates

| Stage | Key questions | Required controls and evidence | Gate |
|---|---|---|---|
| 1. Discover and intake | What problem is being solved? Why AI? Who is affected? | Use-case record, purpose, alternatives, sponsor, initial risk screen | Accept, reject or request redesign |
| 2. Assess | What harms, obligations and dependencies exist? | Risk assessment, privacy/security/legal review, data rights, supplier review | Risk owner approval |
| 3. Design | What is the system boundary and control design? | Architecture, data flow, threat model, human oversight, transparency, fallback | Design approval |
| 4. Build or procure | What data, model, prompts, tools and components are used? | Versioning, access controls, provenance, secure development, supplier controls | Build readiness |
| 5. Validate | Does the system work safely for its intended context? | Functional, quality, fairness, robustness, safety, privacy and security evaluations | Independent validation where risk warrants |
| 6. Deploy | Are users, support and rollback ready? | Release approval, user communication, training, monitoring, rollback and incident runbook | Production authorization |
| 7. Operate | Is the system behaving as approved? | Monitoring, access review, feedback, incident response, periodic reassessment | Continue, restrict or suspend |
| 8. Change | Has the model, data, prompt, tool, policy or context changed? | Change impact assessment, regression tests, renewed approvals | Revalidate and approve |
| 9. Retire | Can the system be safely decommissioned? | Disable endpoints and credentials, preserve required records, delete data appropriately | Closure approval |

## Minimum controls for generative AI

- Define approved and prohibited use cases.
- Classify data allowed in prompts and retrieval sources.
- Prevent secrets and restricted data from entering unapproved services.
- Test prompt injection, jailbreaks, data leakage and unsafe outputs.
- Restrict agent tools by least privilege and explicit allowlists.
- Require confirmation before consequential or irreversible actions.
- Log sufficient evidence while minimizing sensitive prompt and response retention.
- Provide user disclosure, limitations and escalation routes.
- Evaluate groundedness, citation quality, refusal behavior and task success.
- Reassess when model versions, system prompts, tools, retrieval indexes or user populations change.

## Minimum controls for AI agents

Agent governance must include the agent identity, tool inventory, delegated permissions, action boundaries, approval checkpoints, memory policy, observability and kill switch. Treat each connected tool and downstream action as part of the system risk assessment.

## Evidence rule

A control is not considered implemented because it appears in a design document. Record its owner, implementation location, test method, result, date and evidence link. Exceptions require an approver, rationale, compensating controls and expiry date.
