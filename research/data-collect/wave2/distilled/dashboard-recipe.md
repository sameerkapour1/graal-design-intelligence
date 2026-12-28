# GRAAL Dashboard Recipe — Wave 2 P0 Distillation

Source atlas: `research/data-collect/wave2/01-dashboard.md` (33 sources, verified 2026-12-28). Citations [#] = atlas entry numbers. Context: dashboard lost both pilots; this recipe is the corrective payload. Pilot metrics: D1 blind vote · D2 5-second glance · D3 table scan · D4 chart honesty · D5 density without clutter.

**Prime law:** one question per dashboard; every number carries context; chrome recedes, content dense; arrangement = importance [27][28][31].

## 1. Chart router — relationship first, chart second [1][4]

Sentence test before drawing: *"I want the reader to see ___."* Then pick relationship, then chart [1].

| Relationship | Default chart | Rules |
|---|---|---|
| Change over time | Line (many points) / columns (≤~15 periods) | Columns = time, bars = categories [4] |
| Ranking / magnitude | Sorted horizontal bars | Sort descending unless order is meaningful; direct value labels |
| Part-to-whole | Bars; pie/donut only ≤5 slices summing to whole | >5 → sorted bars or 100% stacked bar [4] |
| Deviation | Diverging bars from zero/benchmark | Zero/benchmark line emphasised [12] |
| Correlation | Scatterplot | Add trend only if honest; label outliers |
| Distribution | Histogram / box / dot strip | State bin size |
| Flow | Sankey (few stages) / funnel bars | Label drop-off % between stages |
| Spatial | Map only if geography is the message | Else ranked bars |
| >6–8 series | Small multiples, same scale | Never spaghetti lines [4][7] |

Hard bans: truncated bar axis (bars start at zero, always) [4]; dual-axis (use indexed series or small multiples) [4]; 3D anything; gauges (bullet graph instead) [27]; rotated labels (switch to horizontal bars) [5]; legend when direct labelling fits (kill legend, label lines) [6].

## 2. Encoding ranks — perception science gate [2][3]

Accuracy rank: **1** position on common scale > **2** position nonaligned > **3** length/direction/angle > **4** area > **5** volume/curvature > **6** shading/saturation. Measured: position beat length 1.4–2.5×, beat angle 1.96×; large-error rates 78% (length) vs 88% (angle) [2].

Rule: convert every low-rank judgement into a position judgement — dot/bar over pie/bubble [3]. Bubble size, pie angle, colour intensity may support, never carry the primary comparison. Integrity: lie factor 0.95–1.05; data-ink ratio → 1.0; erase non-data and redundant ink; range-frame axes to data range [7].

## 3. Chart element values [5][6][11][12][13][14]

- Colours: **≤5 per chart, ≤3 preferred** [11][5]; best practice ≤4 categories, max 6 [13]. Default: single colour; grey for others + **1 highlight** [11][13]. Same group = same colour across the whole dashboard [11]. Never colour alone — add label/line-style [13][14].
- Ordered categorical palette (reference): `#1D70B8, #0F385C, #CA357C, #7F65B7, #50A1A5, #F7996A` [14]; highlight pair blue + grey `#858686` [13]. Sequential = one hue light→dark; divergent ≤2 scales [14].
- Gridlines 1px `#D9D9D9`; zero line 1.5px `#B3B3B3`; reference line 2px, dash 4/gap 4, `#B3B3B3`; legend above-left, circle 12px, line swatch 20×3px rounded; no chart borders/decorative backgrounds [12][14].
- Units on axes always; repeat units in axis/tooltip/annotation; consistent rounding K/M/B; plain-language labels; annotate the insight, not just the data; limit font sizes, left-align [5][6]. "Remove to improve" [5].

## 4. KPI truth spec [15][16][17][18][28]

- Count: **2–4 primary BANs** top row (3–5 headline numbers max), secondary 2–4 [15][28]. One date range governs the whole screen [28].
- Sizes: label 10–11px uppercase (or 14px sentence case), number **28–48px bold** (28–32px semibold, tracking −0.03em, tabular in dense strips), delta 11–12px; delta badge 12px [15][18]. Tiles: one hairline-divided card if selectable, 16px gap if report-only; selected = inner fill + ring [18].
- Every KPI answers: **how much / vs what / is it good** [16]. Never a number without comparison; comparison window printed on the card [17].
- Delta honesty: absolute + relative together; rates change in **percentage points**, not %; small base → absolute only (base <5 show "was N"); cap >±999% as "10×+"; **partial-period trap** — compare like-for-like elapsed time, never partial vs full [16][18].
- **Colour = meaning, arrow = direction** — decouple sentiment from direction (costs down = good) [16][17]. Good/bad may be blue/orange, not only green/red [15].
- Sparkline: 80–120×20–30px (24–40px tall in strips, 1.5px line), last **12 periods**, only if >6 points, endpoint marker only, no axis/grid; same range as comparison — shape is data, not decoration [15][17][18].
- Stable order/layout across visits; every number opens the rows behind it (drill-down) [16][28].

## 5. Table spec [19][20][21][22][23][24][25]

- Row heights: xs24 / sm32 / **md40 default** / lg48 / xl64 (two-line only) [19]; compact 32px option; header/toolbar/pagination height = row height [19]. Honesty: 40px is cross-system consensus, no controlled density study exists — offer density toggle [24][26].
- Cell padding 16px; header margin 16/24; sort-icon padding 8; checkbox 20px; ≥3 columns or it isn't a table [19].
- Numbers **right-aligned, tabular-nums**; text left; short headers, concise cells, truncation last resort; merge same-fact columns (primary + muted secondary) unless sorted by the secondary [21][25].
- Sorting: header-click sort; **exactly one column sorted**, `aria-sort` on that column only; intuitive default order; server-sort when server-paginated [21][24][25].
- Toolbar ≤5 icons (16px), overflow the rest; search + one filter above; filters discoverable and active filters visible; freeze header on scroll [20][23][25].
- Row actions: inline if <3, else overflow menu on hover/focus — consensus pick: menu + 1 visible action; batch bar replaces toolbar during multi-select and disables row actions; checkbox = multi-select, radio = single [20][24].
- Pagination bottom, ~20 rows/page starting point; pagination unless thousands → virtual scroll [21][24].
- Zebra optional, dividers default; flag only unusual status (not every row coloured); empty cells stay empty; empty state carries an action [20][25][26][22].
- Semantics: real `<table>`, caption **or** label (not both), no controls in headings, never highlighted-row-only meaning, unique per-row edit labels, complex edit via modal/page not in-table inputs [22][25].
- Four tasks check (NN/g): find / compare / view-edit-add single / act on records — design must serve the declared task [23].

## 6. Density system — chrome recedes [28][29][31][32][33]

- Inverted-L chrome (sidebar + topbar) monochrome, low-contrast hairline dividers; content area dense: **13–14px text, line-height ~1.4**, rows 32–36px in list surfaces [31][32].
- **One accent hue**; hierarchy via type/whitespace, not colour [29][32]. Reference tokens (secondary analyses — distil ratios, re-verify hex before hard-coding): Linear canvas ~`#010102`, surfaces `#0f1011/#141516/#18191a`, accent `#5E6AD2`, text `#f7f8f8→#8a8f98→#62666d` (last ≈3.6:1, fails AA body — don't copy that step for body text) [32]; Vercel `#171717` on white, border `rgba(0,0,0,.08)` shadow-as-border, accent `#0070f3` sparing, type 12/14/16/20/24, radius 6, mono for data/IDs [33]; Stripe sidebar 14px, metrics padding 24, number ~40px/600, table rows 56px (spacious register), labels 12 / body 14 / page 20–24/600, 4px grid [30].
- LCH-derived theming: 3 inputs (base, accent, contrast 30–100) can replace ~98 variables [31].
- Nav = jobs (Payments/Payouts/Customers/Disputes), not data model; show act-on data, actions beside data; empty/loading states get same care; microcopy carries trust [28][29].
- Keyboard-first: Cmd+K + single-key shortcuts; interaction budget **<50ms** feel [31].
- Monitor vs explore: presentation dashboards (glance) vs exploration (filter/drill) — declare which, don't blend [28].

## 7. Anti-pitfalls — reject on sight (Few 13 + wave findings) [27]

1. Scrolling dashboard (must fit single screen for monitor type) 2. Number without context/comparison 3. Excess precision (fake decimals) 4. Indirect measures when direct exists 5. Wrong medium (table where chart, chart where number) 6. Meaningless variety (chart-type zoo) 7. Inaccurate encoding (pie/bubble primary, truncated bars) 8. Arrangement ≠ importance 9. No highlighting of the exception 10. Decoration/data-ink waste 11. Colour noise (>5 colours, rainbow categories) 12. Gauge widgets 13. Legend hunting instead of direct labels. Plus: dual-axis, partial-period deltas, direction/sentiment conflation, every-row status colour, controls in table headings.

## 8. Dashboard ship checklist

- [ ] One question stated; monitor or explore declared [28]
- [ ] 5-second glance (D2): primary KPI + trend + exception readable
- [ ] 2–4 primary BANs, each how-much/vs-what/is-it-good, window printed [15][16]
- [ ] Deltas: pp for rates, small-base rule, like-for-like periods, colour=meaning [16]
- [ ] Sparklines 12 periods, endpoint only, >6 points [15]
- [ ] Every chart passed router + encoding-rank gate; bars zero-based; no dual-axis [1][2][4]
- [ ] ≤5 colours/chart (≤3 preferred), grey+1 highlight, direct labels, units shown [11][6]
- [ ] Grid/zero/reference values per §3 [12]
- [ ] Table: 40px default, 16px padding, right tabular numbers, one sorted column, toolbar ≤5, ~20 rows/page [19][21][24]
- [ ] Chrome recedes, 13–14px/lh1.4 content, one accent, hairlines [31][32]
- [ ] Nav = jobs; actions beside data; drill-down from every number [28][29]
- [ ] Empty/loading/error states designed; microcopy trustworthy [29]
- [ ] Few-13 reject list scanned clean [27]
- [ ] Screenshot evidence at 390 + 1280 per visual-QA law before claiming done

## Caveats carried from atlas
Linear/Stripe/Vercel values are secondary/approximate — principles and ratios are payload, hex needs re-verification [30][32][33]. Primer table URL was a draft deployment [21]. 40px density = consensus, not proof [26]. Tufte/Few books cite-only [7][27]. FT poster licence verify before copying [1].
