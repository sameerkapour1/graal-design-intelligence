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

Record, before proposing anything: canonical token source, compiler and pinned version, design-tool source, component library source, theme contexts in use (light/dark/brand/density), locales and text directions shipped, and every place a raw value bypasses tokens. Drift found in inventory is a finding, not something to silently normalise.

## 2. Token architecture — DTCG pipeline (Wave 2 P0)

### 2.1 Format law

GRAAL token files are DTCG Format Module 2025.10 `.tokens.json` — the first stable token interchange format (28 Oct 2025): `$value` / `$type` / `$description` / `$extensions` / `$deprecated`, `{group.token}` alias references, composite types [#1].

Honest status, stated wherever DTCG alignment is claimed: it is a W3C Community Group report, **not** a W3C Standard or Standards-Track document. Never market it as "the W3C standard" [#1]. The DTCG family is three modules — Format, Color (14 colour spaces), Resolver [#2].

```json
{
  "color": {
    "text": {
      "primary": {
        "$type": "color",
        "$value": "{color.neutral.900}",
        "$description": "Default body and heading text on surface.base. Not for text on solid brand fills — use color.text.on-solid."
      }
    }
  }
}
```

Naming law: token names must not contain `$ { } .` (reserved by the format) [#1]. At semantic tier and above, names describe job, not appearance (`text.muted`, never `text.grey-600`). Every semantic/component token carries `$description` stating its job **and where it must not be used**. Deprecated tokens use `$deprecated` with the replacement named; never delete a token other files may alias without a migration note.

### 2.2 Three tiers, always

| Tier | Contains | Examples | May alias | Forbidden |
|---|---|---|---|---|
| 1. Primitive | Raw values only, no usage meaning | `color.blue.500`, `space.4`, `radius.6` | Nothing (leaf values) | Usage words (`primary`, `danger`) in names |
| 2. Semantic | Job names; all light/dark/brand/density variation lives here | `color.text.primary`, `color.surface.raised`, `space.inset.card`, `color.border.focus` | Primitives (and other semantics sparingly) | Raw hex/px values; appearance names |
| 3. Component | Stable specialised values for one component | `button.primary.bg`, `input.border.focus`, `card.padding` | Semantics only | **Direct primitive references — a lint defect** |

Rules:
- Components in code consume semantic or component tokens, never primitives, never raw values. A raw hex/px in a component style is a defect, same class as a primitive leak.
- Create a component token only where a component truly requires a stable specialised value; otherwise consume the semantic token directly. Component-token sprawl is its own drift.
- Do not duplicate a value under multiple names without aliases. Do not infer token purpose from group names alone; set `$type` and `$description` explicitly.
- Keep modes/themes explicit (see resolver, §2.3); a theme is never a copied file with values hand-edited.

### 2.3 Theming = resolver, not duplication

One value per token per file; contexts (light/dark, brand, density) are `.resolver.json` sets + modifiers that combine at build time [#2]. GRAAL's theming architecture mirrors Figma variable modes so design-tool and repo stay in parity [#2][#5].

| Context axis | Resolver modifier | Example values | Lives at |
|---|---|---|---|
| Colour scheme | `scheme` | `light` / `dark` | Semantic tier |
| Brand | `brand` | `default` / client brands | Semantic tier |
| Density | `density` | `comfortable` / `compact` | Semantic spacing/control tokens |
| Direction | — (not a token axis) | `ltr` / `rtl` via logical properties (§6) | CSS, not tokens |

Checklist: every semantic token resolves in **every** shipped context combination (no missing dark value); adding a context = adding a set/modifier, never forking token files; CI builds all context combinations, not just default-light.

### 2.4 Compiler — Style Dictionary

Style Dictionary is the default build pipeline: DTCG in → CSS custom properties / JS / iOS / Android out [#3].

| Pipeline stage | Input | Output | Gate |
|---|---|---|---|
| Validate | `.tokens.json` + `.resolver.json` | Schema/alias report | Broken alias, reserved-char name, missing `$description` (semantic+) = fail |
| Resolve | Token sets + context modifiers | One resolved set per context combination | Every token resolves in every context |
| Compile | Resolved sets (Style Dictionary, pinned version) | CSS custom properties, JS/TS, iOS, Android | Pinned compiler; upgrade = deliberate PR with diff review |
| Agent sheet | Resolved sets (custom Style Dictionary format) | Flat table: token, value per context, job, forbidden uses | Regenerated every build; agents read this, not raw JSON |
| Round-trip test | Emitted CSS → re-import → diff vs tokens | Diff report | Any value drift = CI fail |

Version honesty, encoded not assumed: Style Dictionary v4+ speaks DTCG; v5's 2025.10 support is work-in-progress, resolver support is not built-in, and v5 needs Node 22+ [#3]. Therefore: **pin compiler versions, test token round-trip in CI** (tokens → CSS → re-import → diff), and never claim resolver support the pinned version does not have — if the pinned compiler lacks resolvers, implement context combination as an explicit pre-build step and say so.

The **agent-readable token sheet** is mandatory, not a nicety: a flat table (token | value per context | job | forbidden uses) emitted by a custom Style Dictionary format, so an AI agent mid-task reads values instead of doing raw-JSON archaeology [#3].

### 2.5 Tool bridges, with limits encoded

| Tool | Role | Encoded limit |
|---|---|---|
| Tokens Studio (MIT plugin) | Carries tokens Figma can't natively type (radius, spacing); syncs JSON to GitHub | Defaults to a legacy format — recipe mandates switching it to DTCG; themes/multi-file/branch features are paid [#4] |
| Figma Variables / modes | Alias and import/export DTCG JSON; mode parity with resolver | Import is limited (px only, supported types only); extra modes need a paid plan — encode Figma Free limits, never assume them away [#5] |
| Penpot (MPL-2.0) | Free/open design-tool backbone: native tokens, CSS Grid/Flex, self-hostable, MCP server | The fallback when Figma limits bite; check feature parity per project [#6] |

Treat generated Figma assets and code as proposals until checked against the canonical library. If available, use the official Figma MCP or another approved connector to inspect selected frames, variables, components, and code mappings. It provides context, not design judgment or guaranteed implementation. Respect current Figma plan, permissions, rate limits, and write-to-canvas limitations. Never write to shared libraries without approval.

## 3. Component contract

For each important component, document:
- purpose and when to use;
- when not to use;
- anatomy and slots;
- supported variants and size scale;
- props and allowed combinations;
- states (default, hover, focus-visible, pressed, selected, disabled, loading, invalid, success);
- responsive and content behavior (including container-query behaviour, §7);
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
- Deterministic anti-pattern linter runs in CI (Wave 2): physical CSS properties (§6), primitive-token leakage into components (§2.2), raw values bypassing tokens, sub-24px targets, missing component states. Detector + taste + evidence, not detector alone [#28].

## 5. Validation

- Validate token JSON shape and alias references.
- Check for raw values bypassing tokens in component styles.
- Compare Figma variables and code tokens where integration exists.
- Test components in Storybook or equivalent across states and viewport widths — and across container slot widths (§7).
- Run accessibility and visual regression checks.
- Token round-trip CI green; agent token sheet regenerated; DESIGN.md lint green (§8).

## 6. i18n / RTL — logical properties law (Wave 2 P0)

**GRAAL CSS law: logical properties only; physical properties are defects** [#11].

| Forbidden (flow content) | Required instead |
|---|---|
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `padding-left` / `padding-right` | `padding-inline-start` / `padding-inline-end` (or `padding-inline`) |
| `left:` / `right:` positioning | `inset-inline-start` / `inset-inline-end` |
| `text-align: left` / `right` | `text-align: start` / `end` |
| `border-left` | `border-inline-start` |
| `width`/`height` where axis-relative | `inline-size` / `block-size` |

Checklist:
- [ ] Document declares `lang` and `dir` (`dir=rtl` for RTL locales); language changes inside a page are marked; UTF-8 throughout [#11][#12].
- [ ] **Mirror only directional icons** (arrows, chevrons, progress direction, text-alignment glyphs). Never mirror: clocks, media playback controls, logos, charts' data direction, checkmarks, search icons. Ship an icon-mirroring table per icon set [#11].
- [ ] **Bidi discipline:** numbers, URLs, brand names and code inside RTL text are isolated (`<bdi>` / `unicode-bidi: isolate`) so mixed-direction content doesn't scramble [#11].
- [ ] No string concatenation for translated sentences (word order differs); no text baked into images; dates/numbers/currency via locale formatters with `<time datetime>` and BCP47 language tags [#12][#13].
- [ ] QA gate: every GRAAL-reviewed UI is screenshot-tested once in `dir=rtl` with a pseudo-locale (expanded strings +40%) before ship. Overflow under expansion is a defect, not a translation problem.

Physical properties survive only where direction genuinely does not apply (e.g. a chart's data axis, a physical shadow offset chosen deliberately) — each exception commented with its reason, or the linter (§4) flags it.

## 7. Container queries + fluid scales (Wave 2 P0)

**Component-responsive law: container queries for components, media queries for page and user preferences** [#14]. Size container queries are Baseline widely available (Chrome 105 / Firefox 110 / Safari 16, Feb 2023); style queries are newer (2026) and scroll-state queries Chromium-only — build on size queries, treat the rest as progressive enhancement [#14].

- A component adapts to its **slot**, not the viewport: the same card works in a 240px sidebar, 480px column and 720px hero slot, tested at exactly those widths; `@container (min-width: 24rem)` is the canonical card breakpoint exemplar [#15].
- `cqi` units size internals relative to the container; a container styles its **descendants only** — wrapper pattern required, a component cannot query itself [#14].
- Media queries keep their real jobs: page layout, `prefers-reduced-motion`, `prefers-color-scheme`, print, hover capability [#14].

```css
.card-slot { container-type: inline-size; }        /* wrapper owns the container */
@container (min-width: 24rem) {                     /* card adapts to slot */
  .card { grid-template-columns: 12rem 1fr; padding-inline: var(--space-inset-card); }
}
```

| Slot test | Width | Must hold |
|---|---|---|
| Sidebar slot | 240px | No overflow, primary action reachable, title truncates/wraps by rule |
| Column slot | 480px | Canonical `@container (min-width: 24rem)` layout engaged correctly |
| Hero slot | 720px | No stretched-media or line-length blowout; max measures respected |

**Fluid tokens (Utopia method).** Type and space scales interpolate between two modular scales (320px → 1500px viewports) via `clamp()` slope/intercept math; ratios 1.2 / 1.25 / 1.333 by surface density; space uses one-up pairs [#16]. Guardrails: fluid max ≤ 2.5× min so 200–400% zoom reflow (WCAG 1.4.10) still works; never assume 1rem = 16px; QA matrix includes intermediate widths and 400% zoom, not just phone/desktop endpoints [#16][#17]. Fluid values are tokens (§2) — a hand-written `clamp()` in a component is a raw-value defect.

## 8. DESIGN.md export (Wave 2 P0)

DESIGN.md (Google Labs, Apache-2.0 spec + lint CLI) is YAML tokens + prose rationale in 10 sections, alpha spec, with DTCG export [#24]. The opening: **99 of 134 community DESIGN.md files failed lint** — the format is wanted, quality is scarce [#24].

**GRAAL export target:** every GRAAL-assisted project emits a valid `DESIGN.md` — tokens normative (machine-checked), prose as context (why, when, anti-patterns), passing the official lint CLI in CI [#24].

Law: *tokens are normative, prose is context* — when they disagree, tokens win and the prose is the bug. Because the spec is alpha, pin the CLI version and treat DESIGN.md as an export surface, never the internal source of truth (DTCG tokens are) [#24].

Checklist:
- [ ] `DESIGN.md` generated from the token source, not hand-maintained in parallel.
- [ ] Official lint CLI pinned and green in CI; a lint failure blocks merge like a failing test.
- [ ] Prose sections carry why / when / anti-patterns per token group and component; no value appears only in prose.
- [ ] On spec/CLI upgrade: regenerate, diff, review — alpha spec changes are expected, silent drift is not.

## 9. Agent access — skills packaging + MCP (Wave 2)

GRAAL skills comply with the Agent Skills open standard (AAIF stewardship, 40+ tools): `SKILL.md` folder spec, `name` ≤64 chars, `description` ≤1024 chars, optional `scripts/ references/ assets/`, progressive disclosure [#26]. Compliance is validated, not asserted — run the standard's validator in CI. Curation doctrine: **install few, don't bulk-install**; every skill safety-scanned and evaluated with a live demo before adoption; lists are discovery, not endorsement; every entry's licence checked individually [#30][#31][#32].

MCP is how agents reach design systems mid-task; Figma, Storybook and shadcn already ship servers [#25]. GRAAL's MCP spec exposes exactly what an agent needs while building: **components, props, variants, tokens, rules** — lookup by job ("primary button, destructive, loading state") returning values + usage law + anti-patterns [#25]. Read-only by default; no silent writes to a user's design files. Storybook (MIT) is the executable state matrix — every component state is a story, with a11y/interaction addons and an agent-readable manifest; its weight/config cost is the known price [#18].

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

## Ship-gate checklist (Wave 2 core systems)

- [ ] Tokens: DTCG 2025.10, three-tier, no primitive leakage into components, resolver theming, compiler pinned, round-trip CI green [#1][#2][#3]
- [ ] i18n: logical properties only, `lang`/`dir` declared, mirroring table applied, RTL + pseudo-locale (+40%) screenshot pass [#11][#12]
- [ ] Responsive: container queries for components (240/480/720 slot test), fluid `clamp()` tokens max ≤2.5× min, 400% zoom reflow pass [#14][#15][#16][#17]
- [ ] Export: valid lint-passing `DESIGN.md` emitted; tokens normative over prose [#24]
- [ ] Packaging: Agent Skills validator green, MCP lookup (components/props/tokens/rules) available read-only [#25][#26]
- [ ] Anti-pattern linter run (deterministic rules) + visual-QA evidence pack attached [#28]

> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
>
> **Wave 2 payload source:** Data Collect Wave 2 distillation — `research/data-collect/wave2/distilled/` (core-systems-recipe.md), from the 32-source atlas `research/data-collect/wave2/04-core-systems.md`, verified live 2026-12-28. Bracketed numbers [#n] are atlas entry numbers in that file. Paid tools are landscape knowledge, never GRAAL backbone.
