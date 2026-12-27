# Skill composition and agent setup

## Do not load everything at once

A large bundle of overlapping skills can waste context and create conflicting instructions. Keep a short always-on operating rule (`AGENTS.md`) and load specialist skills only when their task is active.

## Recommended composition

### Always-on
- `AGENTS.md` — project-level guardrails.
- `graal-core` — only for substantial product/UI work, as the orchestrator.

### Select by task
- New product/ambiguous feature: `product-discovery` → `design-research` → `art-direction` → `design-system` → `ui-implementation` → `visual-qa` + `accessibility`.
- New screen in existing product: inspect context → `design-research` if necessary → `ui-implementation` → `ux-review` → `visual-qa`.
- Figma handoff: `design-system` + `ui-implementation` + browser QA.
- Visual polish: `ux-review` + `art-direction` + `visual-qa`; do not load product discovery unless the product brief is missing or wrong.
- Component library: `design-system` + `accessibility` + Storybook/visual regression.
- Motion: `motion` + `accessibility` + `visual-qa`.

## Third-party skills

A reasonable starting stack:
- One art-direction/anti-generic skill (GRAAL art-direction OR Impeccable OR Anthropic Frontend Design; compare and choose one primary authority).
- One motion skill (GRAAL motion OR Emil Kowalski's skill set).
- One design-system knowledge source (GRAAL design-system + project metadata; optionally TDP or Google Stitch skill).
- One browser QA interface (Playwright CLI is a good default).

Do not install multiple skills that all rewrite the same `DESIGN.md`, tokens, or component rules. If combining them, designate one source of truth and document how conflicts are resolved.

## Priority when rules conflict

1. User's explicit product requirements and safety/legal constraints.
2. Existing approved project design system and accessibility requirements.
3. Product-specific `PRODUCT.md`, `DESIGN.md`, `UX_GUIDELINES.md`.
4. GRAAL core rules and relevant specialist skill.
5. External tool/skill suggestions.
6. Model defaults.

When a conflict remains, explain it and ask for a decision if the choice is high-impact. Do not silently override the established system.
