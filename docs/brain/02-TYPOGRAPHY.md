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
