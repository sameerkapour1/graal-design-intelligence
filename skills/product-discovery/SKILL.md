---
name: product-discovery
description: Turn an ambiguous product or interface request into a grounded product brief, user journeys, information architecture, content model, requirements, and states before visual design or implementation.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
---

# Product Discovery

## Objective

Prevent the agent from designing a plausible-looking screen for the wrong problem.

## Procedure

1. Inspect available product documentation, routes, analytics/event names, existing copy, domain models, and user feedback. Do not infer private facts from absent evidence.
2. Separate `Observed`, `Inferred`, `Assumed`, `Unknown`, and `Decision`.
3. Define primary user segments by task and context, not invented demographics.
4. Express the primary job as: “When [situation], I need to [motivation/action], so I can [outcome].”
5. Identify the primary task, secondary tasks, frequency, urgency, expertise, environment, and consequences of error.
6. Map the end-to-end journey: trigger → entry → orientation → action → feedback → recovery → completion/exit.
7. Build an information architecture and content inventory. Prioritize what users need to know or decide before what the business wants to promote.
8. Specify data fields, permissions, validation, loading, empty, error, success, unavailable, and destructive-confirmation states.
9. Define measurable success signals and guardrails. Avoid inventing numeric targets; label proposed metrics.
10. Identify risks: sensitive data, irreversible actions, payment, safety, legal/regulatory, localization, network conditions, and assistive technology.

## Output

Produce or update `PRODUCT.md` using `templates/project/PRODUCT.md`. Include a concise decision log and unresolved questions. Do not begin detailed art direction until the task, hierarchy, and required states are sufficiently clear.

## Anti-patterns

- Persona theatre unsupported by research.
- Fake business metrics or invented customer quotes.
- Starting with a dashboard template before understanding the information relationships.
- Assuming all users are novice, desktop, fast-network, able-bodied, or English-speaking.
- Treating a page list as a complete user journey.
