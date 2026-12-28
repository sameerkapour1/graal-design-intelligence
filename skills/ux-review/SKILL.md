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


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
