---
name: design-system
description: Inspect, create, extend, document, or audit a product design system, including semantic tokens, component APIs, variants, usage rules, accessibility contracts, and design/code synchronization.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
---

# Design-System Engineering

## Objective

Make the design system machine-readable, human-understandable, and hard to accidentally violate.

## 1. Inventory

Inspect design files, CSS variables, Tailwind config, component packages, Storybook, stylesheets, app screens, typography, icons, and existing token JSON. Identify source of truth and drift. Do not assume Figma is canonical if code is authoritative, or vice versa.

## 2. Token architecture

Use a layered model:
- **Primitive tokens:** raw values (palette, base spacing, typeface families).
- **Semantic tokens:** purpose (surface, text, border, action, status, focus, overlay).
- **Component tokens:** only where a component truly requires a stable specialized value.

Use the Design Tokens Community Group format where useful. Keep modes/themes explicit. Avoid duplicating values under multiple names without aliases. Do not infer token purpose from group names alone; set `$type` and descriptions appropriately.

## 3. Component contract

For each important component, document:
- purpose and when to use;
- when not to use;
- anatomy and slots;
- supported variants and size scale;
- props and allowed combinations;
- states (default, hover, focus-visible, pressed, selected, disabled, loading, invalid, success);
- responsive and content behavior;
- keyboard and screen-reader contract;
- content guidance;
- examples and anti-examples;
- related tokens and component dependencies.

## 4. Governance

- Reuse existing components; do not fork styles for one screen.
- Add variants only when the difference is semantically meaningful and repeated.
- Keep tokens semantic and theme-aware.
- Do not overload color alone to encode state; include text/icon/shape or other cues.
- Document deprecations and migrations.
- Treat generated Figma assets and code as proposals until checked against the canonical library.

## 5. Validation

- Validate token JSON shape and alias references.
- Check for raw values bypassing tokens in component styles.
- Compare Figma variables and code tokens where integration exists.
- Test components in Storybook or equivalent across states and viewport widths.
- Run accessibility and visual regression checks.

## 6. Figma/MCP optional integration

If available, use the official Figma MCP or another approved connector to inspect selected frames, variables, components, and code mappings. It provides context, not design judgment or guaranteed implementation. Respect current Figma plan, permissions, rate limits, and write-to-canvas limitations. Never write to shared libraries without approval.

## Output

Produce an inventory, gap analysis, token proposal, component contracts, migration impact, validation report, and explicit source-of-truth decision. Use `templates/tokens/tokens.example.json` as a starter, not as a universal visual theme.
