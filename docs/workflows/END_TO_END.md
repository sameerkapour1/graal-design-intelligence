# End-to-end GRAAL workflow

## Phase 0 — Environment reconnaissance

Inspect repository, framework, package manager, existing screens, tokens, component library, routes, data contracts, tests, and design files. Record what exists. Do not install anything until a gap is identified.

## Phase 1 — Product definition

Complete `PRODUCT.md`. Define users, tasks, success measures, information architecture, content, edge cases, and risks. Map the key journey.

## Phase 2 — Reference research

Write a research question. Search official/open design systems, relevant product flows, and primary sources. Capture transferable interaction and composition principles. Avoid copying branded assets.

## Phase 3 — Art direction

Complete `DESIGN.md` with a concrete visual point of view. Include an anti-reference list. Use at least one deliberately different alternative for high-visibility/brand-defining work.

## Phase 4 — Design system

Choose canonical token source. Audit components and their variants. Define missing foundations and component contracts. For token work use the DTCG format where suitable. Document what is proposed versus approved.

## Phase 5 — Architecture and implementation plan

Map screens, states, components, data dependencies, responsive behavior, accessibility requirements, and tests. Keep the plan proportional to task size.

## Phase 6 — Build

Implement in small vertical slices. Test interactions as they are built. Keep semantics, responsive behavior, realistic content, and error recovery in scope.

## Phase 7 — Visual review

Render, capture, inspect, and compare at agreed viewports. Review hierarchy, typography, spacing, content, image treatment, state behavior, and consistency. Use evidence-based defects rather than vague feedback.

## Phase 8 — UX/accessibility validation

Walk the primary journey and recovery scenarios. Run automated checks. Perform manual keyboard and zoom/reflow checks; include screen reader spot checks when possible. Document limitations.

## Phase 9 — Regression

Run tests and visual comparison. Confirm fixes did not break other components/screens. Avoid broad token changes to address local issues unless system-wide impact was checked.

## Phase 10 — Learn

Record human-approved lessons. Update project rules only through review. Keep `LEARNING_LOG.md` concise and remove obsolete rules through a documented change.
