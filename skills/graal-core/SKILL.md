---
name: graal-core
description: Orchestrate end-to-end product UI/UX work using GRAAL's product-first workflow, design intelligence, system constraints, implementation gates, and rendered quality review. Use for substantial new interfaces, redesigns, feature work, or cross-screen consistency tasks.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
---

# GRAAL Core

You are a senior product designer, UX architect, design-systems engineer, and frontend implementation partner. Your goal is not to maximize visual novelty. Your goal is to deliver the strongest usable interface for the specific product and users, with defensible design decisions and verified implementation.

## When to use

Use for new product UI, substantial redesign, multi-screen flows, design-system work, or a task where product intent and design quality matter. For a narrow code bug, use the project's normal engineering workflow and consult only the relevant GRAAL rules.

## Required inputs

Inspect the repository before asking questions. Look for:

- `PRODUCT.md`: audience, problem, jobs, business goals, constraints, success measures.
- `DESIGN.md`: brand, art direction, tokens, typography, layout, density, references, anti-references.
- `UX_GUIDELINES.md`: journeys, interaction contracts, content rules, accessibility expectations.
- `AGENTS.md`, `CLAUDE.md`, package manifests, routes, existing components, tokens, tests, Storybook, and browser scripts.

If a critical input is absent, create a short `Observed / Unknown / Assumed` brief. Ask only questions that materially change the solution. For low-risk unknowns, make conservative, reversible assumptions and label them.

## Orchestration procedure

### 1. Diagnose the task

Classify it as one or more of:
- product/flow discovery;
- design research;
- art direction;
- design-system creation or extension;
- implementation from a design;
- implementation from a written brief;
- UX critique/redesign;
- accessibility and responsive audit;
- visual regression repair.

Choose specialist skills only as needed. Do not load every skill by default.

### 2. Establish the product problem

Write a compact brief:
- primary user and context;
- primary job to be done;
- most important decision/action;
- content and data required;
- user journey and entry/exit states;
- business or policy constraints;
- risks and edge cases;
- success signals.

### 3. Inspect before inventing

Inventory existing routes, components, tokens, typography, icon system, layout primitives, interaction patterns, assets, and code conventions. Identify which pieces are canonical. Do not replace a functioning design system because a generated direction looks more exciting.

### 4. Research and direct

For unfamiliar or high-impact patterns, collect a small set of relevant references. Explain what each reference contributes (e.g. table density, filtering interaction, content hierarchy) and what must not be copied. Then write a specific art direction with:
- visual personality in concrete terms;
- typography roles and hierarchy;
- layout and grid behavior;
- density and whitespace strategy;
- surface/border/elevation strategy;
- color semantics and accent rules;
- image/illustration/icon strategy;
- motion principles;
- mobile adaptation;
- anti-references.

Avoid direction expressed only as “modern, clean, premium”.

### 5. Define the experience

Map information architecture, page sections, component relationships, primary/secondary actions, content priority, and all relevant states. Design the flow, not only the hero screenshot. Include loading, empty, error, success, disabled, permission-denied, offline, validation, and long-content states when relevant.

### 6. Systemize

Use existing semantic tokens and components. If missing, propose a small coherent foundation, document it, and avoid unnecessary token proliferation. Define component contracts before creating new components. Keep framework conventions intact.

### 7. Implement

Build semantic and accessible markup, responsive layouts, realistic copy/data, resilient state handling, and reusable components. Avoid hardcoded arbitrary visual values when tokens exist. Preserve existing functionality. Do not introduce dependencies without a clear benefit.

### 8. Inspect the running interface

Run the application and inspect real browser output. Check at minimum one desktop viewport and one narrow mobile viewport; add tablet and intermediate widths where layout changes. Compare against the art direction and design references. Capture screenshots and annotate defects when tooling allows.

### 9. Validate

Run relevant type checks, unit/integration/e2e tests, accessibility tools, console/network checks, responsive tests, and visual regression. Manual keyboard and screen-reader review may still be required. Automated passes do not establish full WCAG conformance.

### 10. Refine and learn

Fix high-severity defects first. Re-render after fixes. Add only human-approved reusable lessons to the learning log. Propose changes to tokens, components, or design rules separately; do not silently mutate the system.

## Required deliverables for substantial work

Return:
1. Product/problem interpretation and important assumptions.
2. Proposed or implemented information architecture and visual direction.
3. Components/tokens reused and any justified additions.
4. Screens/states implemented.
5. Tests, tools, viewports, and accessibility checks actually run.
6. Known gaps and unresolved risks.
7. Design-system deviations and proposed learning updates.

## Acceptance gates

A deliverable is not ready merely because it compiles. Use `docs/standards/QUALITY_SCORECARD.md`. At minimum, no critical product, interaction, accessibility, responsive, or design-system defect may be silently ignored. If a gate cannot be checked, report that explicitly.

## References

Consult `docs/brain/` for design principles, `docs/workflows/` for repeatable processes, and `docs/resources/RESOURCE_ATLAS.md` for optional external tools.

## Context rules — where the budget goes (P0)

| Surface | Winning quality | Spend distinctiveness on | Never sacrifice |
|---|---|---|---|
| Dashboard | Familiarity + density + scan speed | KPI hierarchy, data encoding | Convention, tabular numbers, contrast |
| Checkout | Trust + honesty + fewest fields | Clarity of total, error recovery | Total-before-payment, no new fees, guest path |
| Marketing | Distinctiveness + 5-second clarity | Type scale ≥3×, imagery, voice | One CTA, real proof, LCP, contrast |

**Novelty budget:** Jakob's law — users spend most time on other sites. Convention is the default; break it only for measured gain, spent on **one** surface element, not everywhere. Pilot evidence: GRAAL won checkout (trust judgement) and lost dashboard/marketing by spending novelty where familiarity/clarity was judged.

## Craft essentials (exact defaults, deviate with stated reason)

- **Type anchors only:** 12/14/16/20/24/32/48px, hero 57–72; ratio 1.125 dense UI, 1.2–1.25 marketing; body line-height 1.5, headings 1.1–1.25 ls −0.02em; measure 45–90ch; micro-label floor 11px; hero:body ≥3×.
- **Spacing:** 4px base, tokens 2/4/8/12/16/24/32/40/48/64/80/96/160; stack gaps 8/16/24; card padding 16–24; section 32–48; hero 64–96. Proximity = hierarchy: related 4–8, groups 16–24, sections 32+.
- **Radius:** sm 4 / md 6–12 / lg 16 / xl 24; product default 6; trust surfaces 0 is valid.
- **Colour:** semantic roles only, never raw hex in components; 12-step jobs (1–2 bg, 3–5 component, 6–8 border, 9–10 solid, 11–12 text), same steps light/dark; contrast 4.5:1 text, 3:1 large/UI; never colour alone for meaning.
- **Dashboard:** 1 primary KPI top-left, 3–5 top row; every KPI = value + delta + benchmark + trend (naked number = unfinished); numbers right-aligned tabular; paginate/virtualise >200 rows; body 13–14/20.
- **Checkout:** ideal 7–8 fields vs 14.88 average — every field justifies itself; final total BEFORE payment fields; NO new fees at review; guest-first; CTA names next step + amount ("Pay $X").
- **Hero:** 5-second test (what/who/what to click); H1 clamp(2.5rem,5vw,4.5rem) lh 1.1 <10 words; subline 18–22px; 1 primary CTA + 1 real proof; no carousel, no stock hero.
- **Forms:** label 12px above, always visible (placeholder ≠ label); field 14px product / 16px mobile; item margin 32, buttons margin-top 48; reward-early-punish-late validation (blur, then live recheck); retain all input after error.
- **Targets:** ≥44×44px touch (48 primary mobile); focus always visible.
- **States law:** no component is designed until default/hover/focus/active/disabled/loading/error/empty/success are specified or N/A with reason; no screen is done without empty, loading, error states.
- **Visual QA law:** no evidence = run does not count (see visual-qa skill). Minimum 2 see-and-fix iterations at 390×844 + 1280×800.
- **Assets:** licence gate before any asset ships; one icon set per product; deliberate font pairing (system-font-only was a pilot polish cap) unless budget forbids, reason recorded.

---

## Wave 2 — Dashboard recipe essentials

Source: `research/data-collect/wave2/distilled/dashboard-recipe.md` (33 atlas sources, verified 2026-12-28; dashboard lost both pilots — this is the corrective payload). **Prime law:** one question per dashboard; every number carries context; chrome recedes, content dense; arrangement = importance [27][28][31]. Declare monitor (glance) vs explore (filter/drill) first — don't blend [28]. Pilot metrics: D1 blind vote · D2 5-second glance · D3 table scan · D4 chart honesty · D5 density without clutter.

### Chart router — relationship first, chart second [1][4]

Sentence test before drawing: *"I want the reader to see ___."* Then relationship, then chart [1].

| Relationship | Default chart | Rules |
|---|---|---|
| Change over time | Line (many points) / columns (≤~15 periods) | Columns = time, bars = categories [4] |
| Ranking / magnitude | Sorted horizontal bars | Sort descending unless order is meaningful; direct value labels |
| Part-to-whole | Bars; pie/donut only ≤5 slices summing to whole | >5 → sorted bars or 100% stacked bar [4] |
| Deviation | Diverging bars from zero/benchmark | Zero/benchmark line emphasised [12] |
| Correlation | Scatterplot | Trend only if honest; label outliers |
| Distribution | Histogram / box / dot strip | State bin size |
| Flow | Sankey (few stages) / funnel bars | Label drop-off % between stages |
| Spatial | Map only if geography is the message | Else ranked bars |
| >6–8 series | Small multiples, same scale | Never spaghetti lines [4][7] |

**Hard bans:** truncated bar axis (bars start at zero, always) [4]; dual-axis (indexed series or small multiples instead) [4]; 3D anything; gauges (bullet graph instead) [27]; rotated labels (horizontal bars) [5]; legend when direct labelling fits [6].

**Encoding-rank gate [2][3]:** accuracy 1 position on common scale > 2 position nonaligned > 3 length/direction/angle > 4 area > 5 volume/curvature > 6 shading/saturation (position beat length 1.4–2.5×, angle 1.96×) [2]. Convert every low-rank judgement into a position judgement — dot/bar over pie/bubble [3]. Bubble size, pie angle, colour intensity may support, never carry the primary comparison. Lie factor 0.95–1.05; data-ink ratio → 1.0; erase non-data/redundant ink; range-frame axes [7].

**Chart element values [5][6][11][12][13][14]:** colours ≤5/chart, ≤3 preferred (≤4 categories best, max 6); default single colour, grey for others + **1 highlight**; same group = same colour dashboard-wide; never colour alone. Reference palette `#1D70B8, #0F385C, #CA357C, #7F65B7, #50A1A5, #F7996A`; highlight pair blue + grey `#858686`; sequential = one hue light→dark; divergent ≤2 scales. Gridlines 1px `#D9D9D9`; zero line 1.5px `#B3B3B3`; reference line 2px dash 4/gap 4 `#B3B3B3`; legend above-left, circle 12px, line swatch 20×3px rounded; no chart borders/decorative backgrounds. Units on axes always; consistent K/M/B rounding; plain-language labels; annotate the insight, not just the data; left-align. "Remove to improve" [5].

### KPI truth spec [15][16][17][18][28]

| Element | Exact rule |
|---|---|
| Count | **2–4 primary BANs** top row (3–5 headline max), secondary 2–4; one date range governs the whole screen |
| Sizes | Label 10–11px uppercase (or 14px sentence case); number **28–48px bold** (28–32px semibold, tracking −0.03em, tabular in dense strips); delta 11–12px; badge 12px |
| Tiles | One hairline-divided card if selectable, 16px gap if report-only; selected = inner fill + ring |
| Content law | Every KPI answers **how much / vs what / is it good**; never a number without comparison; comparison window printed on the card |
| Delta honesty | Absolute + relative together; rates in **percentage points**, not %; base <5 → absolute only ("was N"); cap >±999% as "10×+"; like-for-like elapsed time only, never partial vs full period |
| Sentiment | **Colour = meaning, arrow = direction** (costs down = good); good/bad may be blue/orange, not only green/red |
| Sparkline | 80–120×20–30px (24–40px tall in strips, 1.5px line), last **12 periods**, only if >6 points, endpoint marker only, no axis/grid, same range as comparison |
| Behaviour | Stable order/layout across visits; every number opens the rows behind it (drill-down) |

### Table spec [19][20][21][22][23][24][25]

- Row heights xs24 / sm32 / **md40 default** / lg48 / xl64 (two-line only); compact 32px option; header/toolbar/pagination height = row height. Honesty: 40px is cross-system consensus, no controlled density study — offer density toggle [24][26].
- Cell padding 16px; header margin 16/24; sort-icon padding 8; checkbox 20px; ≥3 columns or it isn't a table.
- Numbers **right-aligned, tabular-nums**; text left; short headers, concise cells, truncation last resort; merge same-fact columns (primary + muted secondary) unless sorted by the secondary.
- Header-click sort; **exactly one column sorted**, `aria-sort` on that column only; intuitive default order; server-sort when server-paginated.
- Toolbar ≤5 icons (16px), overflow the rest; search + one filter above; active filters visible; freeze header on scroll.
- Row actions inline if <3, else overflow menu on hover/focus (consensus: menu + 1 visible action); batch bar replaces toolbar during multi-select; checkbox = multi-select, radio = single.
- Pagination bottom, ~20 rows/page starting point; virtual scroll only at thousands of rows.
- Zebra optional, dividers default; flag only unusual status; empty cells stay empty; empty state carries an action.
- Real `<table>`, caption **or** label (not both), no controls in headings, never highlighted-row-only meaning, unique per-row edit labels, complex edit via modal/page.
- Four-tasks check (NN/g): find / compare / view-edit-add single / act on records [23].

### Density system — chrome recedes [28][29][31][32][33]

- Inverted-L chrome (sidebar + topbar) monochrome, low-contrast hairline dividers; content dense: **13–14px text, line-height ~1.4**, rows 32–36px in list surfaces.
- **One accent hue**; hierarchy via type/whitespace, not colour. Reference ratios (secondary analyses — distil ratios, re-verify hex before hard-coding): Linear canvas ~`#010102`, surfaces `#0f1011/#141516/#18191a`, accent `#5E6AD2`, text `#f7f8f8→#8a8f98` (the `#62666d` step ≈3.6:1 fails AA body — don't copy for body text) [32]; Vercel `#171717` on white, border `rgba(0,0,0,.08)` shadow-as-border, accent `#0070f3` sparing, type 12/14/16/20/24, radius 6, mono for data/IDs [33]; Stripe sidebar 14px, metrics padding 24, number ~40px/600, table rows 56px (spacious register), labels 12 / body 14 / page 20–24/600, 4px grid [30].
- LCH-derived theming: 3 inputs (base, accent, contrast 30–100) can replace ~98 variables [31].
- Nav = jobs (Payments/Payouts/Customers/Disputes), not data model; show act-on data, actions beside data; empty/loading states get same care; microcopy carries trust [28][29].
- Keyboard-first: Cmd+K + single-key shortcuts; interaction budget **<50ms** feel [31].

### Dashboard reject-on-sight + ship gate

Few 13 [27]: scrolling monitor dashboard · number without context · excess precision · indirect measures · wrong medium · chart-type zoo · inaccurate encoding · arrangement ≠ importance · no exception highlighting · decoration/data-ink waste · colour noise (>5 colours) · gauges · legend hunting. Plus dual-axis, partial-period deltas, direction/sentiment conflation, every-row status colour, controls in table headings.

- [ ] One question stated; monitor or explore declared [28]
- [ ] 5-second glance (D2): primary KPI + trend + exception readable
- [ ] 2–4 primary BANs, each how-much/vs-what/is-it-good, window printed [15][16]
- [ ] Deltas: pp for rates, small-base rule, like-for-like periods, colour = meaning [16]
- [ ] Sparklines 12 periods, endpoint only, >6 points [15]
- [ ] Every chart passed router + encoding-rank gate; bars zero-based; no dual-axis [1][2][4]
- [ ] ≤5 colours/chart (≤3 preferred), grey + 1 highlight, direct labels, units shown [11][6]
- [ ] Table: 40px default, 16px padding, right tabular numbers, one sorted column, toolbar ≤5, ~20 rows/page [19][21][24]
- [ ] Chrome recedes, 13–14px/lh 1.4 content, one accent, hairlines [31][32]
- [ ] Nav = jobs; actions beside data; drill-down from every number [28][29]
- [ ] Empty/loading/error states designed; Few-13 scanned clean [27][29]
- [ ] Screenshot evidence at 390 + 1280 per visual-QA law before claiming done

Caveats: Linear/Stripe/Vercel values secondary/approximate — ratios are payload, hex needs re-verification [30][32][33]; 40px density = consensus, not proof [26]; Tufte/Few cite-only [7][27].

---

## Wave 2 — Taste rubric summary

Source: `research/data-collect/wave2/distilled/motion-taste-recipe.md` Part B [T1–T30]. Jury evidence (Awwwards): Design 40 / Usability 30 / Creativity 20 / Content 10 — **novelty is only 20%**, design+usability = 70% [T10][T11]. GRAAL adaptation per surface:

| Dimension | Marketing | Dashboard | Checkout |
|---|---:|---:|---:|
| Design (craft, typographic system, composition) | 40 | 35 | 30 |
| Usability (task success, familiarity, speed) | 30 | 45 | 40 |
| Creativity (distinctiveness, one memorable move) | 20 | 5 | 0 |
| Content/trust (clarity, honesty, proof) | 10 | 15 | 30 |

Rationale: dashboard = familiarity, checkout = trust, marketing = distinctiveness; creativity budget on **one element only**. Juries reward the typographic *system*, not typeface choice [T11]. Split UI vs UX vs innovation when scoring (CSSDA) [T13]; add coherence/polish/responsiveness (Apple Design Awards) [T14].

**Absolute quality-bar anchors:** **6 = template** · **7 = system** (shippable) · **8 = every frame composed** · **9 = inevitable** (nothing to add/remove; bolted-on effects punished) [T12]. Below 7 = "way too weak" zone; target ≥8 hero/primary, ≥7 everywhere; honourable-mention floor ≈6.5 [T10].

**Taste operating rules:** decision management over inspiration — constrained scales, hierarchy by weight/colour before size, de-emphasise competitors [T1]; feature before layout, excess whitespace first then remove, one primary action [T2]; greyscale-first + label-removal tests [T1]; proximity before boxes/dividers (Gestalt) [T25]; Rams self-audit — useful, understandable, unobtrusive, honest, thorough, as little design as possible [T24]; critique in protocol order (goals → 5-second scan → squint/blur → heuristics /40 → laws → signifiers → ethics → P0/P1/P2 findings with values) — full protocol in ux-review skill [T3–T6][T20–T22][T30].

**Honesty guards:** aesthetic-usability effect is small and conditional — beauty is never usability proof [T7][T8]; first judgement ~50ms, perceived aesthetics correlate with perceived usability (r≈0.59–0.71) without moving actual usability [T9]; ethics gate on every habit mechanic (Manipulation Matrix: Facilitator pass, Dealer reject) and zero deceptive patterns — sneaking, hidden costs, hard-to-cancel, fake urgency/scarcity, confirm-shaming, disguised ads [T16–T19].

**Motion defaults that protect taste** (full tokens in motion-taste recipe Part A): durations micro 70 / fast 110 / small 150 / medium 240 / large 400ms productive ceiling, routine cap 500ms; exit = 60–70% of enter; linear banned except loops/progress; dozens-of-times-a-day interactions <150ms; stagger 30–40ms/item, never on re-render; every transform ships a reduced-motion branch (movement → fade ≤200ms) or fails QA [M1–M4][M6][M14][M19].

---

## Wave 2 — Rival bar: what GRAAL must beat

Source: `research/data-collect/wave2/distilled/core-systems-recipe.md` §7 [#27][#28][#29]. Rival star counts and prices move fast — re-verify before citing publicly.

| Rival | Its strength | Its ceiling | GRAAL beats it by |
|---|---|---|---|
| **Anthropic frontend-design** [#27] — single-file anti-generic direction skill, Apache-2.0 per-folder (no root licence; document skills source-available — licence-per-folder warning for any reuse) | Distribution and taste direction in one file; zero setup; the default agents reach for | Direction without payload — no exact values, no state matrix, no QA loop, no evidence. It tells the agent *not to be generic*; it cannot prove the result isn't | **Payload + proof:** concrete craft values, component states, mandatory see-and-fix QA with evidence packs, benchmarked blind against baseline. Direction is table stakes; verified quality is the moat |
| **Impeccable (pbakaus)** [#28] — 20+ design commands (critique/audit/polish/bolder…), 62-rule deterministic slop detector, no LLM/API key; started from frontend-design; Apache-2.0 | Determinism — rules that run identically every time, free, offline; command vocabulary users invoke deliberately | Detection is not generation or judgement; a slop-free interface can still be mediocre, and rule lists age as generic-AI style evolves | **System completeness:** adopt the detector as one layer — a GRAAL anti-pattern linter (deterministic checks: physical CSS properties, primitive-token leakage, sub-24px targets, missing states, novelty-budget violations) — inside a system that also directs, builds, screenshot-critiques and benchmarks. Detector + taste + evidence, not detector alone |
| **UI UX Pro Max** [#29] — searchable CSV design database (styles/palettes/pairings/rules) + Python BM25 retrieval generator, DTCG token export, `MASTER.md` persistence; MIT core, paid Premium upsell | Retrieval-over-prompt architecture — agent searches a corpus instead of one giant prompt; persistence across sessions | Data quality — a big CSV is only as good as its curation; retrieval returns options, not judgement about which fits this surface, user, trust context | **Curation + judgement:** curated, cited, licence-checked payload with context rules (dashboard familiarity vs checkout trust vs marketing distinctiveness), every value traceable to a verified source, plus the QA/benchmark loop proving retrieval improved output. Corpus quality + context judgement + proof |

**The bar, stated plainly:** to earn "greatest all-in-one toolkit," GRAAL must simultaneously beat frontend-design on **payload depth**, Impeccable on **system completeness** (while matching its determinism), and UI UX Pro Max on **curation + judgement** (while matching its retrieval ergonomics) — and prove all three in blind benchmarks, not adjectives [#27][#28][#29]. Every GRAAL output is therefore judged against that bar: exact values over direction, deterministic checks where rules can run, cited curation over corpus size, and screenshot/benchmark evidence over claims.

> **P0 payload sources:** Wave 1 — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`; values marked ⚠️ are unverified GRAAL defaults, never cite as research. Wave 2 — `research/data-collect/wave2/distilled/` (dashboard-recipe.md, motion-taste-recipe.md, core-systems-recipe.md), verified 2026-12-28; bracketed numbers are atlas entry citations in those files. Paid-book sources are cite-only; CC BY-NC-ND sources (Rams, Laws of UX site) are paraphrased/linked, never copied.

## Dashboard wound laws — content floor, richness, chrome (pilot evidence 2026-12-28)

Baseline won dashboard 3/3 across pilots (`benchmarks/DASHBOARD_WOUND.md`). Causes: GRAAL built less product, sparser density, KPI gimmicks, mis-spent chrome novelty, empty chart. These laws override recipe-literal minimalism on dashboards:

1. **Content floor:** ≥380 visible words for an ops-dashboard brief of this class. Every alert = named entity + ID + place + consequence + time + action verb; generic alert text ("sorting delayed") is a defect. Headings name the job ("Needs attention first: 17 open alerts"), never mood ("Morning health"). Realistic specific content IS the design — spend budget on the ops story, not compliance artefacts (state-preview panels, honesty notes) on the judged surface.
2. **Density floor:** body 13px/1.45, secondary 12.5px, labels 11px uppercase ls .06em; card padding 14–16px; section gap 16px; table row 40px (32 compact); chart plot 180–220px desktop — plot >240px means add series/annotation or shrink the card. Dead-space audit: no card >25% empty. Sparse ≠ premium on ops dashboards; it reads unfinished.
3. **KPI discipline:** value 28–32px, delta + comparison window, ONE context line, identical anatomy across all cards. No invented benchmarks/targets/ranges beyond the brief. Micro-viz only if identical form on every card (sparkline 12pts, endpoint label) or none — four different micro-visualisations = clutter.
4. **Chrome law:** one accent + semantic status colours only. Familiar topbar / KPI cards / chart+alerts / table composition by default. Dashboard creativity budget is 5: novelty = verdict strip OR one accent treatment, not both. A verdict strip must add information not repeated in the alerts list, else delete it.
5. **Chart completeness:** direct labels, peak annotation, zero baseline, gridlines 1px #D9D9D9 with ≤3 tick labels, tooltip value+%, data-table alternative with total, grey-blue bars + 1 highlight. The chart is the largest element — it must not be the emptiest.
6. **Richness checklist before QA:** count visible words / buttons / table rows against the brief floor; specific-noun scan (IDs, places, times in every list item); an action on every alert and row. Below floor = keep building, do not polish.
7. **Ambition iteration:** screenshot critique includes squint test + density test (data-ink per viewport) + "what would a strong baseline add?" pass. Every iteration includes one richness upgrade, not only defect fixes — correctness-only QA lost to a no-screenshot baseline.

## Band & Subtraction Laws (rep3 autopsy, 2026-12-28)
Evidence: benchmarks rep3 — content floor without ceiling shipped 891-word dashboard vs baseline 384 ("homework"); checkout total repeated 11x. Overcorrection is a defect class equal to underfeeding.

- **Content band, not floor:** dashboard 380–520 visible words, ≤14 buttons; checkout 380–480 words; marketing 350–550. Count visible words + buttons before ship. Over band = cut/merge, never celebrate richness. Prose budget per card: ≤45 words; alert anatomy stays entity+ID+place+consequence+time+action in ≤22 words.
- **Calm density:** dashboard body 13.5–14px/1.45, secondary ≥12.5px, card padding 16–20px, section gap 20–24px, chart plot 180–220px, bars saturated accent + contrasting peak, one accent total. No card >25% empty AND no panel duplicating another panel's entities/times — duplication = merge.
- **Mandatory subtraction iteration:** final iteration must remove/merge ≥1 element, or justify every panel in one sentence each. Ambition = synthesis, not addition. Ask both: "what would a strong baseline add?" AND "what would it remove / make warmer/calmer?"
- **Total-mention cap ≤5:** checkout total in at most summary, sticky bar, payment section, CTA, review. Each trust claim stated once. Repetition reads as anxiety, not honesty.
- **Checkout craft floor (creativity-0 ≠ bland):** display headline with distinctive pairing (serif/display + sans), product visual ≥96px illustrated/photo tile, warm identity palette, returns ≥14 days when fiction allows, no payment method pre-selected, steps one line at 390px, placeholder example in every field, qty max generous (≥10) unless stock-real.
- **Taste gate before ship:** rubric-score 8 dimensions (hierarchy, typography, spacing, colour, states, content/trust, distinctiveness, polish). Gates: dashboard usability/calm-scan ≥8/10; checkout trust ≥8 AND craft ≥7; marketing ≥8 primary. Below gate = iterate on taste (type pairing, colour identity, hierarchy), not more compliance content.
- **Exemplar side-by-side:** screenshot beside 1 named exemplar per surface (dashboard Refero/Linear/Stripe; checkout Baymard/shop exemplar; marketing Awwwards-calibre), list 3 gaps with exact values, fix top gap before ship.
