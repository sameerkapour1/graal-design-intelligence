---
name: motion
description: Design purposeful interface motion, micro-interactions, transitions, and animation systems that clarify causality and hierarchy while respecting performance, accessibility, and reduced-motion preferences.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
---

# Motion Design

> Evidence base: `research/data-collect/wave2/distilled/motion-taste-recipe.md`
> Part A, distilled from Wave 2 atlas `02-motion.md` [M1–M24], verified live
> 2026-12-28. This replaces Wave 1's unverified motion defaults. Bracketed
> codes below trace every number to that distillation; do not invent a
> duration or curve that is not in these tables without naming a new source
> and a test.

## Principle

Motion must communicate something: state change, spatial relationship,
continuity, feedback, hierarchy, or delight that fits the product. If it does
not improve understanding or emotional fit, remove it.

Two registers, never mixed by accident [M1]:

- **Productive** — the task default. Fast, quiet, interruptible. Dashboards,
  checkout, forms, and anything repeated live here.
- **Expressive** — rationed. **One expressive moment per flow** (the motion
  novelty budget). Marketing entrances and genuinely significant moments
  only. If everything is expressive, nothing is — and the task pays for it.

State changes must be understandable **without** motion. Motion is never the
sole information carrier [M4].

## Duration tokens (exact — use these, not vibes)

Backbone: IBM Carbon scale, cross-checked against Material 3 and Atlassian
[M1][M2][M3].

| Token | Value | Use |
|---|---|---|
| `motion.instant` | 0ms | Focus ring, reduced-motion state [M3] |
| `motion.micro` | 70ms | Button/toggle micro-feedback (Carbon fast-01) [M1] |
| `motion.fast` | 110ms | Fades, pressed state, quick exit (Carbon fast-02; Atlassian xshort 100ms) [M1][M3] |
| `motion.small` | 150ms | Small expansion, popup enter, emphasised hover (Carbon moderate-01) [M1][M3] |
| `motion.medium` | 240ms | Expansion, toast, modal/sheet enter floor (Carbon moderate-02) [M1] |
| `motion.large` | 400ms | Large expansion, page transition — **productive ceiling** (Carbon slow-01) [M1][M23] |
| `motion.dim` | 700ms | Background dimming only, never content (Carbon slow-02) [M1] |

### Component recipes

| Component / event | Enter | Exit | Source |
|---|---|---|---|
| Press / hover feedback | 70–150ms | 70–110ms | [M1][M3][M18] |
| Dropdown / popover | 150–240ms | 100–150ms | [M1][M18] |
| Modal / sheet | 240–300ms | 150–200ms | NN/g modal in 200–300 / out 200–250; Apple sheet 250–350 [M4][M6] |
| Toast | 240ms (`motion.medium`) | 110–150ms | [M1] |
| Navigation / page transition | 300–400ms | — | [M3][M4][M23] |
| Full-screen expressive transition | max 600ms | 60–70% of enter | [M3][M4][M23] |
| Staged chart / data-story transition | ~1.25s, staged not single-tween | — | Sole >500ms exception: comprehension beats speed [M8] |

Hard caps:

- **Routine hard cap 500ms.** A simple transition over 500ms feels sluggish;
  over 800ms is a defect to flag, not a style choice [M4][M6].
- `motion.dim` (700ms) is for background dimming only — never put content
  the user is waiting to read on a 700ms tween [M1].

## Easing tokens (exact curves)

| Token | Curve | Use |
|---|---|---|
| `ease.enter` | `cubic-bezier(0,0,0.38,0.9)` | Elements entering — Carbon productive entrance [M1] |
| `ease.enter.emphasized` | `cubic-bezier(0.05,0.7,0.1,1)` | Significant entrances — Material 3 emphasized-decelerate [M2] |
| `ease.exit` | `cubic-bezier(0.2,0,1,0.9)` | Elements leaving — Carbon productive exit [M1] |
| `ease.standard` | `cubic-bezier(0.2,0,0.38,0.9)` | On-screen moves — Carbon productive standard [M1] |
| `ease.expressive` | `cubic-bezier(0.4,0.14,0.3,1)` | Rationed significant moments only — Carbon expressive [M1] |
| `ease.hero` | `cubic-bezier(0.16,1,0.3,1)` | Marketing entrances — easeOutExpo, easings.net pinned [M22] |

Rules:

- **Exit = 60–70% of enter duration** (Material 3 recipes: 400ms enter /
  200ms exit; Atlassian: exit = enter −50/−100ms) [M2][M3][M11]. Leaving
  should always be quicker than arriving.
- Ease-out enters, ease-in exits, ease-in-out on-screen moves.
- **Linear is banned except loops and progress** [M6][M24]. A linear fade or
  slide reads as mechanical because nothing in the physical world moves that
  way.

## The frequency law (dashboard/checkout protector)

How often an interaction happens decides how much motion it may have. This
law outranks taste:

| Frequency | Budget | Rule |
|---|---|---|
| Dozens of times a day | **under 150ms**, often 0–50ms | Atlassian [M3]; avoid motion entirely where feedback suffices (Apple) [M4] |
| Every session, a few times | 150–240ms | Small/medium tokens |
| Once per visit / first appearance | 240–400ms, stagger allowed | Hero and first-load choreography only |
| Rare, significant | Up to 600ms expressive | One per flow maximum |

Supporting response-time laws:

- Respond on **pointer-down**, not release. Feedback ≤100ms feels instant;
  ~1s holds flow; 1–10s needs an indicator; ≥10s needs determinate progress
  plus an estimate [M4][M7].
- **Doherty threshold:** response toward **400ms** boosts productivity
  disproportionately — speed is a feature users feel as quality [M7][T22].
- If a user will trigger it while trying to get work done, animation that
  delays the next input is a tax multiplied by every repetition. Cut it.

## Springs (gesture-driven only)

Use springs where a finger or pointer is driving, not as a general easing
substitute:

- Default: damping **1.0** (no overshoot), response **0.35–0.4** [M4].
- Sheet/drawer with momentum: damping **0.8**, response **0.3**; bounce
  ≤**0.15** routine, >0.4 is exaggerated [M4].
- Must be interruptible and redirectable mid-flight; animate from the
  presentation (current on-screen) value; inherit gesture velocity [M4].
- Spatial vs effects spring split exists in Material 3 — verify official M3
  values before hard-coding them [M5].

## Choreography

- Stagger step **30–40ms/item** (large cards 60–80ms; >100ms reads as lag).
  Cap the index at `min(i,6)`, total added delay ≤300ms, total sequence
  ≤500ms [M14–M17].
- Item rise 6–8px over 250–300ms, ease-out. Exits are unstaggered (or
  10–15ms reversed) [M14].
- Stagger **first appearance and viewport entry only — never on re-render**
  [M14]. Re-animating a list the user is already reading is the fastest way
  to make a product feel slow.
- Hero choreography: section offset 90–100ms, per-word ~80ms, once per
  visit [M18].
- Follow-through offset **30–50ms** container→content; **one primary motion
  at a time** (staging) [M10].
- Honesty note: no controlled study sits behind the 30–50ms stagger figure —
  it is a craft heuristic. The firm numbers are the total caps (≤300ms added
  delay, ≤500ms sequence) [M14]. Label it that way in design docs.

## Loading states (choose by expected wait)

| Expected wait | Treatment |
|---|---|
| <200ms | Show nothing; delay any indicator ~200ms to avoid flicker [M9] |
| 200ms–1s | Subtle / delayed indicator |
| 2–10s | Spinner for one module; skeleton for a full page |
| >10s | Percent-done + time estimate + cancel [M7][M9] |

Skeleton honesty: the perceived-wait benefit is contested (Viget, n=136:
skeleton felt *slower*). The reliable benefit is layout stability — geometry
must match the loaded content exactly, CLS ≤0.1. Shimmer cycle **1.5–2.0s**
if used [M9]. Never ship a skeleton whose shapes lie about what is coming.

## Reduced motion (hard QA gate, not a nicety)

WCAG anchors: 2.3.1 — ≤3 flashes/sec; 2.2.2 — auto-moving content over 5s
needs pause/stop/hide; 2.3.3 — interaction-triggered motion must be
disableable [M19].

| Tier | Action | Examples |
|---|---|---|
| 1 — **Remove** | Delete entirely under `prefers-reduced-motion: reduce` | Parallax, large slides, big zoom/scale, 3D spin, auto carousels/marquees, scroll hijack |
| 2 — **Soften** | Movement → opacity fade **≤200ms** | A 600ms slide becomes a 150ms crossfade |
| 3 — **Keep** | Unchanged | Opacity/colour/focus fades, essential loaders |

Global safety net under `prefers-reduced-motion: reduce`: duration
**0.01ms** (not 0 — preserves `transitionend`), iteration-count 1,
scroll-behavior auto. Prefer `no-preference` opt-in so motion is added only
where welcomed [M19].

**Gate: every transform animation ships a reduced-motion branch or fails
QA.** No exceptions for "just a small slide."

## Banned in productive UI

- Linear easing outside loops/progress [M6].
- Anticipation and squash/stretch — they add latency and a cartoon register
  [M10].
- Exaggeration as a default [M10].
- Parallax [M19].
- Motion as the sole carrier of information [M4].
- Stagger on re-render [M14].

Where Disney-principle translations conflict, GRAAL sides with the critical
translation over permissive adaptations [M10][M11]: staging, follow-through,
and timing discipline in; anticipation, squash, and exaggeration out of
productive surfaces.

## Procedure

1. Identify the user trigger, the state change, and **how often it happens**
   (frequency law first).
2. Define what moves, what stays anchored, and why. Name the register:
   productive or the flow's one expressive moment.
3. Pick duration and easing **from the token tables above**; compute exit at
   60–70% of enter.
4. Choose the lightest technique: CSS transition, keyframes, Web Animations
   API, or a framework library such as Motion. Animate transform/opacity;
   avoid large expensive properties and layout thrash.
5. Keep motion interruptible; never delay task completion or the next input.
6. Write the reduced-motion branch (Tier 1/2/3) in the same change.
7. Ensure the state change is understandable with motion removed entirely.
8. Test on lower-powered devices, under CPU/network constraints, and with
   keyboard/touch input. Measure performance; remove animation that causes
   jank or unnecessary bundle cost.

## Review checklist

- [ ] Every duration comes from the A1 token scale; routine ≤500ms
- [ ] Exit is 60–70% of enter; easing from the token table; no linear
      outside loops/progress
- [ ] Frequency law applied: dozens-of-times-a-day interactions ≤150ms,
      responding on pointer-down
- [ ] At most one expressive moment in the flow
- [ ] Cause/effect and spatial continuity are clear; direction matches
      platform conventions
- [ ] Stagger only on first appearance, capped `min(i,6)`, sequence ≤500ms
- [ ] Loading treatment matches expected wait; skeleton geometry exact,
      CLS ≤0.1
- [ ] Reduced-motion branch for every transform; ≤3 flashes/sec;
      auto-motion over 5s is pausable
- [ ] Nothing on the banned list; meaning survives with motion off
- [ ] Is the motion meaningful at all? If not, delete it

## Output

Document per animation: trigger, frequency class, start/end state, duration
token, easing token, property, reduced-motion tier and behavior, and
implementation/test notes. Consult Emil Kowalski's public skills and
Motion's official docs as optional references; do not copy example motion
blindly — re-derive it from the tokens above.

## Sources

- `research/data-collect/wave2/distilled/motion-taste-recipe.md` Part A
  [M1–M24] (Carbon, Material 3, Atlassian, Apple HIG, NN/g, WCAG, and
  others as cited per row).
