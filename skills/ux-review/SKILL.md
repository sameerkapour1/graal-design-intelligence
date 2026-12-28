---
name: ux-review
description: Perform a rigorous heuristic and task-based UX critique of an existing interface, identify user-impacting problems, prioritize fixes, and verify that proposed changes improve the experience.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
---

# UX Review

## Objective

Critique the experience as a product designer, not as a styling linter.

## Review lenses

1. **Task fit:** Can the intended user accomplish the primary job?
2. **Hierarchy:** Is the next action and most important information obvious?
3. **System feedback:** Are loading, saving, progress, success, and errors visible and timely?
4. **Mental model:** Do labels, navigation, and behaviors match user expectations?
5. **Control and recovery:** Can users undo, cancel, go back, revise, and recover from mistakes?
6. **Consistency:** Are similar things presented and operated similarly?
7. **Error prevention:** Are destructive and high-cost errors prevented or confirmed appropriately?
8. **Recognition:** Are options and context visible rather than requiring recall?
9. **Efficiency:** Are expert paths, shortcuts, bulk actions, and defaults appropriate?
10. **Content clarity:** Is language concise, concrete, scannable, inclusive, and domain-appropriate?
11. **Accessibility:** Are structure, keyboard, focus, contrast, names, states, and motion accessible?
12. **Responsive fit:** Does the experience work across pointer, touch, narrow, zoomed, and reflowed contexts?
13. **Trust:** Are prices, privacy, permissions, consequences, and data provenance clear?
14. **Aesthetic coherence:** Does visual treatment support the task and product identity?

## Procedure

- Identify the user's likely goal and entry point.
- Walk the primary journey and at least one failure/recovery journey.
- Inspect actual interaction behavior, not only a static capture.
- Record evidence with screenshot/URL/element/step where available.
- Rate severity by user impact, frequency, and recoverability—not personal preference.
- Separate usability defects from taste disagreements.
- Give each finding a specific consequence and actionable correction.
- Avoid speculative claims about users or conversion.
- Recommend a smallest useful correction first; do not redesign everything to fix a local issue.

## Severity

- **Blocker:** user cannot complete a critical task or risks serious harm/data loss.
- **High:** major confusion, inaccessible path, or frequent failure.
- **Medium:** avoidable friction or inconsistency with meaningful impact.
- **Low:** polish or edge-case improvement.

## Output

Use `templates/project/UX_AUDIT.md`. Include task, evidence, severity, user impact, recommendation, verification method, and confidence. Provide an overall assessment but no falsely precise “UX score” without evidence.

## Critique vs exemplars (P0 method)

Judge against shipped-product exemplars, not concept galleries. Teachers by surface: dashboard — Refero, SaaSFrame, live public dashboards (Plausible/Grafana class); checkout — Baymard evidence, Page Flows journeys, Shopify guide; marketing — Awwwards/Recent ceiling + Land-book structure + Httpster/SiteInspire restraint counterweight. Dribbble/Behance/Awwwards carry concept/spectacle bias (invented data, missing states) — cross-check any rule against shipped libraries before extracting it.

Annotation record per exemplar: source + URL (link only) · date · access tier · user job · what works (values observed) · why (named principle) · extract-as-rule with numbers · do-not-extract (branding/copy/imagery) · **anti-pattern twin** (weak version — taste calibration pair) · applies-when/not-when · pilot metric. Law: link + annotate + learn, never copy screenshots/assets/copy/layouts. A rule enters GRAAL payload only after ≥2 shipped sources or 1 research source + licence gate + anti-pattern twin + named metric.

Critique output: severity-ranked P0 (breaks trust/usability) / P1 (hurts quality) / P2 (polish), each fix a concrete value ("title 15→17/24, card padding 12→16"), never vibes. Check context budget first: dashboard judged on familiarity/density, checkout on trust, marketing on distinctiveness — novelty spent in dashboard chrome or austerity in the hero are both defects (inverse budgets).

## Anti-patterns — reject on sight (P0)

1. Placeholder-as-label; error while typing; cleared input after error.
2. New fees at review; total after payment fields; forced account before purchase; bare "Submit" at payment.
3. Carousel hero; stock-photo hero; fake proof; >1 primary CTA; hero failing the 5-second test.
4. Naked KPI (no delta/benchmark/trend); pie for comparison; centred table numbers; decorative charts.
5. Raw hex in components; colour-only meaning; dark mode by blind inversion.
6. Off-anchor type sizes; body <12px; caps without +5–12% letterspacing; measure >90ch.
7. Spacing that doesn't encode grouping; bespoke layout where a primitive fits.
8. Targets <44px; removed focus outline; motion without reduced-motion path; hover-only affordances/actions.
9. Default-state-only components; missing empty/loading/error; one table-empty used for both no-data and no-results; fake data as empty state.
10. Disabled submit with no hint what's missing; red border with no words; green flash with no confirmation text.
11. Mixed icon sets; system-font-only output with no recorded reason; unlicensed/unrecorded assets.
12. Citing ⚠️ unverified values as research; claiming QA that wasn't run (no screenshots = no visual QA claim).

---

## Wave 2 — Critique protocol (critique ≠ taste)

Run in this order; do not skip to styling opinions. Source: `research/data-collect/wave2/distilled/motion-taste-recipe.md` Part B [T1–T30].

| Step | Test | Pass / fail rule |
|---|---|---|
| 1. Goals before pictures | State user, task, surface context first | Critique tests against goals; it decides nothing alone [T3][T6] |
| 2. 5-second scan | What is this? What's primary? What's the action? | Any hesitation = hierarchy defect, P0/P1 by surface [T3] |
| 3. Squint/blur test | Blur/greyscale the screenshot | Hierarchy must survive blur; F-pattern scanning = failure symptom — redesign scan path with headings/contrast, don't accept it [T26][T27] |
| 4. Heuristic pass | Nielsen heuristics scored 0–4 each, /40 total, + cognitive-load check | Record per-heuristic score + evidence, not just total [T3][T4] |
| 5. Laws pass | Jakob, Fitts, Hick, Miller, Von Restorff, Peak-End, Doherty | One standout only (Von Restorff); response toward 400ms (Doherty); familiarity is the default (Jakob) [T22] |
| 6. Signifier audit | Is every action visibly signified? | Screens succeed on signifiers, not hidden affordances; conventions over hidden gestures [T20][T21] |
| 7. Ethics gate | Manipulation Matrix + deceptive-pattern scan (below) | Dealer = reject; any deceptive pattern = P0 [T16][T18] |
| 8. Findings format | Location + problem + severity P0/P1/P2 + concrete fix with values + effort | No finding without a value ("padding 12→16", "row 48→40px") [T5] |
| 9. Layer order | Valuable → easy → joyful (Zhuo) | Name the problem, not the solution, in the finding [T30] |

### Hierarchy tests inside the protocol

- Taste = decision management: constrained scales, hierarchy by **weight/colour before size**, de-emphasise competitors instead of emphasising everything [T1].
- Start with the feature, not the layout; too much whitespace first, then remove; one primary action [T2].
- Greyscale-first check; label-removal test — if labels carry the hierarchy, the design isn't doing it [T1].
- Gestalt: proximity is the strongest grouping — spacing before boxes/dividers; then common region, connectedness, figure-ground [T25].
- Rams self-audit (paraphrased): useful, understandable, unobtrusive, honest, thorough, as little design as possible [T24].
- Senior judgement = decision distance: killed darlings, hypothesis→experiment→learning, metric-linked choices; extract method from portfolios, not facts [T28][T29].

### Taste rubric — score by surface, never one blended score

Adapted from Awwwards jury weights Design 40 / Usability 30 / Creativity 20 / Content 10 — novelty is only 20%; design+usability = 70% [T10][T11]. GRAAL weights per surface:

| Dimension | Marketing | Dashboard | Checkout |
|---|---:|---:|---:|
| Design (craft, typographic system, composition) | 40 | 35 | 30 |
| Usability (task success, familiarity, speed) | 30 | 45 | 40 |
| Creativity (distinctiveness, one memorable move) | 20 | 5 | 0 |
| Content/trust (clarity, honesty, proof) | 10 | 15 | 30 |

Pilot lesson encoded: dashboard = familiarity, checkout = trust, marketing = distinctiveness; creativity budget spent on **one element only**. Juries reward the typographic *system*, not typeface choice [T11]. Split UI vs UX vs innovation when scoring (CSSDA model) [T13]; add coherence/polish/responsiveness (Apple Design Awards) [T14].

**Absolute quality-bar anchors** (owner-vote calibration): **6 = template** (competent, interchangeable) · **7 = system** (consistent, intentional, shippable) · **8 = every frame composed** (hierarchy, spacing, states all deliberate) · **9 = inevitable** (nothing to add/remove; bolted-on effects punished) [T12]. Below 7 = "way too weak" zone. GRAAL target ≥8 on hero/primary surfaces, ≥7 everywhere; honourable-mention floor ≈6.5 in jury terms [T10]. State the anchor number in every critique verdict.

### Perception honesty — do not let polish mask a broken flow

- Aesthetic-usability effect is real but **small and conditional**; judgement fades with use and money at stake — beauty is never usability proof [T7][T8].
- First judgement forms in ~50ms; perceived aesthetics correlate with perceived usability (r≈0.59–0.71) without moving actual usability [T9].
- Invest in first-screen craft for marketing; invest in task proof for checkout/dashboard [T7].

### Ethics gate (checkout trust protector)

- Manipulation Matrix before any habit mechanic: would we use it ourselves? Does it materially improve the user's life? Facilitator = pass; Dealer = reject [T16][T17].
- Reject on sight, each with its honest alternative named: sneaking, hidden costs, hard-to-cancel, fake urgency/scarcity, confirm-shaming, disguised ads [T18][T19].
- Scale evidence: 1,818 instances across ~11k sites (Mathur 2019) — industry-normal, GRAAL refuses it anyway [T18].

### Motion critique gate

Source: `research/data-collect/wave2/distilled/motion-taste-recipe.md` Part A [M1–M24]. Flag as findings:

| Check | Exact rule |
|---|---|
| Duration tokens | micro 70ms · fast 110ms · small 150ms · medium 240ms · large 400ms (productive ceiling) · dim 700ms background only; routine hard cap 500ms, >800ms flag [M1][M4][M6] |
| Component recipes | press/hover 70–150ms; dropdown enter 150–240 / exit 100–150ms; modal/sheet enter 240–300 / exit 150–200ms; navigation 300–400ms, expressive max 600ms [M1][M3][M4][M6] |
| Exit ratio | Exit = 60–70% of enter duration [M2][M3][M11] |
| Easing | Ease-out enters, ease-in exits, ease-in-out on-screen; **linear banned except loops/progress** [M6][M24] |
| Frequency law | Triggered dozens of times/day → under 150ms, often 0–50ms; respond on pointer-down, not release [M3][M4] |
| Choreography | Stagger 30–40ms/item (large cards 60–80ms), cap `min(i,6)`, total sequence ≤500ms; **never stagger on re-render** [M14–M17] |
| Loading | <200ms show nothing; 200ms–1s subtle indicator; 2–10s spinner (one module) / skeleton (full page, geometry exact, CLS ≤0.1); >10s percent + estimate + cancel [M7][M9] |
| Reduced motion | Every transform ships a reduced branch or fails QA: remove parallax/large slides/zoom/3D/auto-carousels; soften movement → opacity fade ≤200ms; ≤3 flashes/sec; auto-moving >5s pausable [M19] |
| Banned in productive UI | Anticipation, squash/stretch, exaggeration, parallax, motion as sole information carrier [M10][M19][M4] |

---

## Wave 2 — Dashboard critique checklist (exact values)

Source: `research/data-collect/wave2/distilled/dashboard-recipe.md` (33 atlas sources; pilot metrics D1 blind vote · D2 5-second glance · D3 table scan · D4 chart honesty · D5 density without clutter). **Prime law:** one question per dashboard; every number carries context; chrome recedes, content dense; arrangement = importance [27][28][31]. Declare monitor (glance) vs explore (filter/drill) — never blend [28].

### Chart router — relationship first, chart second [1][4]

Sentence test before judging any chart: *"I want the reader to see ___."*

| Relationship | Default chart | Reject if |
|---|---|---|
| Change over time | Line (many points) / columns (≤~15 periods) | Bars used for time, columns for categories [4] |
| Ranking / magnitude | Sorted horizontal bars, direct value labels | Unsorted without meaningful order |
| Part-to-whole | Bars; pie/donut only ≤5 slices summing to whole | >5 slices → sorted bars or 100% stacked bar [4] |
| Deviation | Diverging bars from zero/benchmark, benchmark emphasised | No zero/benchmark line [12] |
| Correlation | Scatterplot, outliers labelled | Trend line that isn't honest |
| Distribution | Histogram / box / dot strip, bin size stated | Bin size unstated |
| Flow | Sankey (few stages) / funnel bars, drop-off % labelled | Unlabelled stage drop-off |
| Spatial | Map only if geography is the message | Map where ranked bars answer faster |
| >6–8 series | Small multiples, same scale | Spaghetti lines [4][7] |

**Hard bans (P0):** truncated bar axis (bars start at zero, always); dual-axis (use indexed series or small multiples); 3D anything; gauges (bullet graph instead); rotated labels (switch to horizontal bars); legend where direct labelling fits [4][5][6][27].

**Encoding-rank gate [2][3]:** accuracy 1 position on common scale > 2 position nonaligned > 3 length/direction/angle > 4 area > 5 volume/curvature > 6 shading/saturation. Position beat length 1.4–2.5× and angle 1.96×; large-error rates 78% (length) vs 88% (angle) [2]. Convert every low-rank judgement into a position judgement — dot/bar over pie/bubble; bubble size, pie angle, colour intensity may support, never carry the primary comparison [3]. Integrity: lie factor 0.95–1.05; data-ink ratio → 1.0; erase non-data and redundant ink; range-frame axes [7].

**Chart element values [5][6][11][12][13][14]:**

- Colours ≤5 per chart, ≤3 preferred; best practice ≤4 categories, max 6. Default single colour; grey for others + **1 highlight**. Same group = same colour across the whole dashboard. Never colour alone — add label/line-style.
- Reference ordered palette: `#1D70B8, #0F385C, #CA357C, #7F65B7, #50A1A5, #F7996A`; highlight pair blue + grey `#858686`. Sequential = one hue light→dark; divergent ≤2 scales.
- Gridlines 1px `#D9D9D9`; zero line 1.5px `#B3B3B3`; reference line 2px, dash 4/gap 4, `#B3B3B3`; legend above-left, circle 12px, line swatch 20×3px rounded; no chart borders/decorative backgrounds.
- Units on axes always, repeated in axis/tooltip/annotation; consistent rounding K/M/B; plain-language labels; annotate the insight, not just the data; limit font sizes, left-align. "Remove to improve" [5].

### KPI truth spec [15][16][17][18][28]

- [ ] **2–4 primary BANs** top row (3–5 headline numbers max), secondary 2–4; one date range governs the whole screen.
- [ ] Sizes: label 10–11px uppercase (or 14px sentence case), number **28–48px bold** (28–32px semibold, tracking −0.03em, tabular in dense strips), delta 11–12px, delta badge 12px. Tiles: one hairline-divided card if selectable, 16px gap if report-only; selected = inner fill + ring.
- [ ] Every KPI answers **how much / vs what / is it good**; never a number without comparison; comparison window printed on the card.
- [ ] Delta honesty: absolute + relative together; rates change in **percentage points**, not %; small base → absolute only (base <5 show "was N"); cap >±999% as "10×+"; **partial-period trap** — compare like-for-like elapsed time, never partial vs full.
- [ ] **Colour = meaning, arrow = direction** — decouple sentiment from direction (costs down = good). Good/bad may be blue/orange, not only green/red.
- [ ] Sparkline 80–120×20–30px (24–40px tall in strips, 1.5px line), last **12 periods**, only if >6 points, endpoint marker only, no axis/grid, same range as comparison.
- [ ] Stable order/layout across visits; every number opens the rows behind it (drill-down).

### Table spec [19][20][21][22][23][24][25]

- [ ] Row heights xs24 / sm32 / **md40 default** / lg48 / xl64 (two-line only); compact 32px option; header/toolbar/pagination height = row height. Honesty: 40px is cross-system consensus, no controlled density study — offer a density toggle [24][26].
- [ ] Cell padding 16px; header margin 16/24; sort-icon padding 8; checkbox 20px; ≥3 columns or it isn't a table.
- [ ] Numbers **right-aligned, tabular-nums**; text left; short headers, concise cells, truncation last resort; merge same-fact columns (primary + muted secondary) unless sorted by the secondary.
- [ ] Header-click sort; **exactly one column sorted**, `aria-sort` on that column only; intuitive default order; server-sort when server-paginated.
- [ ] Toolbar ≤5 icons (16px), overflow the rest; search + one filter above; filters discoverable, active filters visible; freeze header on scroll.
- [ ] Row actions inline if <3, else overflow menu on hover/focus (consensus: menu + 1 visible action); batch bar replaces toolbar during multi-select and disables row actions; checkbox = multi-select, radio = single.
- [ ] Pagination bottom, ~20 rows/page starting point; virtual scroll only at thousands of rows.
- [ ] Zebra optional, dividers default; flag only unusual status (not every row coloured); empty cells stay empty; empty state carries an action.
- [ ] Real `<table>`, caption **or** label (not both), no controls in headings, never highlighted-row-only meaning, unique per-row edit labels, complex edit via modal/page not in-table inputs.
- [ ] Four-tasks check (NN/g): find / compare / view-edit-add single / act on records — design serves the declared task [23].

### Density system — chrome recedes [28][29][31][32][33]

- [ ] Inverted-L chrome (sidebar + topbar) monochrome, low-contrast hairline dividers; content dense: **13–14px text, line-height ~1.4**, rows 32–36px in list surfaces.
- [ ] **One accent hue**; hierarchy via type/whitespace, not colour. Reference ratios (secondary analyses — re-verify hex before hard-coding): Linear accent `#5E6AD2`, text `#f7f8f8→#8a8f98` (the `#62666d` step ≈3.6:1 fails AA body — don't copy for body text); Vercel `#171717` on white, border `rgba(0,0,0,.08)`, accent `#0070f3` sparing, type 12/14/16/20/24, radius 6, mono for data/IDs; Stripe sidebar 14px, metrics padding 24, number ~40px/600, labels 12 / body 14 / page 20–24/600, 4px grid.
- [ ] Nav = jobs (Payments/Payouts/Customers/Disputes), not data model; actions beside data; empty/loading states get same care; microcopy carries trust.
- [ ] Keyboard-first: Cmd+K + single-key shortcuts; interaction budget **<50ms** feel [31].

### Dashboard reject-on-sight (Few 13 + wave findings) [27]

1. Scrolling monitor dashboard (must fit single screen) 2. Number without context/comparison 3. Excess precision (fake decimals) 4. Indirect measures when direct exists 5. Wrong medium (table where chart, chart where number) 6. Meaningless variety (chart-type zoo) 7. Inaccurate encoding (pie/bubble primary, truncated bars) 8. Arrangement ≠ importance 9. No highlighting of the exception 10. Decoration/data-ink waste 11. Colour noise (>5 colours, rainbow categories) 12. Gauge widgets 13. Legend hunting instead of direct labels. Plus: dual-axis, partial-period deltas, direction/sentiment conflation, every-row status colour, controls in table headings.

### Dashboard ship checklist (critique verdict must tick or flag each)

- [ ] One question stated; monitor or explore declared [28]
- [ ] 5-second glance (D2): primary KPI + trend + exception readable
- [ ] 2–4 primary BANs, each how-much/vs-what/is-it-good, window printed [15][16]
- [ ] Deltas: pp for rates, small-base rule, like-for-like periods, colour = meaning [16]
- [ ] Sparklines 12 periods, endpoint only, >6 points [15]
- [ ] Every chart passed router + encoding-rank gate; bars zero-based; no dual-axis [1][2][4]
- [ ] ≤5 colours/chart (≤3 preferred), grey + 1 highlight, direct labels, units shown [11][6]
- [ ] Grid/zero/reference values per chart-element spec [12]
- [ ] Table: 40px default, 16px padding, right tabular numbers, one sorted column, toolbar ≤5, ~20 rows/page [19][21][24]
- [ ] Chrome recedes, 13–14px/lh 1.4 content, one accent, hairlines [31][32]
- [ ] Nav = jobs; actions beside data; drill-down from every number [28][29]
- [ ] Empty/loading/error states designed; microcopy trustworthy [29]
- [ ] Few-13 reject list scanned clean [27]
- [ ] Screenshot evidence at 390 + 1280 per visual-QA law before claiming done

**Caveats carried from atlas:** Linear/Stripe/Vercel values are secondary/approximate — principles and ratios are payload, hex needs re-verification [30][32][33]. 40px density = consensus, not proof [26]. Tufte/Few books cite-only [7][27].

> **P0 payload sources:** Wave 1 — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`; values marked ⚠️ are unverified GRAAL defaults, never cite as research. Wave 2 — `research/data-collect/wave2/distilled/` (dashboard-recipe.md, motion-taste-recipe.md), verified 2026-12-28; bracketed numbers are atlas entry citations in those files. Paid-book sources are cite-only; CC BY-NC-ND sources (Rams, Laws of UX site) are paraphrased/linked, never copied.

## Dashboard drills checklist — wound edition (2026-12-28, baseline won 3/3)

Score each drill pass/fail with counts, not impressions (`benchmarks/DASHBOARD_WOUND.md`):

- [ ] **Content floor:** ≥380 visible words (ops-dashboard class); count them. Every alert carries named entity + ID + place + consequence + time + action verb. Generic alerts/headings ("Morning health", "Panel states") = P1 each.
- [ ] **Richness parity:** buttons/actions and table rows counted vs brief need (fed-rep baseline: 15–17 buttons, 16 table rows; GRAAL shipped 11–12 / 9 and lost). Specific-noun scan: IDs, places, times in every list item; action on every alert/row.
- [ ] **Density floor:** body 13px/1.45 dominant (not 12px), secondary 12.5px, labels 11px uppercase ls .06em; card padding 14–16px; section gap 16px; rows 40/32px. Dead-space audit: flag any card >25% empty; chart plot 180–220px, >240px without added series/annotation = P1.
- [ ] **KPI discipline:** identical anatomy all cards — value 28–32px, delta + window, one context line. Invented targets/benchmarks/ranges = P0 honesty defect. Mixed micro-viz forms across cards = P1 clutter.
- [ ] **Chrome law:** one accent + semantic status only; count competing accents. Familiar composition unless brief demands otherwise; creativity spend ≤5 — verdict strip OR accent treatment, not both; verdict strip repeating alerts = delete.
- [ ] **Chart completeness:** direct labels, peak annotation, zero baseline, 1px #D9D9D9 gridlines ≤3 ticks, tooltip value+%, data table with total, grey-blue + 1 highlight. Largest element must not be emptiest.
- [ ] **Ambition pass:** squint test, density/data-ink test, "what would baseline add?" — critique must name one richness upgrade with exact content, not only defects. Iteration without a richness upgrade fails the drill.
- [ ] **Exemplar annotation:** compare density metrics (words/viewport, row height, padding), alert anatomy, KPI anatomy against Refero/Linear/Stripe/Carbon/Primer patterns — extract numbers, link+annotate, never copy.

## Band, Subtraction & Taste-Gate Review (rep3, 2026-12-28)
Rep3 rubric: Baseline 197/240 vs GRAAL 188 — GRAAL won content/states, lost hierarchy/typography/spacing/colour/polish. Review must catch overcorrection, not only absence.

Pass/fail checks, counted not vibes:
1. **Content band:** dashboard 380–520 visible words + ≤14 buttons; checkout 380–480; over = P1 cut list naming panels to merge. Per-card prose ≤45 words; banner/verdict ≤30 words (no text walls).
2. **Duplication audit:** same entity/ID/time in 2+ panels = merge finding. Every panel justified in one sentence or removed.
3. **Calm density:** body 13.5–14px, secondary ≥12.5px, padding 16–20px, gaps 20–24px, saturated chart bars + contrasting peak, accent count =1 (+semantic red/amber only). Page height sanity vs content.
4. **Total-mention count:** checkout total ≤5 mentions; each trust claim once. Count occurrences literally.
5. **Checkout craft floor:** display headline + type pairing, product visual ≥96px, warm identity, no pre-selected payment, steps one line at 390, placeholders present, returns ≥14d if fiction allows. Creativity-0 scored on craft ≥7, trust ≥8.
6. **Mobile polish gate:** pills/labels never wrap mid-word, sticky bars never overlap content, table cells intact at 390 — screenshot evidence required.
7. **Taste gate scoring:** 8-dimension rubric with evidence per score; dashboard calm-scan ≥8, checkout trust ≥8/craft ≥7, marketing primary ≥8. Below gate blocks ship verdict.
8. **Exemplar side-by-side:** 1 named exemplar per surface, 3 gaps with values, top gap fix verified in final screenshot.
9. **Subtraction verdict:** review ends with remove/merge list; "add more" findings require band headroom proof.
