# GRAAL Default Craft Recipe — P0 Distillation #2

Source atlas: `data-collect/wave1/02-craft-values.md` (30 sources, verified live 2026-12-28).
Rule: these are **defaults with exact values**, not vibes. Deviate only with a stated reason tied to context (§11). Every section cites its atlas sources. Values marked ⚠️ are GRAAL defaults pending atlas verification in a later wave — never present them as researched.

---

## 1. Typography — scale, roles, line-height, tracking

**Anchors (use only these sizes):** `12 / 14 / 16 / 20 / 24 / 32 / 48` px, hero up to `57–72`.
Ratio: **1.125** (major 2nd) for dense product UI; **1.2–1.25** (minor/major 3rd) for marketing. Base = 16.
*(Atlas #18 modular scale, #30 convergent tokens across 10 systems, #1 Material 3)*

| Role | Size/line-height | Tracking | Weight | Use |
|---|---|---|---|---|
| Display L | 57/64 | −0.25px | 400–700 | Marketing hero ceiling |
| Display M | 45/52 | 0 | 400–700 | Hero / page title |
| Display S | 36/44 | 0 | 400–700 | Section hero |
| Headline L | 32/40 | 0 | 600 | Page heading |
| Headline M | 28/36 | 0 | 600 | Section heading |
| Headline S | 24/32 | 0 | 600 | Card-group heading |
| Title L | 22/28 | 0 | 500 | Card title |
| Title M | 16/24 | +0.15px | 600 | List/card title |
| Title S | 14/20 | +0.1px | 600 | Dense title, table header |
| Body L | 16/24 | +0.5px | 400 | Default reading body |
| Body M | 14/20 | +0.25px | 400 | Product UI body |
| Body S | 12/16 | +0.4px | 400 | Caption, helper |
| Label L | 14/20 | +0.1px | 600 | Button, tab |
| Label M | 12/16 | +0.5px | 600 | Chip, badge |
| Label S | 11/16 | +0.5px | 600 | Micro-label floor — never smaller |
| Code | 12/16 | +0.32px | 400 mono | IDs, amounts in tables |

*(Atlas #1 Material 3 full 15-role scale; #5 Carbon code-01 12/16 ls .32)*

**Context overrides (exact):**
- Dense admin/dashboard body: **13/20 weight 450** desktop, **16/24** mobile; heading-lg 20/24 w650, heading-2xl 30/40 w700. *(#7 Polaris)*
- Calm work UI body: **14/20**, heading large 24/28, medium 20/24. *(#10 Atlassian ref, #8 Primer body 14/21)*
- Trust/austerity body: **19/25**, heading-l 36/40 → 27/30 mobile, heading-m 24/30 → 21/25. *(#11 GOV.UK)*
- Native iOS floor: body **17/22**, LargeTitle 34/41, Title1 28/34, Title2 22/28, Title3 20/25, Caption2 **11/13 floor**; support 200% text scaling; avoid light weights for body. *(#2 Apple HIG)*

**Rules:**
- Headings line-height **1.1–1.25**, letter-spacing **−0.02em** at display sizes. Body line-height **1.5** (120–145% minimum for long text). *(#18, #23, #25)*
- Measure: **45–90 characters** per line; target ~65ch for prose. Web body 15–25px range. *(#25 Butterick)*
- ALL-CAPS: letterspacing **+5–12%**. Kerning on. Bold **XOR** italic, never both. Paragraph: indent 1–4× size **OR** 4–10pt space, not both. *(#25)*
- Left-align always in product UI (Carbon expressive rule); centre only marketing hero/empty states. *(#5)*
- Hero : body ratio **≥ 3×**. *(#30)*
- Fluid type: define poles min 320 / max 1240–1500, `clamp(min, intercept + slope·vi, max)`; hero H1 `clamp(2.5rem, 5vw, 4.5rem)`. *(#19 Utopia, #23)*

## 2. Spacing scale

**4px base. Tokens:** `2 / 4 / 8 / 12 / 16 / 24 / 32 / 40 / 48 / 64 / 80 / 96 / 160`.
*(#4 Carbon spacing-01..13; #8 Primer base 4/8/12/16/24/48; #9 Atlassian space.100=8; #30 base-4 convergence)*

| Token use | Value |
|---|---|
| Icon↔label gap | 4–8 |
| Stack gap condensed / normal / spacious | 8 / 16 / 24 *(#8 Primer)* |
| Component internal padding | 12–16 |
| Card padding | 16 (dense) – 24 (comfortable) |
| Section spacing | 32–48 |
| Hero vertical padding | 64–96 |
| Page gutter mobile / desktop | 16 / 24–32 |
| Form item margin-bottom | 32; title 40; gutter 32; buttons margin-top 48 *(#6 Carbon form)* |

**Proximity = hierarchy:** related items 4–8 apart, groups 16–24, sections 32+. If spacing doesn't encode grouping, it's decoration — fix it. *(#4)*
Layout primitives over bespoke: Stack (column, gap), Cluster (wrap), Grid `auto-fit minmax(280px,1fr)`, Sidebar `240px 1fr`. *(#24 Every Layout)*

## 3. Radius

`sm 4 / md 6–12 / lg 16 / xl 24 / full (pill)`. Product UI default **6** (Primer 3/6/12/full); marketing cards **12–16**; trust/austerity surfaces **0** is a valid deliberate choice (GOV.UK). Nested radius = outer − padding, minimum 2. *(#8, #30 M3 comparison, #11)*

## 4. Colour — step jobs, light & dark

**Semantic roles only. Never raw hex in components.** 12-step scale, same step = same job in light and dark:

| Step | Job |
|---|---|
| 1 | App background |
| 2 | Subtle background |
| 3 | UI component background |
| 4 | Component hover |
| 5 | Component active/selected |
| 6 | Subtle border / separator |
| 7 | Border / focus ring base |
| 8 | Hover border |
| 9 | Solid (brand, primary button) |
| 10 | Solid hover |
| 11 | Low-contrast text (secondary) |
| 12 | High-contrast text (primary) |

*(#20 Radix Colors, MIT)* Step 9 takes white text **except** sky/mint/lime/yellow/amber scales, which take dark text. *(#20)*

**Reference neutral values (calibrate, don't copy blindly):**
- Light admin: bg `#f1f1f1`, surface `#fff`, text `#303030`, secondary `#616161`, link `#005bd3`, border `#e3e3e3` *(#7 Polaris)*
- Light product: fg `#1f2328`, muted `#656d76`, accent `#0969da`, border `#d0d7de`; **dark canvas `#0d1117`** *(#8 Primer)*
- Trust: text `#0b0c0c`, secondary `#484949`, link `#1a65a6`, **focus `#ffdd00`**, error `#ca3535`, success `#0f7a52` *(#11 GOV.UK)*

**Contrast floors (non-negotiable):** WCAG AA **4.5:1** text, **3:1** large text/UI. APCA check: **Lc 90** preferred body, **75** minimum body, 60 content, 45 headlines, 30 any text, 15 shapes. Polarity matters in dark mode — re-check, don't invert blindly. *(#26, #3: 4.5:1 ≤17pt, 3:1 ≥18pt/bold)*
Never colour alone for meaning — pair with icon/text/position. *(#3, #29)*

## 5. Dashboard density rules

- **1 primary KPI** — largest, top-left (F-pattern; mirror for RTL). **3–5 KPIs top row, 5–7 primary total.** 2–4 supporting. *(#15, #16)*
- Every KPI = **value + delta + benchmark + trend** (sparkline). A naked number is unfinished. *(#16)*
- Most important = highest contrast + largest area. Preattentive encoding: length/position over angle/area (bars > pies). *(#15)*
- Tables: text **left**, numbers **right + tabular figures**, sticky header, frozen first column when wide, pagination/virtualise **>200 rows**. *(#16)*
- Density: body 13–14/20, row padding 8–12 vertical; offer density modes if data-heavy. *(#7, #16)*
- Loading by duration: <1s nothing/skeleton, 1–10s skeleton→spinner, >10s progress with %. ⚠️ thresholds are GRAAL default; skeleton/spinner/progress-by-duration principle is #16.
- Familiarity wins: conventional layout, standard chart types, no novelty tax. *(#17 Jakob)*

## 6. Checkout trust numbers

- Context: **70.22%** average cart abandonment. Average checkout = 23.48 elements / **14.88 fields**; ideal = 12–14 elements / **7–8 fields**. Every field must justify itself. *(#12 Baymard, cite-only)*
- **Final total BEFORE payment fields.** Review step introduces **NO new fees** — ever. *(#13, #12)*
- Guest checkout prominent; account creation after purchase, optional. *(#12)*
- Linear flow, never repeat a page; progress indicator maps **1:1** to real steps. Sequence: cart → account/guest → shipping → billing → payment → review → confirmation. Back preserves all data. *(#12, #14)*
- Order summary visible, or collapsed-but-accessible on mobile. Coupon field collapsed/hidden by default. Group payment methods; offer ≥1 third-party method. *(#13)*
- CTA names the next step **and** the amount where money moves: "Continue to Review", "Pay $X". Never bare "Submit/Continue" at payment. *(#13 + GRAAL honest-money rule)*
- Trust through austerity: fewer colours, radius 0–6, body 16–19, visible focus `#ffdd00`-class. *(#11)*

## 7. Marketing hero rules

- **5-second test:** a stranger can say what it is, who it's for, what to click — in 5 seconds. 57% of viewing time is above the fold. *(#22)*
- H1: **48–72px desktop**, `clamp(2.5rem, 5vw, 4.5rem)`, weight 700, lh **1.1**, ls **−0.02em**, **<10 words**, states what + who. *(#23, #22)*
- Subline: **18–22px**, 1–2 sentences, states the result. *(#23)*
- **1 primary CTA** naming the next step + **1 proof** element near it (real number/logo/quote — never fake). *(#22)*
- Product visual, not stock. **No carousel** (~1% click rate). Motion >5s must pause (WCAG 2.2.2). Contrast 4.5:1 over imagery. LCP ≤2.5s. *(#22)*
- Layouts: centred / split / full-bleed — pick one, commit. Distinctiveness budget is spent here, not on navigation. *(#23, §11)*

## 8. Form values

- Label **12px** above field, always visible — placeholder is never a label. Field text **14px** product / **16px** mobile (prevents iOS zoom ⚠️ platform behaviour, verify per surface). Helper/error **12px**. Heading 28. *(#6 Carbon, #28)*
- Single column. Mobile always 1 column. Correct `type` + `autocomplete` on every field. *(#28, #6)*
- Spacing: item margin-bottom **32**, buttons margin-top **48**. *(#6)*
- Validation — **reward early, punish late:** no error while typing; check on **blur**; once errored, recheck on every change; clear the moment it's fixed; submit validates all + error summary with anchor links + focus moved to summary/first error. *(#29, #28)*
- Error = what happened + how to fix, inline below field, text + icon, never colour alone. `aria-invalid` + `aria-describedby`. **Retain all input** after error. *(#28, #29)*

## 9. Motion durations & easing ⚠️

⚠️ **Not yet atlas-verified** — Wave 1 craft file contains no motion source. GRAAL defaults below are conventional values to be verified/replaced in Wave 2 (Carbon productive/expressive curves are queued from components atlas). Do not cite as research.

| Motion | Duration | Easing |
|---|---|---|
| Hover/press feedback | 100–150ms | ease-out |
| Small enter/exit (tooltip, chip) | 150–200ms | ease-out / ease-in |
| Panel/modal/sheet | 200–300ms | cubic-bezier(0.2, 0, 0, 1) ⚠️ |
| Page/hero reveal | 300–500ms max | ease-out |
| Anything >500ms | Justify or cut | — |

Always honour `prefers-reduced-motion`: replace movement with opacity/instant. Motion >5s auto-playing must be pausable (WCAG 2.2.2, #22 — this one *is* atlas-backed).

## 10. Touch targets & interaction floors

- **44×44pt** minimum touch target (Apple), **48dp** Android, WCAG floor 24×24 CSS px — GRAAL default is **44**, 48 for primary mobile actions. *(#3, #17 Fitts)*
- Fitts: time ∝ log2(2·distance/width) — big + close beats small + far; primary actions large and thumb-reachable. Hick: choices cost log-time — cut options. Miller/Cowan: chunk to **~4–7** items. *(#17)*
- Focus visible always; never `outline: none` without a stronger replacement. *(#11 focus `#ffdd00`)*

## 11. Context rules — where the budget goes

| Surface | Winning quality | Spend distinctiveness on | Never sacrifice |
|---|---|---|---|
| **Dashboard** | Familiarity + density + scan speed | KPI hierarchy, data encoding | Convention, tabular numbers, contrast |
| **Checkout** | Trust + honesty + fewest fields | Clarity of total, error recovery | Total-before-payment, no new fees, guest path |
| **Marketing** | Distinctiveness + 5-second clarity | Type scale ≥3×, imagery, voice | One CTA, real proof, LCP, contrast |

Jakob's law: users spend most time on *other* sites — convention is the default; break it only for measured task/efficiency gain, and spend that budget on **one** surface element, not everywhere. *(#17)* This is the exact pilot lesson: GRAAL won checkout (trust judgement) and lost dashboard/marketing by spending novelty where familiarity/clarity was being judged.

## 12. Anti-patterns (reject on sight)

1. Placeholder-as-label; error while typing; cleared input after error. *(#28, #29)*
2. New fees at review; total revealed after payment fields; forced account before purchase. *(#12, #13)*
3. Carousel hero; stock-photo hero; fake proof; >1 primary CTA. *(#22)*
4. Naked KPI (no delta/benchmark/trend); pie for comparison; centred numbers in tables. *(#15, #16)*
5. Raw hex in components; colour-only meaning; dark mode by blind inversion. *(#20, #3, #26)*
6. Type sizes off-anchor; body <12px anywhere; caps without letterspacing; measure >90ch. *(#30, #1, #25)*
7. Spacing that doesn't encode grouping; bespoke layout where a primitive fits. *(#4, #24)*
8. Touch targets <44; removed focus outline; motion without reduced-motion path. *(#3, #11)*
9. Novelty in dashboard chrome/navigation; austerity in marketing hero (inverse budgets). *(§11)*
10. Citing ⚠️ unverified values as research. *(GRAAL honesty rule)*

## 13. Licence & citation notes

Material 3/Roboto OFL, Carbon Apache-2.0, Primer/Polaris/Radix/Open Color/Tailwind MIT — values reusable with attribution. Apple HIG, Baymard, NN/g-derived, Butterick, Every Layout book — **cite rules, never copy text/assets**. GOV.UK frontend MIT but GDS Transport restricted. Two GitHub hidden-gem repos (#16, #30) need licence check before copying code — values/ideas cited here only. Polaris/Atlassian/GOV.UK values arrived via reference sites pinned to token versions — re-verify against official docs before hard-coding into shipped skills. *(Atlas licence column + caveats)*
