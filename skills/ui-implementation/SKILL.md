---
name: ui-implementation
description: Implement polished, production-oriented user interfaces from a design brief, Figma frame, existing design system, or approved art direction while preserving architecture and accessibility.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
---

# UI Implementation

## Before coding

- Read `AGENTS.md`, `PRODUCT.md`, `DESIGN.md`, and `UX_GUIDELINES.md` where present.
- Inspect the framework, router, app shell, current components, tokens, package manager, tests, and conventions.
- For Figma input, inspect the actual selected frame and its nested components/variables when the connector allows it. Do not rely on a screenshot alone if structured context is available.
- State what is directly observed versus inferred from the design.

## Implementation rules

1. Build the page structure and semantic hierarchy before decorative styling.
2. Reuse existing primitives and components. Prefer composition over duplication.
3. Use semantic tokens and responsive layout primitives. Avoid arbitrary one-off values.
4. Preserve design intent: spacing, type, hierarchy, alignment, content width, density, and component states.
5. Implement real behavior. Buttons must act; forms must validate; navigation must navigate; dismissals and menus must work.
6. Use proper semantics: landmarks, heading order, labels, buttons for actions, links for navigation, table semantics for tabular data.
7. Provide accessible names, visible focus, keyboard behavior, and correct disabled/loading states.
8. Use realistic and sufficiently varied content. Test long titles, missing values, large numbers, long tables, empty collections, and localization expansion.
9. Responsive behavior must be designed, not merely shrunk. Decide what reorders, collapses, scrolls, or becomes a drill-down.
10. Use image assets only when they add meaning. Respect intrinsic aspect ratio, cropping, alt text, licensing, and performance.
11. Keep motion purposeful and honor `prefers-reduced-motion`.
12. Avoid unnecessary dependencies and global CSS leakage.

## Figma-to-code specifics

- Map Figma components to actual code components when Code Connect or project mappings exist.
- Map variables to semantic tokens, not copied literal colors.
- Preserve Auto Layout logic through flex/grid relationships rather than absolute positioning wherever feasible.
- Treat measurements as evidence, but adapt to responsive constraints and content behavior.
- Note missing assets, detached component instances, ambiguous variants, and deviations.

## Done means

The implementation runs, important interactions work, responsive layouts have been inspected, key states exist, checks have been executed, and the result has been visually reviewed in a real browser. Report anything not verified.

## Exact-values checklist (P0 — check before calling it done)

- [ ] Type sizes only on anchors 12/14/16/20/24/32/48 (hero 57–72); body lh 1.5, headings 1.1–1.25 ls −0.02em; measure 45–90ch; nothing below 11px; left-aligned product UI.
- [ ] Spacing on 4px tokens (2–160); stack gaps 8/16/24; card padding 16–24; section 32–48; proximity encodes grouping (related 4–8, groups 16–24, sections 32+).
- [ ] Radius 4/6–12/16/24, product default 6; nested = outer − padding.
- [ ] Colour via semantic step jobs (1–2 bg, 3–5 component, 6–8 border, 9–10 solid, 11–12 text), zero raw hex in components; contrast 4.5:1 / 3:1 verified light AND dark.
- [ ] Dashboard: 1 primary KPI, 3–5 top row, KPI = value+delta+benchmark+trend, tabular right-aligned numbers, sticky header, >200 rows paginated/virtualised.
- [ ] Checkout: 7–8 fields target, total before payment fields, zero new fees at review, guest path, summary visible/accessible, CTA names step + amount.
- [ ] Hero: passes 5-second test, H1 clamp(2.5rem,5vw,4.5rem) lh 1.1 <10 words, subline 18–22, exactly 1 primary CTA + 1 real proof, no carousel/stock.
- [ ] Forms: label 12 above always visible, field 14/16px, correct type/autocomplete/inputmode, item margin 32, buttons margin-top 48, blur validation, error = icon+words+fix, input retained.
- [ ] Every component: 9 states specified or N/A-with-reason; hover never shifts layout; loading locks size; empty/loading/error exist for every data surface; two table-empties distinguished.
- [ ] Targets ≥44×44 touch (48 primary mobile); focus ring 2px + 2px offset always visible; keyboard-only walkthrough passes; colour never sole meaning carrier.
- [ ] One icon set; deliberate font pairing self-hosted/subset where licence allows; every asset licence-gated with source/licence/date recorded.
- [ ] Motion 100–300ms ⚠️ defaults, reduced-motion fallback on every animation; nothing autoplaying >5s without pause.
- [ ] Visual QA loop run: captured 390×844 + 1280×800 + states, axe 0 critical/serious, console 0 errors, Lighthouse a11y ≥95 / perf ≥85 / BP ≥90, ≥2 iterations with diffs, evidence pack attached. No evidence = not done.


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
