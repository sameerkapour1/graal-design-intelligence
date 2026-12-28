# Typography system design

Typography is a structural system, not decoration.

## Define roles before sizes

Typical roles include:
- display / campaign statement;
- page title;
- section heading;
- card or object title;
- body / long-form reading;
- supporting text;
- label / metadata;
- navigation;
- code / identifier;
- numeric data.

Not every product needs every role. Define a type scale that supports actual hierarchy. Avoid inventing near-duplicate styles for each screen.

## Selection criteria

Choose typefaces for language coverage, legibility at target sizes, brand fit, available weights, variable-font support, numeral quality, licensing, and performance. Avoid selecting a font only because it is fashionable.

## Practical rules

- Keep body text comfortable at real device sizes; do not reduce text to fit a layout that needs redesign.
- Use line-height appropriate to type size and text density.
- Constrain long-form line length; allow data tables and dashboards to use different measures.
- Use weight, size, and spacing intentionally; do not solve every hierarchy problem by making text bold.
- Establish tabular numerals for aligned financial/statistical values where appropriate.
- Preserve readable labels and helper text; metadata must not become inaccessible.
- Avoid all-caps for long labels and dense content.
- Test font fallback, loading behavior, diacritics, currency, dates, non-Latin scripts, and text expansion.
- Use a consistent scale and define responsive type changes explicitly.

## Typography QA

Inspect heading wrapping, orphan words, truncation, line-height, font weight availability, fallback changes, alignment, numeric columns, and contrast. Test realistic long headings and localized copy.

## P0 exact values

Anchors only: **12/14/16/20/24/32/48px**, hero 57–72. Ratio 1.125 dense product, 1.2–1.25 marketing, base 16. Role table (size/line-height/tracking): Display L 57/64 −0.25, M 45/52, S 36/44; Headline L 32/40, M 28/36, S 24/32 (w600); Title L 22/28, M 16/24 +0.15 w600, S 14/20 +0.1 w600; Body L 16/24 +0.5, M 14/20 +0.25, S 12/16 +0.4; Label L 14/20, M 12/16, S 11/16 (floor, never smaller); Code 12/16 +0.32 mono.

Context overrides: dense admin body 13/20 w450 desktop, 16/24 mobile; calm work UI 14/20; trust body 19/25; iOS floor body 17/22, caption floor 11/13, 200% scaling. Headings lh 1.1–1.25 ls −0.02em; body lh 1.5; measure 45–90ch (~65 target); ALL-CAPS +5–12% letterspacing; bold XOR italic; hero:body ≥3×; hero H1 clamp(2.5rem,5vw,4.5rem) lh 1.1. Left-align product UI; centre only hero/empty states.


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
