---
name: design-system
description: Inspect, create, extend, document, or audit a product design system, including semantic tokens, component APIs, variants, usage rules, accessibility contracts, and design/code synchronization.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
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

## Colour-step jobs (P0)

12-step semantic scale, same step = same job in light and dark (Radix model, MIT). Never raw hex in components.

| Step | Job | Step | Job |
|---|---|---|---|
| 1 | App background | 7 | Border / focus-ring base |
| 2 | Subtle background | 8 | Hover border |
| 3 | Component background | 9 | Solid (brand, primary button) |
| 4 | Component hover | 10 | Solid hover |
| 5 | Component active/selected | 11 | Low-contrast text |
| 6 | Subtle border/separator | 12 | High-contrast text |

Step 9 takes white text except sky/mint/lime/yellow/amber (dark text). Contrast floors: WCAG AA 4.5:1 text, 3:1 large/UI; APCA Lc 75 minimum body, 90 preferred. Dark mode: re-check polarity, never blind-invert. Reference neutrals: light product fg `#1f2328`, muted `#656d76`, border `#d0d7de`, dark canvas `#0d1117`; trust focus `#ffdd00`, error `#ca3535`, success `#0f7a52` — calibrate, don't copy blindly.

## Token values (P0 defaults)

- **Type anchors:** 12/14/16/20/24/32/48, hero 57–72; roles Display 57/64 −0.25 → Label S 11/16 +0.5 (floor); Body L 16/24, Body M 14/20, Title M 16/24 w600, Headline S 24/32 w600; dense admin body 13/20; trust body 19/25.
- **Spacing (4px base):** 2/4/8/12/16/24/32/40/48/64/80/96/160; stack 8/16/24; card 16–24; section 32–48; form item margin 32, buttons margin-top 48.
- **Radius:** 4/6–12/16/24/full; product default 6; nested = outer − padding (min 2).
- **Controls/density:** 14px body, 32px dense controls, 6px radius, borders over shadows (Primer); 8px spacing grid (Carbon); touch targets ≥44px override density on touch surfaces.
- **Motion ⚠️:** hover 100–150ms, small enter/exit 150–200ms, panel/modal 200–300ms, hero reveal ≤500ms, ease-out; reduced-motion = opacity/instant. ⚠️ unverified defaults pending Wave 2.

## Component state matrix (P0 law)

> No component is "designed" until all nine states are specified or N/A with reason. No screen is "done" until empty, loading, error exist.

States: default · hover · focus · active · disabled · loading · error · empty · success. Core set button/input/select/card/table/nav/modal/toast = 72 cells (51 required, 16 conditional, 5 N/A). Global grammar: hover = one surface/border step, no layout shift; focus = 2px ring + 2px offset, instant, never `outline:none` unreplaced; disabled readable (≥3:1 target) with reason nearby, never the only error message; loading preserves layout size exactly, label verb-ings ("Saving…"), blocks double-submit; error = border + icon + words (never colour alone), what + how to fix; empty = icon + one-line why + one primary action, never fake data; success = check + words stating what happened and what's next.

Key per-component rules: button one primary per view, verb label naming outcome ("Pay $24.00"), loading locks width + `aria-busy`; input persistent label above, helper slot reserved, blur validation, `aria-invalid` + `aria-describedby`, retain input; select native on mobile unless search truly needed, no-results state with clear action; card border-first, skeleton matches final geometry, one tab stop via stretched link; table numbers right + tabular, sticky header, skeleton rows, **two distinct empties** (no-data-yet vs no-filter-results), cached-data honesty label; nav current = weight + indicator + `aria-current`, bottom nav ≤5 with labels; modal focus trap, Esc rules, errors stay inside modal, return focus on close; toast never steals focus, error toast persists ≥8s, critical errors never toast-only.

Behaviour authority stack: React Aria (a11y/i18n depth) → Radix/Base UI (interaction contracts) → shadcn/ui (copy-in recipes) → Primer/Carbon (dense values). If a hand-rolled widget cannot meet its keyboard/focus/ARIA contract, use the primitive.

## Icon & asset gates (P0)

One icon set per product (Phosphor weight-as-emphasis / Lucide neutral / Heroicons small-size / Tabler coverage fallback / Material Symbols variable axes); sizes 16 inline, 20 nav, 24 primary; icon-only only universal actions + `aria-label` + tooltip. Licence gate before any asset ships: backbone MIT/ISC/Apache/OFL/CC0 = use with notices; Fontshare closed = no subset/convert/redistribute; unDraw = never ingest as corpus; stock clears copyright only, not people/brands; GSAP free ≠ open; Tailwind Plus = exclusion only; unknown licence = STOP. Record asset + source URL + licence + date checked. No record = no ship.


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
