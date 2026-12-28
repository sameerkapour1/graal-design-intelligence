# GRAAL Dashboard Wound — why baseline won 3/3 (2026-12-28)

Scope: pilot1 `pilot-runs/case01-pair1` (Y baseline > X GRAAL), repilot `repilot/case01` (baseline won), repilot2 `repilot2/case01` (baseline won). Same frozen Northbeam Ops brief. Owner gave no per-case reason beyond pilot1 "not the absolute best version possible" — causes below are evidence-backed hypotheses from HTML/CSS/logs/screenshot, ranked by recurrence + size of gap. Not proof.

## Measured gaps (all three pairs)

| Signal | Pilot1 B / G | Repilot B / G | Repilot2 B / G |
|---|---|---|---|
| File size | 16.0k / 16.2k | 22.5k / 16.8k | 27.7k / 16.1k |
| Visible words | 243 / 288 | 384 / 308 | 428 / 314 |
| Table rows (`<tr>`) | 8 / 9 | 16 / 9 | 16 / 9 |
| Buttons | 11 / 12 | 15 / 12 | 17 / 11 |
| Dominant body size | system scale | 13–14.5px (23 rules) | 13–14.5px (25 rules) vs G 12px (10 rules) |
| Screenshot-inspected | neither | GRAAL only (4 rounds) | neither |

## Ranked causes

### 1. Content richness deficit — GRAAL builds less product (biggest, fed reps)
Baseline fed-rep builds carry 25–36% more visible words, named/specific alerts ("Cold-chain breach — NB-2481", "NB-2841 held at border inspection", depot/customs detail), more actions (15–17 buttons), and a fuller data-table alternative (16 rows). GRAAL alerts stay generic ("North hub sorting delayed"), headings generic ("Morning health", "Panel states"). Dashboards are judged on operational specificity; GRAAL spends its budget on compliance artefacts (state-preview panels, benchmark lines, honesty notes) while baseline spends it on the ops story. Rule violated in spirit: realistic content is the design.

### 2. Density miscalibration — GRAAL is sparse where baseline is dense-craft
GRAAL repilot screenshot (desktop-v4): huge chart card with mostly empty plot area, KPI cards with dead bottom space filled by decorative spark-blocks, 12px-dominant type, 12–24px paddings. Baseline: 13–14.5px granular type steps, 2–14px paddings, tighter chrome — Linear-style dense craft. GRAAL recipe said "13–14px dense" but builds landed at 12px labels + airy cards: recipe not actually applied to body text, or applied as minimums. Sparse ≠ premium on an ops dashboard; it reads unfinished.

### 3. KPI micro-viz gimmicks instead of KPI truth
Repilot GRAAL KPI cards add invented benchmark ("$45,000 period target"), typical-range, progress bar, and block sparklines — decoration that adds noise and fabricated context (brief: invent only daily values). Baseline keeps value+delta+one context line. Wave2 KPI-truth (how-much/vs-what/is-it-good) was over-applied into four different micro-visualisations, one per card — inconsistency reads as clutter.

### 4. Chrome/novelty still mis-spent
Pilot1: warm paper/amber utilitarian direction vs baseline conventional clean SaaS — familiarity lost. Repilot: navy header + bright blue bars + red strip + amber/red KPI accents = many competing accents, verdict strip repeats alert content (hierarchy gain → clutter cost). Repilot2: hairline-divided KPI strip (recipe-literal) likely reads flat/sparse vs baseline cards. Each rep GRAAL changes chrome strategy; baseline consistently ships the familiar navy/white/card SaaS pattern the reviewer trusts. Dashboard creativity budget is 5 — GRAAL keeps spending more.

### 5. Chart under-delivery
GRAAL chart: single-hue bars, $x.xk labels, vast empty plot, peak darkened. Baseline adds peak annotation ("★ peak", amber), tooltips, fuller data table. Neither has axis/gridline scale honesty beyond labels. Chart is the largest element and GRAAL's is the emptiest — first-impression area wasted.

### 6. Process overhead without payoff / ceiling effect
Baseline model is already strong at conventional dashboards. GRAAL adds verdict strips, state matrices, honesty notes — differentiation without visible quality gain. Even repilot GRAAL with 4 screenshot iterations lost to a no-screenshot baseline: iteration fixed defects (overflow, wrapping) but never raised content/density ambition. QA loop checks correctness, not richness.

### 7. Evidence/tooling asymmetry (validity, not quality)
Screenshot access was random (1 of 6 fed dashboard arms), baseline contamination disclosure (house-rules hook) in both fed reps, identical X/Y randomisation pattern twice. These weaken inference but don't explain 3/3.

## Dashboard drills / rules to wire (exact values)

1. **Content floor:** ≥380 visible words for this brief class; every alert = named entity + ID + place + consequence + time + action verb; no generic alert text. Headings name the job ("Needs attention first: 17 open alerts"), never mood ("Morning health").
2. **Density floor:** body 13px/1.45 dense, secondary 12.5px, labels 11px uppercase ls .06em; card padding 14–16px; section gap 16px; table row 40px (32 compact); chart plot height 180–220px desktop — if plot >240px, add series/annotation or shrink card. Dead space audit: no card >25% empty.
3. **KPI discipline:** value 28–32px, delta + comparison window, ONE context line; same anatomy all 4 cards; no invented benchmarks/targets/ranges; micro-viz only if identical form across cards (sparkline 12pts endpoint label) or none.
4. **Chrome law:** one accent + semantic status colours only; familiar topbar/KPI-cards/chart+alerts/table composition by default; novelty budget = verdict strip OR one accent treatment, not both; verdict strip must add information not repeated in alerts list, else delete.
5. **Chart completeness:** direct labels, peak annotation, zero baseline, gridlines 1px #D9D9D9 with ≤3 tick labels, tooltip value+% , data-table alternative with total; grey-blue bars + 1 highlight.
6. **Richness checklist before QA:** count words/buttons/rows vs brief floor; specific-noun scan (IDs, places, times in every list item); actions on every alert/row.
7. **Screenshot critique additions:** squint test + density test (data-ink per viewport) + "what would baseline add?" pass; iteration must include one richness upgrade, not only defect fixes.

## Exemplar annotation targets
Refero dashboard patterns (KPI strip, alerts rail), Linear dense-craft (13px, chrome recedes), Stripe dashboard KPI/table, Carbon data-table, Primer dashboard values, FT Visual Vocabulary chart choices. Annotate: density metrics (words/viewport, row height, padding), alert anatomy, KPI anatomy — extract numbers, link+annotate never copy.

## Next test
Dashboard-only rematch after wiring drills 1–7 + working screenshot tooling; blind, owner reason recorded verbatim; rubric score density/content/hierarchy separately.
