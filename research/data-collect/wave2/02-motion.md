# GRAAL Data Collect Wave 2 — Motion Craft Values

Verified live via browser.search 2026-12-28. Purpose: replace Wave 1's ⚠️ unverified motion defaults with sourced exact values.
Capture format: Name | URL (verbatim from search) | Exact values | Extraction target | Access/Licence | Priority

## A. Design-system token systems (P0 backbone)

### 1. IBM Carbon Motion (official)
- URL: https://v10.carbondesignsystem.com/guidelines/motion/overview/
- Durations: fast-01 **70ms** (button/toggle micro), fast-02 **110ms** (fades), moderate-01 **150ms** (small expansion), moderate-02 **240ms** (expansion/toast), slow-01 **400ms** (large expansion), slow-02 **700ms** (background dimming only)
- Easing productive: standard `cubic-bezier(0.2,0,0.38,0.9)`, entrance `(0,0,0.38,0.9)`, exit `(0.2,0,1,0.9)`
- Easing expressive: standard `(0.4,0.14,0.3,1)`, entrance `(0,0,0.3,1)`, exit `(0.4,0.14,1,1)`
- Two registers: productive = task default; expressive = rationed significant moments. Duration scales non-linearly with distance/size.
- Access: free docs; code Apache-2.0. Priority P0. Extraction: GRAAL default duration scale + register rule.

### 2. Material Design 3 motion tokens
- URL: https://github.com/danieldevfull/material-design-3-skill/blob/HEAD/material-design-3/references/motion.md (token mirror; re-verify m3.material.io before hard-coding)
- Durations: short1–4 **50/100/150/200ms**, medium1–4 **250/300/350/400ms**, long1–4 **450/500/550/600ms**, extra-long1–4 **700/800/900/1000ms**
- Easing: standard `(0.2,0,0,1)`, standard-decelerate `(0,0,0,1)`, standard-accelerate `(0.3,0,1,1)`, emphasized-decelerate `(0.05,0.7,0.1,1)`, emphasized-accelerate `(0.3,0,0.8,0.15)`, linear `(0,0,1,1)`
- Recipes: emphasized 500ms on-screen, emphasized-decelerate 400ms enter, emphasized-accelerate 200ms exit; standard 300/250/200ms utility equivalents. Exit ≈ 50–67% of enter.
- M3 Expressive (2025): spring physics for component state; easing retained for transitions.
- Access: free docs, Apache-2.0 code. P0. Extraction: enter/exit asymmetry + duration ladder cross-check vs Carbon.

### 3. Atlassian Motion (official, early access)
- URLs: https://atlassian.design/foundations/motion · https://atlassian.design/foundations/motion/applying-motion
- Durations: instant **0ms** (focus), xxshort **50ms** (list hover), xshort **100ms** (pressed/quick exit), short **150ms** (emphasised hover/popup enter), medium **200ms** (modal/flag exit), long **250ms** (modal/flag enter), xlong **400ms** (page), xxlong **600ms** (onboarding/full-screen)
- Easing: out-bold `(0,0.4,0,1)`, inout-bold `(0.4,0,0,1)`, in-practical `(0.6,0,0.8,0.6)`, out-practical `(0.4,1,0.6,1)`
- Rules: exit = entrance −50/−100ms; "triggered dozens of times a day → under 150ms"; reduced-motion = off/instant.
- Access: free docs, Apache-2.0 tokens. P0. Extraction: frequency rule + semantic bundle naming (motion.popup.enter).

### 4. Apple HIG Motion + springs
- URLs: https://github.com/lightscape-jm/swiftui-hig-audit/blob/HEAD/rules/07-motion-animation.md (HIG-derived audit; official: developer.apple.com HIG motion) · https://agskills.dev/AgentsORG/design-engineering/design-engineering?file=references%2Fmotion%2Fspring-animations.md · https://skillmd.com/skills/jodybrewster/apple-design
- Durations: micro **100–200ms**, sheet/modal **250–350ms**, list insert/delete **200–300ms**, navigation **300–350ms**, complex/full-screen **300–500ms**; <100ms jarring, >500ms simple = sluggish, >800ms flag.
- Springs: damping ratio 1.0 = critically damped, no overshoot (default); response ≈ seconds to target. Shipped pairs (damping/response): move/PiP **1.0/0.4**, rotation **0.8/0.4**, sheet/drawer **0.8/0.3**. Bounce: ~15% organic, ~30% noticeably bouncy, >40% exaggerated; bounce 0 most versatile. Motion-library form: spring duration 0.35 bounce 0 settle; bounce 0.1–0.3 only with gesture momentum.
- Principles: respond on pointer-down; interruptible/redirectable mid-flight; animate from presentation value; inherit gesture velocity; avoid motion on frequent interactions; never sole carrier of information.
- Access: HIG free to read, cite-only. P0. Extraction: spring defaults + interruptibility law.

### 5. M3 Expressive spring tokens (via token-encoding research)
- URL: https://github.com/atebit/ai-product-design-resources/blob/HEAD/docs/research/prototype-construction/15-responsive-viewport-and-motion-in-the-file.md
- Spatial springs damping/stiffness: fast **0.9/1400**, default **0.9/700**, slow **0.9/300**; effects springs damping **1.0**, stiffness **3800/1600/800**. DTCG cubicBezier/duration token types noted.
- P1 (verify official before payload). Extraction: spatial vs effects spring split.

## B. Timing research / perception limits

### 6. NN/g animation duration (via secondary syntheses)
- URLs: https://brainy.ink/paper/motion-design-principles · https://neodrop.ai/post/toAQNMjYS7Z · https://lyoraeth.art/writing/how-many-milliseconds-an-interface-actually-needs
- Working range **100–500ms**; toggle/checkbox ~**100ms**; modal/substantial **200–300ms**; large-screen move **400–500ms** (400 already very slow); 500ms+ = drag. Exit shorter: modal in 300 / out 200–250ms. Ease-out enters, ease-in exits, ease-in-out on-screen moves; linear banned except loops/progress.
- P0. Extraction: GRAAL ceiling law (productive ≤400ms, hard cap 500ms routine).

### 7. Nielsen response-time limits + Doherty threshold
- URLs: https://github.com/eneryleen/ai-web-design-codex/blob/HEAD/01-ux-fundamentals/interaction-design-and-states.md · https://github.com/andrew-shwetzer/human-experience/blob/HEAD/ux-research.md
- **≤100ms** instant/direct manipulation; **~1s** flow holds; **1–10s** spinner/skeleton; **≥10s** determinate progress + estimate. Doherty: 2000→400ms response boosted productivity disproportionately. Visual perception ~200–250ms (Model Human Processor).
- P0. Extraction: feedback/loading thresholds.

### 8. Animated data transitions research (Heer & Robertson)
- URL: https://neodrop.ai/post/toAQNMjYS7Z
- Staged transitions **1.25s** (exp.1), up to ~2s, beat static for chart-change comprehension (24 participants, p<0.001). Exception to 500ms ceiling: data-story changes user must read.
- P1. Extraction: dashboard chart-transition exception, staged not single tween.

### 9. Loading pattern evidence (skeleton vs spinner)
- URLs: https://theplusaddons.com/blog/skeleton-loading-screen/ · https://builder.aws.com/content/3M2CqltW6KlyigfOOolCKaohj0D · https://adamarant.com/en/blog/skeleton-screen-vs-spinner-vs-progress-bar-chosen-by-wait-time · https://github.com/intense-visions/harness-engineering/blob/HEAD/agents/skills/codex/design-loading-patterns/SKILL.md
- NN/g: indicator >~1s; spinner (looped) **2–10s** one module; skeleton full-page <10s; percent-done >10s; loop <1s distracts.
- Viget 2017 (n=136): skeleton perceived wait **2.82s** vs spinner 2.41s vs blank 2.29s; "loaded quickly" 59% vs 74% — skeleton perceived-speed claim contested; reliable benefit = layout stability (CLS ≤0.1), geometry must match exactly.
- Shimmer cycle **1.5–2.0s** (LinkedIn ~1.8s, YouTube ~1.5s, secondary claim); delay indicator ~**200ms** to avoid flicker; <100–200ms show nothing.
- P0. Extraction: loading decision tree by expected wait; honesty flag on skeleton claims.

## C. Disney principles → UI translation

### 10. Twelve principles applied to interfaces (critical translation)
- URL: https://movin.design/blog/twelve-principles-of-animation-for-interfaces/
- Transfers unchanged: slow-in/out (=easing), timing, staging (one primary motion), follow-through (**30–50ms** container/content offset), solid drawing. With translation: arcs (shared elements), secondary action (rationed), appeal=coherence. Mostly does NOT transfer: squash/stretch, anticipation (adds latency), exaggeration.
- P0. Extraction: anti-pattern list — anticipation/squash banned in productive UI.

### 11–13. Disney UI adaptations (supporting)
- URLs: https://saurabhyadav.design/blog/animation-principles-web-design/ · https://skillmd.com/skills/mshadmanrahman/animation-principles · https://github.com/taylorwaddell/design-vault/blob/HEAD/04-Prototyping/Animation-Principles.md
- Values: stagger/follow-through **30–50ms/item**; exit **60–70%** of enter; standard curve `(0.4,0,0.2,1)` (Material legacy), enter `(0,0,0.2,1)`, exit `(0.4,0,1,1)`; dropdown 200–300ms ease-out; anticipation shrink 2–3%/5px (use sparingly — conflicts with #10, GRAAL sides with #10 for productive).
- P1. Extraction: corroboration + conflict recorded.

## D. Choreography: stagger

### 14–17. Stagger arithmetic (convergent)
- URLs: https://movin.design/blog/staggering-lists-without-making-them-slow/ · https://ui.astabyte.com/blog/stagger · https://design.abizvo.com/library/staggered-animation · https://design.airframeacademy.app/reference/staggered-animation
- Step **20–50ms/item** (default 30–40ms); large cards 60–80ms; >100ms = lag. Cap staggered items **5–8** (index clamp `min(i,6)`), total added delay ≤~**300ms**, total sequence ≤~**500–600ms**. Item rise 6–8px, 250–300ms, ease-out `(0.33,1,0.68,1)`/`(0.16,1,0.3,1)`. Exits: no stagger (or 10–15ms reversed). First appearance only; viewport items only; reduced-motion collapses delay to 0. No controlled study behind 30–50ms — craft heuristic, total is the firm number.
- P0. Extraction: stagger recipe + cap formula.

### 18. Design-engineering stagger/spring skill
- URL: https://agskills.dev/AgentsORG/design-engineering/design-engineering?file=references%2Fmotion%2Fstagger-choreography.md
- Sweet spot **30–80ms**, product cap 5 items (~300ms budget), hero sections offset **90–100ms** (per-word ~80ms), once-per-visit hero step 100–150ms on 500–600ms entrances. Press feedback scale 0.97, 160ms, ease `(0.23,1,0.32,1)`; popover 200ms `(0.16,1,0.3,1)`.
- P1. Extraction: marketing-hero choreography values.

## E. Reduced motion / accessibility (hard gate)

### 19–21. Reduced-motion tiering + WCAG
- URLs: https://www.skillopedia.ai/skills/accessible-animation · https://code-sprout.laxmi.solutions/css/css-accessible-motion · https://www.uiuxatlas.com/lessons/accessibility/motion-animation-and-sensory-accessibility/
- WCAG: **2.3.1** (A) ≤3 flashes/sec; **2.2.2** (A) auto-moving >5s needs pause/stop/hide; **2.3.3** (AAA) interaction motion disableable unless essential.
- Tier 1 remove: parallax, large slides, zoom/scale large, 3D spin, auto carousels/marquees, scroll hijack. Tier 2 soften: movement → opacity fade **≤200ms** (e.g. 600ms slide → 150ms crossfade). Tier 3 keep: opacity/colour/focus fades, essential loaders.
- Global safety net: `animation/transition-duration:0.01ms !important; iteration-count:1; scroll-behavior:auto` under `prefers-reduced-motion: reduce` (0.01ms not 0 to preserve transitionend). Prefer no-preference opt-in pattern.
- P0. Extraction: QA gate — every transform animation needs reduced branch.

## F. Easing curve library

### 22. easings.net (source data)
- URL: https://github.com/ai/easings.net/blob/c03a8ddb/src/easings.yml
- Current yml: easeOutQuart `(0.25,1,0.5,1)`, easeInOutQuart `(0.76,0,0.24,1)`, easeOutExpo `(0.16,1,0.3,1)`, easeInExpo `(0.7,0,0.84,0)`, easeInOutExpo `(0.87,0,0.13,1)`.
- ⚠️ Conflict: older easings.net copies circulate different values (easeOutQuart `(0.165,0.84,0.44,1)`, easeOutExpo `(0.19,1,0.22,1)`) — GRAAL pins the current repo yml values above.
- Access: open source. P1. Extraction: expressive/marketing curve palette beyond system tokens.

### 23. Motion canon synthesis (cross-system)
- URL: https://github.com/cgallic/design-os/blob/HEAD/design_os/canon/motion-design.md
- Convergent rules: Carbon floor micro 70–120ms; Material ceiling >400ms too slow; blocking transition ≤400ms desktop productive, full-screen ≤600ms, dimming ≤700ms, absolute cap 1000ms; Material legacy mobile 300ms standard / 225 enter / 195 exit / 375 full-screen.
- P1 (secondary synthesis, values cross-checked vs #1/#2). Extraction: ceiling/floor law.

### 24. Nubisco motion (Carbon-derived implementation)
- URL: https://docs.nubisco.io/ui/principles/motion/style
- Scale 70/110/150/240/400ms + loop 900–2000ms; below 70ms causality lost, above 150ms control laggy under pointer; linear for loops only.
- P2 corroboration.

## GRAAL default motion recipe (distilled, replaces ⚠️ defaults)
- Durations: micro/press **70–110ms** · hover/fade **110–150ms** · dropdown/popover enter **150–240ms**, exit **100–150ms** · modal/sheet enter **240–300ms**, exit **150–200ms** · page/large **400ms max productive** (600 full-screen expressive) · dimming ≤700ms · routine hard cap **500ms**.
- Easing: enter decelerate Carbon `(0,0,0.38,0.9)` or M3 emphasized-decelerate `(0.05,0.7,0.1,1)`; exit accelerate `(0.2,0,1,0.9)`; on-screen standard `(0.2,0,0.38,0.9)`; expressive rationed `(0.4,0.14,0.3,1)`. Exit = 60–70% of enter duration.
- Frequency law: dozens/day → ≤150ms, often 0–50ms. Novelty/expressive budget: one moment per flow.
- Springs (gesture/drag/sheet): damping 1.0/response 0.35–0.4 default, 0.8/0.3 sheet with momentum; bounce ≤0.15 routine.
- Stagger: 30–40ms step, cap index 6, total ≤500ms, first-appearance only, exits unstaggered.
- Loading: <200ms nothing; 200ms–1s subtle/skeleton-delayed; 2–10s spinner module/skeleton page (geometry-exact); >10s determinate + estimate + cancel. Shimmer 1.5–2s.
- Reduced motion: Tier1 removed, Tier2 fade ≤200ms, Tier3 kept; 0.01ms global net; ≤3 flashes/sec; auto-motion >5s pausable.
- Banned productive: linear (non-loop), anticipation, squash/stretch, parallax, stagger on re-render, motion as sole information carrier.
