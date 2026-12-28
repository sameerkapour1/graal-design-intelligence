# GRAAL Motion + Taste Recipe — Wave 2 P0 Distillation

Sources: Wave 2 atlas `research/data-collect/wave2/02-motion.md` [M1–M24] and `03-taste.md` [T1–T30], verified live 2026-12-28. This replaces Wave 1's ⚠️ unverified motion defaults. Paid-book sources are cite-only; CC BY-NC-ND sources (Rams, Laws of UX site) are paraphrased/linked, never copied [T23][T24].

---

## PART A — MOTION

### A1. Duration tokens (GRAAL default scale)
Backbone: IBM Carbon scale, cross-checked against Material 3 ladder and Atlassian [M1][M2][M3].

| Token | Value | Use |
|---|---|---|
| `motion.instant` | 0ms | Focus ring, reduced-motion state [M3] |
| `motion.micro` | 70ms | Button/toggle micro-feedback (Carbon fast-01) [M1] |
| `motion.fast` | 110ms | Fades, pressed state, quick exit (Carbon fast-02; Atlassian xshort 100ms) [M1][M3] |
| `motion.small` | 150ms | Small expansion, popup enter, emphasised hover (Carbon moderate-01) [M1][M3] |
| `motion.medium` | 240ms | Expansion, toast, modal/sheet enter floor (Carbon moderate-02) [M1] |
| `motion.large` | 400ms | Large expansion, page transition — **productive ceiling** (Carbon slow-01) [M1][M23] |
| `motion.dim` | 700ms | Background dimming only, never content (Carbon slow-02) [M1] |

Component recipes:
- Press/hover feedback: **70–150ms** [M1][M3][M18]
- Dropdown/popover: enter **150–240ms**, exit **100–150ms** [M1][M18]
- Modal/sheet: enter **240–300ms**, exit **150–200ms** (NN/g modal in 200–300 / out 200–250; Apple sheet 250–350) [M4][M6]
- Navigation/page: **300–400ms**; full-screen expressive max **600ms** [M3][M4][M23]
- **Routine hard cap 500ms**; >500ms simple = sluggish, >800ms flag [M4][M6]
- Sole exception: staged chart/data-story transitions **~1.25s**, staged not single-tween, because comprehension beats speed there [M8]

### A2. Easing tokens
| Token | Curve | Use |
|---|---|---|
| `ease.enter` | `cubic-bezier(0,0,0.38,0.9)` Carbon productive entrance [M1] | Elements entering |
| `ease.enter.emphasized` | `cubic-bezier(0.05,0.7,0.1,1)` M3 emphasized-decelerate [M2] | Significant entrances |
| `ease.exit` | `cubic-bezier(0.2,0,1,0.9)` Carbon productive exit [M1] | Elements leaving |
| `ease.standard` | `cubic-bezier(0.2,0,0.38,0.9)` Carbon productive standard [M1] | On-screen moves |
| `ease.expressive` | `cubic-bezier(0.4,0.14,0.3,1)` Carbon expressive [M1] | Rationed significant moments only |
| `ease.hero` | `cubic-bezier(0.16,1,0.3,1)` easeOutExpo, current easings.net yml pinned [M22] | Marketing entrances |

Rules:
- **Exit = 60–70% of enter duration** (M3 recipes: 400 enter / 200 exit; Atlassian exit = enter −50/−100ms) [M2][M3][M11]
- Ease-out enters, ease-in exits, ease-in-out on-screen; **linear banned except loops/progress** [M6][M24]
- Two registers: **productive = task default; expressive = rationed** — one expressive moment per flow, the motion novelty budget [M1]

### A3. Frequency law (the dashboard/checkout protector)
- **Triggered dozens of times a day → under 150ms**, often 0–50ms (Atlassian) [M3]
- Avoid motion on frequent interactions entirely where feedback suffices (Apple) [M4]
- Respond on **pointer-down**, not release; feedback ≤100ms feels instant, ~1s holds flow, 1–10s needs indicator, ≥10s needs determinate progress + estimate [M4][M7]
- Doherty threshold: response toward **400ms** boosts productivity disproportionately [M7][T22]

### A4. Springs (gesture-driven only)
- Default: damping **1.0** (no overshoot), response **0.35–0.4** [M4]
- Sheet/drawer with momentum: damping **0.8**, response **0.3**; bounce ≤**0.15** routine, >0.4 exaggerated [M4]
- Interruptible/redirectable mid-flight; animate from presentation value; inherit gesture velocity [M4]
- Spatial vs effects spring split noted, verify official M3 before hard-coding values [M5]

### A5. Choreography
- Stagger step **30–40ms/item** (large cards 60–80ms; >100ms = lag), cap index `min(i,6)`, total added delay ≤300ms, total sequence ≤500ms [M14–M17]
- Item rise 6–8px, 250–300ms, ease-out; exits unstaggered (or 10–15ms reversed) [M14]
- First appearance + viewport items only; **never stagger on re-render**; reduced-motion collapses delay to 0 [M14]
- Hero choreography: section offset 90–100ms, per-word ~80ms, once per visit [M18]
- Follow-through offset **30–50ms** container→content; one primary motion at a time (staging) [M10]
- Honesty: no controlled study behind 30–50ms stagger — craft heuristic; the total cap is the firm number [M14]

### A6. Loading states
- <200ms: show nothing (delay indicator ~200ms to avoid flicker) [M9]
- 200ms–1s: subtle/delayed indicator; 2–10s: spinner for one module, skeleton for full page; >10s: percent-done + estimate + cancel [M7][M9]
- Skeleton honesty: perceived-wait benefit is contested (Viget n=136: skeleton felt *slower*); reliable benefit = layout stability, geometry must match exactly, CLS ≤0.1 [M9]
- Shimmer cycle **1.5–2.0s** if used [M9]

### A7. Reduced motion (hard QA gate)
- WCAG 2.3.1: ≤3 flashes/sec; 2.2.2: auto-moving >5s needs pause/stop/hide; 2.3.3: interaction motion disableable [M19]
- Tier 1 **remove**: parallax, large slides, big zoom/scale, 3D spin, auto carousels/marquees, scroll hijack [M19]
- Tier 2 **soften**: movement → opacity fade **≤200ms** (600ms slide → 150ms crossfade) [M19]
- Tier 3 **keep**: opacity/colour/focus fades, essential loaders [M19]
- Global safety net under `prefers-reduced-motion: reduce`: duration **0.01ms** (not 0, preserves transitionend), iteration-count 1, scroll-behavior auto; prefer no-preference opt-in [M19]
- Gate: every transform animation ships a reduced branch or fails QA [M19]

### A8. Banned in productive UI
Linear easing (non-loop) [M6]; anticipation and squash/stretch (add latency, cartoon register) [M10]; exaggeration [M10]; parallax [M19]; motion as sole information carrier [M4]; stagger on re-render [M14]. GRAAL sides with the critical Disney translation over permissive adaptations where they conflict [M10][M11].

---

## PART B — TASTE

### B1. Taste rubric (adapted Awwwards 40/30/20/10)
Jury evidence: Design 40 / Usability 30 / Creativity 20 / Content 10 — **novelty is only 20%**, design+usability = 70% [T10][T11]. GRAAL adaptation per surface:

| Dimension | Marketing | Dashboard | Checkout |
|---|---|---|---|
| Design (craft, typographic system, composition) | 40 | 35 | 30 |
| Usability (task success, familiarity, speed) | 30 | 45 | 40 |
| Creativity (distinctiveness, one memorable move) | 20 | 5 | 0 |
| Content/trust (clarity, honesty, proof) | 10 | 15 | 30 |

Rationale: pilot lesson encoded — dashboard=familiarity, checkout=trust, marketing=distinctiveness; creativity budget spent on **one element only**. Typographic *system*, not typeface choice, is what juries reward [T11]. Split UI vs UX vs innovation when scoring, per CSSDA model [T13]; add coherence/polish/responsiveness per Apple Design Awards [T14].

### B2. Absolute quality-bar anchors (owner vote calibration)
- **6 = template** (competent, interchangeable)
- **7 = system** (consistent, intentional, shippable)
- **8 = every frame composed** (hierarchy, spacing, states all deliberate)
- **9 = inevitable** (nothing to add/remove; bolted-on effects punished) [T12]
- Below 7 = "way too weak" zone; GRAAL target ≥8 on hero/primary surfaces, ≥7 everywhere. Honourable-mention floor ≈6.5 in jury terms [T10].

### B3. Critique protocol (critique ≠ taste)
1. **Goals before pictures** — state user, task, surface context; critique tests against goals, decides nothing alone [T3][T6]
2. **5-second scan** — what is this, what's primary, what's the action? Fail = hierarchy defect [T3]
3. **Squint/blur test** — hierarchy must survive blur; F-pattern scanning = failure symptom, redesign scan path with headings/contrast [T26][T27]
4. **Heuristic pass scored /40** — Nielsen heuristics 0–4 each + cognitive-load check [T3][T4]
5. **Laws pass** — Jakob (familiarity), Fitts, Hick, Miller, Von Restorff (one standout), Peak-End, Doherty 400ms [T22]
6. **Signifier audit** — screens succeed on signifiers, not hidden affordances; conventions over hidden gestures [T20][T21]
7. **Ethics gate** (B5) [T16][T18]
8. **Findings format**: location + problem + severity (P0/P1/P2) + concrete fix with values + effort [T5]
9. **Layer order** (Zhuo): valuable → easy → joyful; name the problem, not the solution [T30]

### B4. Hierarchy tests (Refactoring UI + Gestalt)
- Taste = decision management: constrained scales, hierarchy by **weight/colour before size**, de-emphasise competitors instead of emphasising everything [T1]
- Start with the feature, not the layout; too much whitespace first, then remove; one primary action [T2]
- Greyscale-first check; label-removal test (if labels carry hierarchy, design isn't) [T1]
- Gestalt: proximity is strongest grouping — spacing before boxes/dividers; common region, connectedness, figure-ground [T25]
- Rams self-audit (paraphrased): useful, understandable, unobtrusive, honest, thorough, as little design as possible [T24]
- Senior judgement = decision distance: killed darlings, hypothesis→experiment→learning, metric-linked choices; extract method from portfolios, not facts [T28][T29]

### B5. Ethics gate (checkout trust protector)
- Manipulation Matrix test before any habit mechanic: would we use it ourselves, does it materially improve the user's life? Facilitator = pass; Dealer = reject [T16][T17]
- Deceptive-pattern reject-on-sight: sneaking, hidden costs, hard-to-cancel, fake urgency/scarcity, confirm-shaming, disguised ads — each with honest alternative [T18][T19]
- Scale evidence: 1,818 instances across ~11k sites (Mathur 2019) — this is industry-normal, GRAAL refuses it anyway [T18]

### B6. Perception honesty rules
- Aesthetic-usability effect is real but **small and conditional**; judgement fades with use and money at stake — beauty is never usability proof [T7][T8]
- First judgement forms in ~50ms; perceived aesthetics correlate with perceived usability (r≈0.59–0.71) without moving actual usability [T9]
- Implication: invest in first-screen craft for marketing; invest in task proof for checkout/dashboard. Never let polish mask a broken flow in critique [T7]

---

## Ship gate (motion + taste)
- [ ] All durations from A1 tokens; routine ≤500ms; exit 60–70% of enter
- [ ] Frequency law applied: dozens/day interactions ≤150ms
- [ ] Reduced-motion branch for every transform; ≤3 flashes/sec; auto-motion pausable
- [ ] Loading state chosen by expected wait (A6), skeleton geometry exact
- [ ] Rubric scored per surface weights (B1); anchor ≥7, primary ≥8 (B2)
- [ ] Critique protocol run in order, findings in P0/P1/P2 + values format (B3)
- [ ] Ethics gate passed; zero deceptive patterns (B5)
