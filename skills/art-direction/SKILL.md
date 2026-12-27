---
name: art-direction
description: Establish a distinctive, coherent, product-appropriate visual direction for a new interface or redesign, translating vague adjectives into observable design decisions and anti-references.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
---

# Art Direction

## Objective

Make a clear visual point of view before component styling begins.

## Inputs

Read `PRODUCT.md`, existing `DESIGN.md`, references, assets, current components, and platform constraints. If there is an established brand system, preserve it unless the task explicitly includes a rebrand.

## Direction worksheet

Define:

1. **Positioning:** what the product should feel like to its actual users and why.
2. **Personality axes:** e.g. restrained ↔ expressive, utilitarian ↔ editorial, dense ↔ spacious, warm ↔ technical. Choose deliberately.
3. **Composition:** grid, alignment, page width, column logic, section rhythm, density, and breakpoints.
4. **Typography:** display, heading, body, label, data/monospace roles; size scale, weight, line-height, tracking, line length, and numeral behavior.
5. **Color:** palette roles, semantic colors, contrast, accent frequency, dark/light mode behavior, and state colors.
6. **Surfaces:** when to use no container, divider, tinted surface, border, or elevation. Cards are not the default wrapper for every section.
7. **Shape:** radius scale and where each value is appropriate. Full pills are for pill-like controls, not every container.
8. **Imagery:** photography, illustration, diagrams, product screenshots, or none; source and crop logic.
9. **Iconography:** one coherent family, semantic meaning, optical sizing, and label policy.
10. **Motion:** purpose, duration/easing principles, reduced-motion behavior, and what must remain still.
11. **Responsive behavior:** what reflows, collapses, scrolls, hides, or changes priority.
12. **Anti-references:** explicitly rejected generic patterns and why.

## Anti-generic checks

- Does the direction depend on a gradient, glow, glass panel, rounded card, or huge hero to look “designed”?
- Is there a typographic point of view beyond the default system font?
- Does whitespace communicate grouping and hierarchy, or just make the page sparse?
- Does the design reflect the product's domain and user expertise?
- Is density intentional? Would a power user need to scroll excessively?
- Does the composition vary by task rather than repeating a universal card grid?
- Are accent colors meaningful and semantic?
- Does every decoration earn its place?

## Output

Write or update `DESIGN.md` using the project template. Define tokens only after the direction is accepted. Keep multiple concepts genuinely different; changing only the accent color is not a new direction.
