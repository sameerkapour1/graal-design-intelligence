# GRAAL P0 Distillation #3 — Component State Matrix, Behaviour Contracts, Icon & Asset Decision Trees, Exemplar Annotation Method

Date: 2026-12-28. Status: P0 distillation from Data Collect Wave 1.
Sources: `data-collect/wave1/04-components-assets.md` (33 records) and `01-exemplars.md` (31 records). Atlas citations inline as [04:Name] / [01:Name].
Rule inherited from atlas: free/open backbone only; paid/proprietary = reference or exclusion, never runtime dependency, never copy source.

---

## 0. The law this file enforces

Pilot failure mode: screens shipped with default state only — no hover/focus/loading/error/empty thinking, invented data, missing states (the exact Dribbble-concept bias warned in [01:Dribbble]). Therefore:

> **No component is "designed" until all nine states are specified or explicitly marked N/A with a reason. No screen is "done" until its empty, loading, and error states exist.**

States: **default · hover · focus · active/pressed · disabled · loading · error · empty · success**.
Components: **button · input · select · card · table · nav · modal · toast**.

Behaviour authority stack (in order): React Aria Components for a11y/i18n depth bar [04:React Aria Components], Radix Primitives / Base UI for interaction contracts [04:Radix Primitives] [04:Base UI], shadcn/ui for copy-in recipes and variant/state styling [04:shadcn/ui], Primer + Carbon for concrete dense-product values [04:GitHub Primer] [04:IBM Carbon]. Headless UI is the minimal-set fallback [04:Headless UI]; Ark UI for cross-framework state models [04:Ark UI].

---

## 1. Global state grammar (applies to every component)

One grammar, learned once, reused everywhere. Colour jobs follow semantic tokens, not raw hex per component (Primer functional tokens, Carbon token packages [04:GitHub Primer] [04:IBM Carbon]).

| State | Visual rule | Motion rule | Never |
|---|---|---|---|
| Default | Resting surface/border/text tokens; affordance visible without hover | — | Hiding the only affordance behind hover (touch has no hover) |
| Hover | One step darker/lighter surface OR border strengthening; cursor pointer on interactive | 120–160ms ease-out colour/border only | Layout shift, size change, shadow jumps that move neighbours |
| Focus | Visible ring: 2px outline + 2px offset, high-contrast token; `:focus-visible` for keyboard, also shown after programmatic focus into errors/modals | Instant (no fade-in delay) | `outline:none` without replacement; ring colour = surface colour |
| Active/pressed | One step beyond hover + optional 0.98 scale on buttons only | 80–100ms | Scale on text containers/tables (blur, jitter) |
| Disabled | Reduced contrast but text still readable (≥3:1 target), no hover/active response, `not-allowed` only if it teaches; explain why nearby if non-obvious | None | Disabled as the only error message; disabling submit with no hint what is missing |
| Loading | Preserve layout size exactly; spinner or skeleton in place; label changes to verb-ing ("Saving…"); block duplicate submit | Skeleton pulse / spinner; respect reduced-motion (static placeholder + text) | Blank flash, collapsing height, spinner with no text for screen readers |
| Error | Error token border + icon + text message (never colour alone); message says what + how to fix | Optional single subtle shake on submit error only; none under reduced-motion | Red border with no words; error text far from its field |
| Empty | Icon/illustration + one-line why + one primary next action | Gentle fade-in only | Blank white void; fake data pretending to be real |
| Success | Success token + check icon + confirmation text; state what happened and what is next | Check draw / toast slide; reduced-motion = instant | Green flash with no words; auto-dismiss before readable |

Motion values: micro-interactions 120–200ms, entrances 200–300ms, exits faster than entrances; springs for gesture-driven movement [04:Motion]; Carbon productive vs expressive curves for enterprise surfaces [04:IBM Carbon]. Every animation ships a `prefers-reduced-motion` fallback: instant or opacity-only. GSAP is marketing-scroll only and proprietary — never backbone [04:GSAP].

Density defaults (dashboard/checkout): Primer 14px body, 32px controls, 6px radius, borders over shadows [04:GitHub Primer]; Carbon 8px spacing, 2x grid [04:IBM Carbon]; Ant Design / Mantine as dense-console breadth checks [04:Ant Design] [04:Mantine]. Marketing may breathe larger; checkout stays calm and dense enough to scan.

---

## 2. Component state matrix

Legend: ● required · ○ if applicable · — N/A (reason in notes). Each cell = the rule, not decoration.

### 2.1 Button

| State | Rule |
|---|---|
| Default ● | One primary per view/section; label is a verb naming the outcome ("Pay $24.00", not "Submit") — checkout CTA names next step [01:Baymard Institute examples]. Min height 32px dense / 40–44px touch-marketing; padding ≥16px inline. |
| Hover ● | Surface one step darker (primary) / surface tint (secondary/ghost). |
| Focus ● | Global focus ring. |
| Active ● | Darker step + optional scale 0.98. |
| Disabled ● | Muted tokens, `disabled` attribute (removes from tab order) — but if user must discover why, keep focusable with `aria-disabled="true"` + explanation on activation attempt. Never disable the only path forward silently. |
| Loading ● | Spinner replaces/joins icon, label → "Processing…", width locked, `aria-busy="true"`, click blocked, form cannot double-submit. |
| Error ○ | Button itself rarely errors; on failure it returns to default, error appears in toast/inline region, focus moves to error summary. |
| Empty — | N/A: a button with no label/icon is a defect, not a state. Icon-only buttons require `aria-label` + tooltip. |
| Success ○ | Brief check + "Saved" morph for inline saves, reverting after ~2s; for checkout, success is a page/state change, not a button morph. |

Variants (shadcn cva recipe model [04:shadcn/ui]): primary / secondary / outline / ghost / destructive / link; sizes sm/md/lg/icon. Destructive is never the default-focused action in a confirm dialog.

### 2.2 Input (text, email, tel, number, textarea, search)

| State | Rule |
|---|---|
| Default ● | Persistent visible label above field (placeholder is never the label); helper text slot reserved so layout does not jump; 32–40px height dense, ≥44px touch. |
| Hover ○ | Border strengthens one step. |
| Focus ● | Focus ring + border accent; label does not shrink/move (no floating-label jitter in checkout). |
| Active ● | Same as focus (typing state); clear-button appears in search when value present. |
| Disabled ● | Muted, value still readable/copyable where possible; `readonly` preferred when value matters (order summary fields). |
| Loading ○ | Inline spinner at field end for async checks (coupon, address lookup); field stays editable unless result would be invalidated. |
| Error ● | Error border + icon + message directly under field, linked via `aria-describedby`, `aria-invalid="true"`; validate on blur, re-validate on input after first error (reward early, punish late); message = fix instruction ("Enter the 6-digit code"), never "Invalid input". |
| Empty ● | Placeholder shows format example only ("e.g. 555 010 2030"); empty-required error only after submit/blur attempt, not on first paint. |
| Success ○ | Check icon + success border only when validation is meaningful (coupon applied, code verified); do not green-check every field — noise destroys trust. |

Checkout specifics: minimise fields (Baymard evidence: ideal ~7–8 vs ~14.88 average; ~12 form elements ideal in examples research [01:Baymard Institute examples]); correct `autocomplete`, `inputmode`, and `type` on every field (React Aria i18n/formatting depth [04:React Aria Components]); final total visible before payment fields, no new fees at review [01:Shopify checkout guide].

### 2.3 Select (native select, combobox, listbox, menu-button)

| State | Rule |
|---|---|
| Default ● | Shows current value or honest placeholder ("Select country"); chevron affordance always visible. Prefer native `<select>` on mobile/low-end unless search/multi-select is truly needed. |
| Hover ● | Border/surface step; chevron unchanged. |
| Focus ● | Focus ring on trigger; when open, focus moves into list per contract §3. |
| Active/open ● | Listbox anchored, selected option marked with check + weight (not colour alone), highlighted option distinct from selected. |
| Disabled ● | Muted trigger, value readable; disabled options explained if non-obvious. |
| Loading ○ | Options-loading skeleton rows inside popover; trigger shows spinner; never an empty popover with no explanation. |
| Error ● | Same grammar as input: border + message under trigger, `aria-invalid`. |
| Empty ○ | No-results state inside combobox: "No matches for 'xyz'" + clear-search action. Empty option list with no message is a defect. |
| Success — | N/A beyond value persistence; no green check needed. |

Primitive authority: Radix/Base UI select & combobox contracts [04:Radix Primitives] [04:Base UI]; Headless UI listbox/combobox for Tailwind-paired minimal set [04:Headless UI].

### 2.4 Card

| State | Rule |
|---|---|
| Default ● | Border-first separation (Primer borders>shadows [04:GitHub Primer]); one clear title, one primary datum or action; whole-card click only if single destination, else explicit links/buttons. |
| Hover ○ | Only if clickable: border strengthen / subtle lift; non-clickable cards get no hover theatre. |
| Focus ● | If clickable, the link/button inside carries focus ring; stretched-link pattern keeps one tab stop per card. |
| Active ○ | Pressed step on clickable cards. |
| Disabled ○ | Muted content + reason badge ("Sold out", "Unavailable in your area"); action removed or disabled with explanation. |
| Loading ● | Skeleton card matching final geometry (title bar, lines, media block) — dashboards/marketing grids must not reflow. |
| Error ○ | Card-level error with retry action when its data failed independently; never let one card's failure blank the page. |
| Empty ○ | Dashed-border placeholder card with icon + "Add your first…" action when card represents a creatable slot. |
| Success ○ | Confirmation card variant (check, summary, next action) for completed steps. |

### 2.5 Table (dashboard core)

| State | Rule |
|---|---|
| Default ● | Header row distinct, numeric columns right-aligned with tabular figures, row height 32–40px dense [04:GitHub Primer] [04:IBM Carbon]; sticky header on scroll; zebra striping optional, row borders default. |
| Hover ● | Row surface tint; row actions reveal on hover AND remain reachable by keyboard/touch (never hover-only actions). |
| Focus ● | Focus ring on interactive cell elements; grid pattern with arrow-key navigation only for true data grids (React Aria table depth [04:React Aria Components]), otherwise normal tab order. |
| Active/selected ● | Selected row tint + checkbox state; bulk-action bar appears with count + clear action. |
| Disabled ○ | Row-level disabled actions muted with reason tooltip; archived rows de-emphasised but readable. |
| Loading ● | Skeleton rows preserving column widths; on refresh keep old data visible with subtle progress indicator instead of blanking. |
| Error ● | Inline error banner above table + retry; partial-data state labelled honestly ("Showing cached data from 09:41"). |
| Empty ● | Two distinct empties: (a) no data yet → icon + why + create/import action; (b) no results for filter/search → "No results for…" + clear-filters action. Confusing these is a defect. |
| Success ○ | Row flash/check on inline save; toast confirms bulk operations with undo where destructive. |

Sorting: header button with `aria-sort`, direction arrow + label; filtering state visible as removable chips; pagination or virtualisation declared, never infinite mystery scroll in admin [04:IBM Carbon] [04:Ant Design] [01:Refero table/filter craft].

### 2.6 Nav (top bar, sidebar, tabs, breadcrumbs, pagination)

| State | Rule |
|---|---|
| Default ● | Current location marked by weight + indicator bar/tint + `aria-current="page"` (never colour alone). |
| Hover ● | Surface tint on item; no layout shift. |
| Focus ● | Focus ring inset so it is not clipped by nav container. |
| Active ● | Pressed step; tabs: selected tab connected to panel, `aria-selected`. |
| Disabled ○ | Muted item + reason if permission-gated ("Admins only"); prefer hiding truly irrelevant items, disabling discoverable ones. |
| Loading ○ | Skeleton nav only on first app load; route change shows progress bar, nav stays stable and usable. |
| Error ○ | Badge/count failures degrade silently to no badge — nav must never break because a count API died. |
| Empty ○ | Empty sidebar section collapses or shows one-line hint; no orphan headings. |
| Success — | N/A; navigation success = arrival + focus moved to page heading/main. |

Mobile: bottom nav ≤5 destinations, labels always visible (icon-only bottom nav fails recognition); sidebar collapses to drawer with focus trap (§3). SaaS logged-in patterns reference [01:SaaSFrame] [01:Interface Index].

### 2.7 Modal / dialog / drawer / popover

| State | Rule |
|---|---|
| Default/open ● | Title states purpose, body one task, actions bottom-right (primary last on desktop), close X with `aria-label="Close"`; scrim dims background. |
| Hover/focus/active ● | Global grammar on all controls inside; first focus = safest useful element (usually first field or Cancel for destructive). |
| Disabled ○ | Confirm disabled only with visible reason (e.g. type-to-confirm progress); otherwise validate on click and show errors. |
| Loading ● | Confirm button loading state; modal cannot be dismissed mid-commit unless operation is cancellable — say which. |
| Error ● | Errors inside modal stay inside modal, summarised at top + per-field; never close modal and toast the error behind it. |
| Empty ○ | Modal with no content is a defect; empty-list modal gets empty-state grammar. |
| Success ○ | Close + toast/confirmation in underlying page, focus returns to invoking element. |

Contracts: focus trap, Esc closes (unless destructive-in-progress), scrim click closes only non-destructive modals, scroll lock, return focus on close [04:Radix Primitives] [04:Headless UI].

### 2.8 Toast / inline alert / banner

| State | Rule |
|---|---|
| Default ● | Icon + short title + optional one-line detail + optional single action (Undo/View); enters from consistent edge, does not cover primary CTA or checkout total. |
| Hover ○ | Pause auto-dismiss timer on hover/focus. |
| Focus ● | Toast itself not focusable by default; its action button is reachable; errors that require action use inline alert/`role="alert"`, not toast-only. |
| Active ○ | Action pressed state per button grammar. |
| Disabled — | N/A. |
| Loading ○ | Progress toast for long operations with determinate progress when known ("Uploading 3 of 8"). |
| Error ● | Error toast persists until dismissed or ≥8s, includes retry where possible; critical errors never toast-only. |
| Empty — | N/A. |
| Success ● | Check + what happened ("Order placed — confirmation #…"); auto-dismiss 4–6s; Lottie success animation optional, per-asset licence check [04:LottieFiles / dotLottie]. |

Live-region rules in §3. Micro-detail delight reference [01:Design Spells] — delight never replaces information.

### 2.9 Coverage summary

8 components × 9 states = 72 cells: 51 required (●), 16 conditional (○), 5 N/A with reasons (button-empty, select-success, nav-success, toast-disabled, toast-empty). A deliverable missing a ● cell fails review.

---

## 3. Behaviour contracts (keyboard / focus / ARIA)

Authority: Radix/Base UI contracts [04:Radix Primitives] [04:Base UI], React Aria as depth bar incl. screen-reader testing and i18n [04:React Aria Components]. If a hand-rolled widget cannot meet its contract, use the primitive — do not ship a broken imitation.

### 3.1 Universal

- Every interactive element reachable and operable by keyboard alone; visible focus at all times (§1).
- Tab order = visual order; no positive `tabindex`; skip-link to main on app/marketing shells.
- Touch targets ≥44×44px on touch surfaces; dense 32px controls only in pointer-first admin with spacing compensation [04:GitHub Primer].
- Colour never the sole carrier of meaning (state, chart series, required fields, links in text).
- `prefers-reduced-motion` honoured everywhere; no essential information conveyed by animation alone.
- Names: every control has an accessible name; icon-only = `aria-label` + tooltip; decorative icons `aria-hidden="true"`.

### 3.2 Per-widget contracts

| Widget | Keyboard | Focus | ARIA |
|---|---|---|---|
| Button | Enter/Space activate | Ring on focus-visible | Native `<button>`; `aria-pressed` only for toggles; `aria-busy` while loading |
| Input | Standard editing; Esc clears search inputs | Label click focuses field | `<label for>`, `aria-describedby` → helper+error ids, `aria-invalid`, correct `autocomplete`/`inputmode` |
| Select/combobox | ↑/↓ move, Enter select, Esc close, type-ahead; Home/End first/last | Focus stays on trigger (combobox) or moves to listbox per pattern — pick one pattern, never hybrid | `role=listbox/option` or native select; `aria-expanded`, `aria-activedescendant` or roving tabindex; `aria-selected` |
| Tabs (nav) | ←/→ move, Home/End ends, activation automatic or manual (declare) | Roving tabindex: one tab stop for tablist | `role=tablist/tab/tabpanel`, `aria-selected`, `aria-controls` |
| Menu | ↑/↓, Enter, Esc, type-ahead; → opens submenu | Focus into menu on open, return to trigger on close | `role=menu/menuitem`, `aria-haspopup`, `aria-expanded` |
| Modal | Esc closes, Tab cycles inside only | Trap; initial focus per §2.7; return focus to invoker | `role=dialog`, `aria-modal="true"`, `aria-labelledby` title, background inert |
| Toast | Action reachable by Tab; Esc dismisses focused toast | Never steals focus | `role=status` polite (success/info), `role=alert` assertive only for urgent errors; live region exists in DOM before content injected |
| Table/grid | Tab through controls; arrow keys only in true grid pattern | Sticky header never traps focus | `<th scope>`, `aria-sort` on sorted header, caption or `aria-label` naming the dataset |
| Card link | Enter activates | One tab stop via stretched link | Link text names destination, not "Click here"/"Learn more" alone |

### 3.3 Focus management on state change

- Route change → focus to main heading (`tabindex="-1"`), announce page title.
- Submit with errors → focus error summary (list of links to fields), each field error linked by `aria-describedby`.
- Item deleted from list → focus to next item or list heading + toast with Undo; never drop focus to `<body>`.
- Content loaded async → announce via polite live region ("12 results loaded"), do not move focus unless user invoked a view change.

---

## 4. Icon decision tree

One icon set per product. Mixing sets is a polish defect. All candidate sets are free/open [04:Phosphor Icons] [04:Lucide] [04:Heroicons] [04:Tabler Icons] [04:Material Symbols].

```
START: What is the product's icon job?
├─ Brand-distinctive consumer/marketing product, weight-as-emphasis wanted
│  → Phosphor (MIT, ~1,512 × 6 weights thin→fill + duotone) [04:Phosphor Icons]
│    Rules: regular = default UI; bold/fill = active nav/selected; duotone = feature/marketing
│    moments only; thin/light never below 20px. (FIDALA-locked set per atlas — GRAAL itself stays set-agnostic.)
├─ Neutral product UI, shadcn stack, fastest consistency
│  → Lucide (ISC, ~2,100 outline, 24px grid, adjustable stroke) [04:Lucide]
│    Rules: stroke 2 default, 1.5 for large/marketing; never mix stroke widths in one view.
├─ Tailwind-native, small-size polish critical (16/20px dense UI)
│  → Heroicons (MIT, outline/solid/mini/micro size-specific drawing) [04:Heroicons]
│    Rules: micro 16px, mini 20px, outline 24px; solid = selected/active.
├─ Coverage gap (dashboard glyph missing everywhere else)
│  → Tabler (MIT, 5,000+) as fallback source, redrawn/restroked to match host set [04:Tabler Icons]
└─ Variable-axis system / Android-material context
   → Material Symbols (Apache-2.0, weight/fill/grade/optical-size axes) [04:Material Symbols]
```

Universal icon rules:
1. Icons support labels; they rarely replace them. Icon-only allowed only for universal actions (close, search, menu, back) + `aria-label` + tooltip.
2. Size steps: 16 inline-with-text, 20 nav/controls, 24 primary actions/marketing; optical alignment beats mathematical centring.
3. Icon + text gap 6–8px; icon colour inherits text token except semantic states (error/success/warning).
4. Status icons always paired with text (§1 error/success grammar).
5. Keep licence notices in distributed code (MIT/ISC/Apache) [04:Key limits].

---

## 5. Asset decision tree with licence gate

### 5.1 Licence gate (run before any asset enters a deliverable)

```
1. Is the source on the GRAAL free/open backbone list?
   NO  → STOP. Reference-only or exclusion (e.g. Tailwind Plus: paid, closed,
         redistribution banned [04:Tailwind UI / Tailwind Plus]; MUI X/Chakra Pro paid tiers).
   YES → 2. Licence class?
   ├─ MIT / ISC / Apache-2.0 (shadcn, Radix, Primer, Carbon, Lucide, Phosphor…)
   │    → Use; keep notices; Carbon excludes IBM brand [04:IBM Carbon].
   ├─ OFL fonts (Google Fonts mostly) → Use + self-host/subset; rename if modified
   │    with reserved name [04:Google Fonts].
   ├─ Fontshare closed families (ITF licence) → Commercial use OK; NO subset/convert/
   │    redistribute files — performance workflow differs; prefer OFL families when
   │    subsetting matters (low-end Android) [04:Fontshare] [04:Fontsource].
   ├─ CC0 (Open Peeps, Humaaans, Open Doodles) → Use freely, still record source
   │    [04:Open Peeps] [04:Humaaans] [04:Open Doodles].
   ├─ Custom free licences (unDraw, Unsplash, Pexels, Pixabay, GSAP, Lottie assets)
   │    → Check the specific bans: unDraw = no pack redistribution / competing
   │      service / AI training — recommend & use in end products, NEVER ingest as
   │      GRAAL corpus [04:unDraw]. Stock = copyright only; people/brands/trademarks
   │      NOT cleared; no standalone resale/endorsement [04:Unsplash] [04:Pexels]
   │      [04:Pixabay]. GSAP = free ≠ open, competitor restriction [04:GSAP].
   │      Lottie = per-asset check, every time [04:LottieFiles / dotLottie].
   └─ Unknown / unverifiable → STOP. Record as dead-end; do not use.
3. Record in deliverable: asset, source URL, licence, date checked. No record = no ship.
```

### 5.2 Illustration vs photo vs none, per surface

```
DASHBOARD → NONE by default. Data is the visual. Illustration only in empty states
  (unDraw recolourable scenes [04:unDraw] or CC0 doodles [04:Open Doodles]),
  single accent colour matching tokens, never stock-photo dashboards.
CHECKOUT → NONE decorative. Trust assets only: payment marks (official assets, unmodified),
  security/returns microcopy with small icons. Photos of product being bought = real
  product imagery, honest totals beside it [01:Shopify checkout guide].
MARKETING → Decide by claim type:
  ├─ Real people/places/product proof → PHOTO (Unsplash/Pexels direction & cropping
  │   exemplars [04:Unsplash] [04:Pexels]); check people/brand clearance; art-direct
  │   crop, duotone/overlay for brand cohesion; never generic handshake stock.
  ├─ Abstract concept / warmth / empty-state system → ILLUSTRATION (Open Peeps/Humaaans
  │   character systems for warm brands [04:Open Peeps] [04:Humaaans]; unDraw for
  │   product scenes [04:unDraw]); recolour to token palette; one style per product.
  └─ Type-led / restraint direction → NONE (Httpster/SiteInspire/Minimal Gallery
      counterweight [01:Httpster] [01:SiteInspire] [01:Minimal Gallery]);
      typography + spacing carry the design.
ONBOARDING/EMPTY/SUCCESS → Illustration or Lottie, one system, licence-gated (§5.1).
```

Fonts as assets: Google Fonts curated pairings + self-host via Fontsource for performance [04:Google Fonts] [04:Fontsource]; Fontshare display families for marketing voice where licence limits acceptable [04:Fontshare]. System-font-only output was a pilot polish cap — a deliberate pairing is required unless performance budget forbids it, with the reason recorded.

Motion as asset: Motion (MIT) recipes default [04:Motion]; Carbon curves for enterprise [04:IBM Carbon]; GSAP only for marketing scroll work with licence note [04:GSAP]; every recipe ships reduced-motion fallback (§1).

Component-source gate mirrors asset gate: shadcn/Radix/Base UI/React Aria/Primer/Carbon/Tailwind core = backbone [04:shadcn/ui] [04:Tailwind CSS]; Mantine/Chakra/Ant/MUI core = usable with paid-tier awareness [04:Mantine] [04:Chakra UI] [04:Ant Design] [04:MUI Material UI]; daisyUI theme taxonomy reference [04:daisyUI]; Tailwind Plus = exclusion record only.

---

## 6. Exemplar annotation method

### 6.1 The law

> **Link + annotate + learn. Never copy** screenshots, assets, branding, copy, or layouts pixel-for-pixel into GRAAL or products. Check terms before any reuse. Paid libraries are reference only — GRAAL distils patterns, it does not depend on paid search at runtime. [01:Honest limits]

Concept-bias warning: Dribbble/Behance/Awwwards skew concept/spectacle with invented data and missing states [01:Dribbble] [01:Awwwards]; always cross-check against shipped-product libraries (Mobbin, Refero, Page Flows) before extracting a rule [01:Mobbin] [01:Refero] [01:Page Flows (incl. Screenlane)]. Dead sources stay recorded as deaths (Screenlane merged July 2024, UX Archive reportedly dead [01:Screenlane] [01:UX Archive]) — no zombie citations.

### 6.2 Annotation record (one per exemplar studied)

```md
## [Surface] — [Pattern name]
- Source: name + URL (link only) · Date viewed · Access tier (free preview/paid)
- Surface & context: dashboard/checkout/marketing; user job in one sentence
- What works (evidence): hierarchy order, values observed (sizes/spacing/density),
  sequence of steps, state handling visible, microcopy moves
- Why it works: principle named (e.g. field reduction, delta-chip scanning,
  5-second hero clarity) + source of principle if research-backed
- Extract as rule: the GRAAL rule in imperative form, with numbers where observed
- Do NOT extract: branding, copy, imagery, proprietary layout signature
- Anti-pattern twin: what the weak version looks like (taste calibration pair)
- Applies when / not when: context judgement (density vs distinctiveness vs trust)
- Pilot metric it should move: rubric dimension
```

Teardown language model: wins/fails/fixes reasoning [01:Built for Mars / UX Bites]. Process model: Behance research→wireframe→final case structure [01:Behance]. Micro-detail capture: Design Spells [01:Design Spells]. Component-variant capture: Collect UI / Interface Index [01:Collect UI] [01:Interface Index].

### 6.3 What to extract per surface

**Dashboard** — teachers: Refero (hierarchy, table/filter craft, microcopy search) [01:Refero], SaaSFrame/Interface Index (logged-in SaaS patterns) [01:SaaSFrame] [01:Interface Index], live public dashboards Plausible/Umami/Fathom/Grafana (subtraction, KPI row + chart, density) [01:Plausible/Umami/Fathom/Grafana public dashboards], dashboard examples study (answer vs wall of numbers) [01:Dashboard examples study], Mobbin flows [01:Mobbin].
Extract: KPI hierarchy order (answer first, evidence second), delta-chip format, density calibration (row height, type sizes), filter/search placement, empty/error/loading handling, table craft (§2.5), nav structure (§2.6). Reject: decorative charts, vanity metrics, colour-as-decoration.

**Checkout** — teachers: Baymard examples/research (7,500+ steps, field reduction, friction rules) [01:Baymard Institute examples], Page Flows annotated journeys (step sequencing, transitions, friction points) [01:Page Flows (incl. Screenlane)], Cartylabs Shopify examples (summary/total placement) [01:Cartylabs], LiftArchive A/B evidence [01:LiftArchive], Shopify guide (express checkout, visible total, pickup/delivery) [01:Shopify checkout guide], Refero/Mobbin checkout flows [01:Refero] [01:Mobbin].
Extract: field count and order, total-display honesty (final total before payment, no new fees at review), CTA naming, error/recovery behaviour, guest/express paths, trust microcopy placement, step sequencing. Reject: forced account creation, surprise costs, dark-pattern urgency. Evidence over taste: prefer LiftArchive/Baymard-measured rules to gallery opinion.

**Marketing** — teachers: Awwwards + Recent/Godly (ceiling, art direction, motion — with overdesign warning) [01:Awwwards] [01:Recent (formerly Godly)], Land-book (hero/pricing/section structure) [01:Land-book], Lapa Ninja / One Page Love / Landingfolio (section patterns at volume, narrative flow) [01:Lapa Ninja] [01:One Page Love] [01:Landingfolio / Landing Love], SaaSpo (SaaS messaging structure) [01:SaaSpo], Httpster/SiteInspire/Minimal Gallery (restraint counterweight) [01:Httpster] [01:SiteInspire] [01:Minimal Gallery], Dribbble (visual direction only) [01:Dribbble].
Extract: hero claim structure and 5-second clarity, section sequence, type scale contrast, one distinctive device per page, pricing-table honesty, motion purpose. Reject: spectacle that hides the offer, template sameness, stock-photo filler (§5.2).

### 6.4 From annotation to GRAAL payload

Annotation → rule with numbers → enters brain/skill payload only after: (1) cross-check in ≥2 shipped sources or 1 research source, (2) licence gate (§5.1) confirms pattern-level learning is permitted (patterns yes, assets no), (3) anti-pattern twin recorded, (4) pilot metric named. Unannotated screenshots in a folder = collection, not intelligence — the exact Wave-1 diagnosis failure.

---

## 7. Review checklist (ship gate)

- [ ] All ● cells in §2 specified for every component used; ○/— justified
- [ ] Keyboard-only walkthrough passes; focus visible throughout (§3)
- [ ] Empty/loading/error states exist for every data surface; two table-empties distinguished
- [ ] One icon set, rules in §4 followed; icon-only controls labelled
- [ ] Every asset passed licence gate §5.1 with source/licence/date recorded
- [ ] Exemplar influence traceable to annotation records (§6.2), zero copied assets/copy
- [ ] Reduced-motion fallbacks present; colour never sole meaning carrier
