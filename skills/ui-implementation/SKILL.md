---
name: ui-implementation
description: Implement polished, production-oriented user interfaces from a design brief, Figma frame, existing design system, or approved art direction while preserving architecture and accessibility.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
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
