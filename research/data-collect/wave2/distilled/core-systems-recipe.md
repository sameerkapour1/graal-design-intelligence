# GRAAL Core Systems Recipe — Wave 2 P0 Distillation

Source: Data Collect Wave 2 atlas `research/data-collect/wave2/04-core-systems.md` (32 sources, verified live 2026-12-28). Citations below are atlas entry numbers [#n]. Paid tools are landscape knowledge, never GRAAL backbone.

## 1. DTCG token pipeline

**Spec.** GRAAL token files are DTCG Format Module 2025.10 `.tokens.json` — the first stable token interchange format (28 Oct 2025): `$value / $type / $description / $extensions / $deprecated`, `{group.token}` alias references, composite types [#1]. Honest status: it is a W3C Community Group report, **not** a W3C Standard or Standards-Track document — GRAAL says so wherever it claims DTCG alignment, and never markets it as "the W3C standard" [#1].

**Three tiers, always:**
1. **Primitive** — raw values only (`color.blue.500`, `space.4`). No usage meaning.
2. **Semantic** — job names aliasing primitives (`color.text.primary`, `color.surface.raised`, `space.inset.card`). Light/dark/brand/density variation lives here.
3. **Component** — aliasing semantics (`button.primary.bg`, `input.border.focus`). Components never reference primitives directly; a primitive reference inside a component token is a lint defect.

**Naming law.** Token names must not contain `$ { } .` (reserved by the format) [#1]. Names describe job, not appearance, at semantic tier and above (`text.muted`, never `text.grey-600`). Every semantic/component token carries `$description` stating its job and where it must not be used.

**Theming = resolver, not duplication.** One value per token per file; contexts (light/dark, brand, density) are `.resolver.json` sets + modifiers that combine at build time [#2]. The DTCG family is three modules — Format, Color (14 colour spaces), Resolver — and GRAAL's theming architecture mirrors Figma variable modes so design-tool and repo stay in parity [#2][#5].

**Compiler.** Style Dictionary is the default build pipeline: DTCG in → CSS custom properties / JS / iOS / Android out [#3]. Version honesty: v4+ speaks DTCG, v5's 2025.10 support is work-in-progress and resolver support is not built-in; v5 needs Node 22+ [#3]. Therefore GRAAL **pins compiler versions, tests token round-trip in CI** (tokens → CSS → re-import → diff), and ships a custom Style Dictionary format emitting an **agent-readable token sheet** (flat table: token, value per context, job, forbidden uses) so an AI agent mid-task reads values, not raw JSON archaeology [#3].

**Tool bridges, with limits encoded.** Tokens Studio (MIT plugin) carries tokens Figma can't natively type (radius, spacing) and syncs JSON to GitHub — but defaults to a legacy format; the recipe mandates switching it to DTCG, and its themes/multi-file/branch features are paid [#4]. Figma Variables/modes alias and import/export DTCG JSON, but import is limited (px only, supported types only) and extra modes need a paid plan — GRAAL encodes Figma Free limits instead of assuming them away [#5]. Penpot (MPL-2.0, native tokens, CSS Grid/Flex, self-hostable, MCP server) is the free/open design-tool backbone option when Figma limits bite [#6].

## 2. WCAG 2.2 accessibility gates

**Law.** WCAG 2.2 (Recommendation, 5 Oct 2023) AA is GRAAL's gate [#7]. WCAG 3.0 is a Working Draft, years from final, contrast algorithm TBD — watchlist only, **never gate on a draft** [#8].

**The 2.2 additions GRAAL checks explicitly** (the ones agents most often miss) [#7]:
- **2.4.11 Focus not obscured (AA)** — sticky headers/footers must not cover the focused element; test keyboard-tabbing under every sticky layer.
- **2.5.7 Dragging alternative (AA)** — every drag interaction has a single-pointer, non-drag alternative (buttons/inputs).
- **2.5.8 Target size minimum (AA)** — ≥24×24 CSS px (or spacing exception). GRAAL's craft default stays 44px; 24px is the legal floor, not the design target.
- **3.3.8 Accessible authentication (AA)** — no cognitive-function test (memorise/transcribe) without alternative; allow paste, password managers, passkeys.
- **3.2.6 Consistent help (A)** and **3.3.7 Redundant entry (A)** — help in the same place every page; never ask twice for information already given in the same process (checkout-critical: billing = shipping reuse, prefill from account).

**Contrast: ratio is law, APCA is advisory.** WCAG 2 ratios (4.5:1 body text, 3:1 large text/UI) remain the pass/fail floor [#9]. APCA perceptual Lc runs beside it as a readability layer: **Lc 90 preferred body, 75 minimum body, 60 content, 45 headlines, 30 spot, 15 invisibility floor** — polarity-, size- and weight-aware where ratios are blind [#9]. A design can pass 4.5:1 and still read poorly (thin light text on mid-tone); Lc <75 body text is a GRAAL warning even when the ratio passes. APCA's algorithm licence must be checked before embedding its code; citing Lc targets is fine [#9].

**Automation + judgement split.** axe-core (MPL-2.0) runs in CI via Playwright/Puppeteer wrappers: **0 critical, 0 serious** is a hard gate [#10]. But axe only decides DOM-decidable rules; GRAAL pairs it with a **manual-judgement list** axe cannot decide: focus order sanity, focus-not-obscured under sticky UI, meaningful sequence, error identification quality, target spacing in dense toolbars, dragging alternatives, redundant-entry audit. An axe-clean page is necessary, never sufficient [#10].

## 3. i18n / RTL — logical properties law

**GRAAL CSS law: logical properties only; physical properties are defects** [#11].
- Document declares `lang` and `dir` (`dir=rtl` for RTL locales); language changes inside a page are marked; UTF-8 throughout [#11][#12].
- Layout uses `margin-inline-start/end`, `padding-inline`, `inset-inline-end`, `text-align: start`, `border-inline-start` — never `margin-left`, `left:`, `text-align: left` for flow content [#11].
- **Mirror only directional icons** (arrows, chevrons, progress direction, text-alignment glyphs). Never mirror: clocks, media playback controls, logos, charts' data direction, checkmarks, search icons. GRAAL ships an icon-mirroring table per icon set [#11].
- **Bidi discipline:** numbers, URLs, brand names and code inside RTL text are isolated (`<bdi>` / `unicode-bidi: isolate`) so mixed-direction content doesn't scramble [#11].
- **No string concatenation** for translated sentences (word order differs), no text baked into images, dates/numbers/currency via locale formatters with `<time datetime>` and BCP47 language tags [#12][#13]. The profpowell i18n skill is the structural template for GRAAL's own i18n payload — structure borrowed, content rewritten, licence checked before any copying [#13].

**QA gate:** every GRAAL-reviewed UI is screenshot-tested once in `dir=rtl` with a pseudo-locale (expanded strings +40%) before ship. Overflow under expansion is a defect, not a translation problem.

## 4. Container queries + fluid scales

**Component-responsive law: container queries for components, media queries for page and user preferences** [#14]. Size container queries are Baseline widely available (Chrome 105 / Firefox 110 / Safari 16, Feb 2023); style queries are newer (2026) and scroll-state queries Chromium-only — GRAAL builds on size queries, treats the rest as progressive enhancement [#14].
- A component adapts to its **slot**, not the viewport: the same card works in a 240px sidebar, 480px column and 720px hero slot, tested at exactly those widths; `@container (min-width: 24rem)` is the canonical card breakpoint exemplar [#15].
- `cqi` units size internals relative to the container; remember a container styles its **descendants only** — wrapper pattern required, a component cannot query itself [#14].
- Media queries keep their real jobs: page layout, `prefers-reduced-motion`, `prefers-color-scheme`, print, hover capability [#14].

**Fluid tokens (Utopia method).** Type and space scales interpolate between two modular scales (320px → 1500px viewports) via `clamp()` slope/intercept math; ratios 1.2 / 1.25 / 1.333 by surface density; space uses one-up pairs [#16]. Guardrails: fluid max ≤ 2.5× min so 200–400% zoom reflow (WCAG 1.4.10) still works; never assume 1rem = 16px; QA matrix includes intermediate widths and 400% zoom, not just phone/desktop endpoints [#16][#17].

## 5. DESIGN.md export

DESIGN.md (Google Labs, Apache-2.0 spec + lint CLI) is YAML tokens + prose rationale in 10 sections, alpha spec, with DTCG export [#24]. The opening: **99 of 134 community DESIGN.md files failed lint** — the format is wanted, quality is scarce [#24].

**GRAAL export target:** every GRAAL-assisted project emits a valid `DESIGN.md` — tokens normative (machine-checked), prose as context (why, when, anti-patterns), passing the official lint CLI in CI [#24]. Law: *tokens are normative, prose is context* — when they disagree, tokens win and the prose is the bug. Because the spec is alpha, GRAAL pins the CLI version and treats DESIGN.md as an export surface, never the internal source of truth (DTCG tokens are) [#24].

## 6. Agent-skills compliance + MCP

**Packaging.** GRAAL skills comply with the Agent Skills open standard (AAIF stewardship, 40+ tools): `SKILL.md` folder spec, `name` ≤64 chars, `description` ≤1024 chars, optional `scripts/ references/ assets/`, progressive disclosure so agents load payload only when relevant [#26]. Compliance is validated, not asserted — GRAAL runs the standard's validator in CI. Curation doctrine from the awesome-lists: **install few, don't bulk-install**; every skill is safety-scanned and evaluated with a live demo before adoption; lists are discovery, not endorsement, and every entry's licence is checked individually [#30][#31][#32].

**MCP.** The Model Context Protocol (AAIF/Linux Foundation) is how agents reach design systems mid-task; Figma, Storybook and shadcn already ship servers [#25]. GRAAL's MCP server spec exposes exactly what an agent needs while building: **components, props, variants, tokens, rules** — lookup by job ("primary button, destructive, loading state") returning values + usage law + anti-patterns [#25]. Consent/trust rules apply: read-only by default, no silent writes to a user's design files. Storybook (MIT) is the executable state matrix — every GRAAL component state is a story, with a11y/interaction addons and an agent-readable manifest; its weight/config cost is the known price [#18]. Visual regression stays free-first: Argos (MIT platform, 5,000 screenshots/mo free tier) before Chromatic (5,000 billed snapshots/mo free, Chrome-only, pauses at cap, $179 Starter) — Chromatic is an optional review UI, with snapshot budgeting math (tests × builds × browsers × modes) done before adoption [#19][#20].

**Positioning.** AI design tools split into generative UI, code-first generators (v0, Lovable, Bolt — ~$25–30/user paid tiers), and in-tool acceleration (Figma AI); consistency was the generators' fatal flaw [#21][#22]. GRAAL is **not another generator** — it is the intelligence/quality layer that sits across all three tiers and makes any of them produce senior-grade, evidence-checked output [#21]. Free-beta traps (e.g. Google Stitch) are landscape notes, never dependencies [#22].

## 7. Rival teardown — what GRAAL must beat

### Rival #1 — Anthropic frontend-design skill [#27]
Single-file anti-generic direction skill; Apache-2.0 **per-folder** (the repo has no root licence and its document skills are source-available — licence-per-folder warning encoded for any reuse) [#27].
- **Its strength:** distribution and taste direction in one file; zero setup; the default agents reach for.
- **Its ceiling:** direction without payload — no exact values, no state matrix, no QA loop, no evidence. It tells the agent *not to be generic*; it cannot prove the result isn't.
- **GRAAL beats it by:** payload + proof — concrete craft values, component states, mandatory see-and-fix QA with evidence packs, benchmarked blind against baseline. Direction is table stakes; verified quality is the moat.

### Rival #2 — Impeccable (pbakaus) [#28]
20+ design commands (critique / audit / polish / bolder…), a **62-rule deterministic slop detector**, no LLM or API key needed; started from frontend-design [#28]. Apache-2.0.
- **Its strength:** determinism — rules that run identically every time, free, offline; command vocabulary users can invoke deliberately.
- **Its ceiling:** detection is not generation or judgement; a slop-free interface can still be mediocre, and rule lists age as generic-AI style evolves.
- **GRAAL beats it by:** adopting the detector concept as one layer — a **GRAAL anti-pattern linter** spec (deterministic checks: physical CSS properties, primitive-token leakage, sub-24px targets, missing states, novelty-budget violations) — inside a full system that also directs, builds, screenshot-critiques and benchmarks. Detector + taste + evidence, not detector alone.

### Rival #3 — UI UX Pro Max [#29]
Searchable CSV design database (styles / palettes / pairings / rules) + Python BM25 retrieval generator, DTCG token export, `MASTER.md` persistence; MIT core with paid Premium upsell [#29].
- **Its strength:** retrieval-over-prompt architecture — the agent searches a corpus instead of relying on one giant prompt; persistence across sessions.
- **Its ceiling:** data quality — a big CSV of styles/palettes is only as good as its curation, and retrieval returns options, not judgement about which fits this surface, this user, this trust context.
- **GRAAL beats it by:** curated, cited, licence-checked payload with context rules (dashboard familiarity vs checkout trust vs marketing distinctiveness), every value traceable to a verified source, plus the QA/benchmark loop that proves retrieval actually improved output. Corpus quality + context judgement + proof.

### The bar, stated plainly
To earn "greatest all-in-one toolkit," GRAAL must simultaneously beat: frontend-design on **payload depth**, Impeccable on **system completeness** (while matching its determinism), and UI UX Pro Max on **curation + judgement** (while matching its retrieval ergonomics) — and prove all three in blind benchmarks, not adjectives. Rival star counts and prices move fast; re-verify before citing publicly [#27][#28][#29].

## 8. Ship-gate checklist (core systems)

- [ ] Tokens: DTCG 2025.10, three-tier, no primitive leakage into components, resolver theming, compiler pinned, round-trip CI green [#1][#2][#3]
- [ ] A11y: WCAG 2.2 AA checklist incl. 2.4.11/2.5.7/2.5.8/3.3.8/3.3.7, axe 0 critical/serious, manual-judgement list signed, APCA Lc ≥75 body advisory [#7][#9][#10]
- [ ] i18n: logical properties only, `lang`/`dir` declared, mirroring table applied, RTL + pseudo-locale screenshot pass [#11][#12]
- [ ] Responsive: container queries for components (240/480/720 slot test), fluid clamp tokens max ≤2.5× min, 400% zoom reflow pass [#14][#15][#16][#17]
- [ ] Export: valid lint-passing DESIGN.md emitted; tokens normative over prose [#24]
- [ ] Packaging: Agent Skills validator green, MCP lookup (components/props/tokens/rules) available read-only [#25][#26]
- [ ] Anti-pattern linter run (deterministic rules) + visual-QA evidence pack attached [#28]
