---
name: art-direction
description: Establish a distinctive, coherent, product-appropriate visual direction for a new interface or redesign, translating vague adjectives into observable design decisions and anti-references.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
---

# Art Direction

> Evidence base: `research/data-collect/wave2/distilled/motion-taste-recipe.md`
> Part B, distilled from Wave 2 atlas `03-taste.md` [T1–T30], verified live
> 2026-12-28. Paid-book sources are cite-only; CC BY-NC-ND sources (Rams,
> Laws of UX site) are paraphrased/linked, never copied [T23][T24].
> Bracketed codes trace claims to that distillation.

## Objective

Make a clear visual point of view before component styling begins — and be
able to defend it with a rubric, not adjectives. "Modern", "clean",
"premium", and "minimal" are not directions until they become observable
decisions about hierarchy, type, colour, density, and what is deliberately
*not* done.

## Inputs

Read `PRODUCT.md`, existing `DESIGN.md`, references, assets, current
components, and platform constraints. If there is an established brand
system, preserve it unless the task explicitly includes a rebrand. State the
user, task, and surface context before judging any picture — critique tests
against goals and decides nothing alone [T3][T6].

## The taste rubric (Awwwards 40/30/20/10, adapted per surface)

Jury evidence: Design 40 / Usability 30 / Creativity 20 / Content 10 —
**novelty is only 20%**; design + usability = 70% [T10][T11]. GRAAL adapts
the weights to the surface, because the pilot lesson was blunt:
dashboard = familiarity, checkout = trust, marketing = distinctiveness.

| Dimension | Marketing | Dashboard | Checkout |
|---|---:|---:|---:|
| Design (craft, typographic system, composition) | 40 | 35 | 30 |
| Usability (task success, familiarity, speed) | 30 | 45 | 40 |
| Creativity (distinctiveness, one memorable move) | 20 | 5 | 0 |
| Content/trust (clarity, honesty, proof) | 10 | 15 | 30 |

How to use it:

- Score each dimension, weight by the surface column, and report the split —
  never a single blended number that hides a usability failure behind
  beauty. Split UI vs UX vs innovation when scoring, per the CSSDA model
  [T13]; add coherence, polish, and responsiveness per Apple Design Awards
  [T14].
- What juries reward is the typographic *system*, not the typeface choice
  [T11]. A fashionable font over a broken scale scores as decoration.
- **Novelty budget: creativity is spent on one element only.** One memorable
  move per surface (the Von Restorff standout [T22]); everything else earns
  its place through craft and clarity. On checkout the budget is zero —
  familiarity and trust *are* the design.
- If a proposal's pitch is mostly novelty, it is arguing for the smallest
  slice of the rubric. Send it back.

### Absolute quality-bar anchors

Calibrate every score against these, so "good" means the same thing across
reviews:

| Score | Meaning |
|---|---|
| **6 = template** | Competent, interchangeable with a thousand other products |
| **7 = system** | Consistent, intentional, shippable |
| **8 = every frame composed** | Hierarchy, spacing, and states all deliberate |
| **9 = inevitable** | Nothing to add or remove; bolted-on effects punished [T12] |

Below 7 is the "way too weak" zone. **GRAAL target: ≥8 on hero/primary
surfaces, ≥7 everywhere.** (Honourable-mention floor ≈6.5 in jury terms
[T10] — a floor, not a goal.)

### Perception honesty (why polish is not proof)

- The aesthetic-usability effect is real but **small and conditional**;
  judgement fades with use and with money at stake. Beauty is never
  usability proof [T7][T8].
- First judgement forms in ~50ms; perceived aesthetics correlate with
  perceived usability (r≈0.59–0.71) without moving actual usability [T9].
- Implication: invest in first-screen craft for marketing; invest in task
  proof for checkout and dashboard. Never let polish mask a broken flow in
  critique [T7].

## Direction worksheet

Define each item as an observable decision, with values where values exist:

1. **Positioning:** what the product should feel like to its actual users
   and why.
2. **Personality axes:** e.g. restrained ↔ expressive, utilitarian ↔
   editorial, dense ↔ spacious, warm ↔ technical. Choose deliberately; a
   direction sitting at the midpoint of every axis is no direction.
3. **Composition:** grid, alignment, page width, column logic, section
   rhythm, density, and breakpoints.
4. **Typography:** display, heading, body, label, data/monospace roles; size
   scale, weight, line-height, tracking, line length, and numeral behavior.
   Judge the system, not the specimen [T11].
5. **Color:** palette roles, semantic colors, contrast, accent frequency,
   dark/light mode behavior, and state colors.
6. **Surfaces:** when to use no container, divider, tinted surface, border,
   or elevation. Cards are not the default wrapper for every section.
7. **Shape:** radius scale and where each value is appropriate. Full pills
   are for pill-like controls, not every container.
8. **Imagery:** photography, illustration, diagrams, product screenshots, or
   none; source and crop logic.
9. **Iconography:** one coherent family, semantic meaning, optical sizing,
   and label policy.
10. **Motion:** purpose and register (productive default, one expressive
    moment per flow), duration/easing tokens and reduced-motion behavior
    from the `motion` skill, and what must remain still.
11. **Responsive behavior:** what reflows, collapses, scrolls, hides, or
    changes priority.
12. **Anti-references:** explicitly rejected generic patterns and why.
13. **Novelty budget:** name the one element allowed to be memorable on this
    surface — or state "none" for checkout-class surfaces.
14. **Rubric target:** surface column from the table above and the anchor
    score (≥7, primary ≥8) this direction must hit.

## Hierarchy (where taste is actually decided)

Taste is decision management: constrained scales, and hierarchy built by
**weight and colour before size** — de-emphasise the competitors instead of
emphasising everything [T1]. If everything shouts, nothing is heard.

Working rules [T1][T2][T25]:

- Start with the feature, not the layout. Add too much whitespace first,
  then remove. **One primary action** per view.
- **Greyscale-first check:** hierarchy must read with colour removed.
- **Label-removal test:** if the labels are carrying the hierarchy, the
  design isn't.
- Gestalt: **proximity is the strongest grouping** — spacing before boxes
  and dividers; then common region, connectedness, figure-ground [T25].
  Reach for a card border only after spacing has failed.
- Rams self-audit (paraphrased): useful, understandable, unobtrusive,
  honest, thorough, as little design as possible [T24].
- Senior judgement is decision distance: killed darlings,
  hypothesis→experiment→learning, metric-linked choices. Extract method
  from portfolios, not facts [T28][T29].

## Critique protocol (critique ≠ taste)

Run in order; do not skip to opinions about pictures.

1. **Goals before pictures** — user, task, surface context stated first
   [T3][T6].
2. **5-second scan** — what is this, what is primary, what is the action?
   Fail = hierarchy defect [T3].
3. **Squint/blur test** — hierarchy must survive blur. F-pattern scanning is
   a failure symptom; redesign the scan path with headings and contrast
   [T26][T27].
4. **Heuristic pass scored /40** — Nielsen heuristics 0–4 each, plus a
   cognitive-load check [T3][T4].
5. **Laws pass** — Jakob (familiarity), Fitts, Hick, Miller, Von Restorff
   (one standout), Peak-End, Doherty 400ms [T22].
6. **Signifier audit** — screens succeed on signifiers, not hidden
   affordances; conventions over hidden gestures [T20][T21].
7. **Rubric score** — weighted by surface (table above), anchored 6–9.
8. **Ethics gate** — below. A fail here fails the review regardless of
   score.
9. **Findings format:** location + problem + severity (P0/P1/P2) + concrete
   fix with values + effort [T5]. "Make it pop" is not a finding.
10. **Layer order** (Zhuo): valuable → easy → joyful. Name the problem, not
    the solution [T30].

## Ethics gate (checkout trust protector)

Art direction that manipulates is a defect, not a style.

- **Manipulation Matrix** before any habit mechanic: would we use it
  ourselves, and does it materially improve the user's life? Facilitator =
  pass; Dealer = reject [T16][T17].
- **Deceptive patterns are reject-on-sight**, each replaced by its honest
  alternative [T18][T19]:

  | Reject | Ship instead |
  |---|---|
  | Sneaking / hidden costs | Full price, early, in the big number |
  | Hard-to-cancel | Cancel as easily as signup |
  | Fake urgency / scarcity | Real deadlines only, or none |
  | Confirm-shaming | Neutral decline copy |
  | Disguised ads | Labelled as advertising |

- Scale check: 1,818 instances across ~11k sites (Mathur 2019) — this is
  industry-normal, and GRAAL refuses it anyway [T18]. "Everyone does it" is
  evidence of the problem, not permission.

## Anti-generic checks

- Does the direction depend on a gradient, glow, glass panel, rounded card,
  or huge hero to look "designed"?
- Is there a typographic point of view beyond the default system font — a
  *system*, not just a font swap [T11]?
- Does whitespace communicate grouping and hierarchy, or just make the page
  sparse?
- Does the design reflect the product's domain and user expertise?
- Is density intentional? Would a power user need to scroll excessively?
- Does the composition vary by task rather than repeating a universal card
  grid?
- Are accent colors meaningful and semantic — and is there exactly one
  standout, per the novelty budget?
- Does every decoration earn its place? At anchor 9, bolted-on effects are
  punished [T12].

## Ship gate (art direction + taste)

- [ ] Direction worksheet complete, including anti-references and the named
      novelty-budget element (or "none")
- [ ] Rubric scored with the correct surface weights; anchor ≥7 everywhere,
      ≥8 on the primary surface
- [ ] 5-second scan, squint/blur, greyscale-first, and label-removal tests
      pass
- [ ] Heuristic pass /40 and laws pass recorded; findings in P0/P1/P2 +
      values format
- [ ] Ethics gate passed; zero deceptive patterns
- [ ] Motion register named and consistent with the `motion` skill tokens

## Output

Write or update `DESIGN.md` using the project template, including the
worksheet, rubric scores with surface weights, anchor rating, and critique
findings. Define tokens only after the direction is accepted. Keep multiple
concepts genuinely different; changing only the accent color is not a new
direction.

## Sources

- `research/data-collect/wave2/distilled/motion-taste-recipe.md` Part B
  [T1–T30] (Awwwards/CSSDA/Apple Design Awards jury models, Refactoring UI,
  Nielsen heuristics, Gestalt, Rams paraphrased, deceptive-pattern research,
  and others as cited per row).
