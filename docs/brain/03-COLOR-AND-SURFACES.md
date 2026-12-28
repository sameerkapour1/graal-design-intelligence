# Color, surfaces, and visual materials

## Start with roles, not a rainbow

A useful color system separates:
- palette primitives;
- semantic roles (text, surfaces, borders, actions, focus, selection, status);
- component-specific roles only where needed;
- theme/mode mappings.

Color should reinforce hierarchy, brand, state, and meaning. It should not be the only channel conveying information.

## Semantic color roles

At minimum consider: canvas, surface, elevated surface, inverse surface, primary text, secondary text, muted text, border, strong border, primary action, action hover/pressed, focus ring, selected state, success, warning, danger, info, and disabled state.

## Accent discipline

Use accents to distinguish meaningful actions, selected states, key information, or brand moments. If every element is accented, nothing is emphasized. Saturation and brightness should be chosen relative to surrounding surfaces and accessibility needs.

## Surfaces

Choose the lightest material that communicates grouping:
1. spacing and alignment;
2. divider or border;
3. subtle background tint;
4. elevation/shadow;
5. overlay or modal surface.

A card is a structural decision, not a decoration. Glass and blur require a real layering/context rationale and must preserve readability and performance.

## Dark mode

Do not merely invert colors. Revisit contrast, surface elevation, border visibility, brand accents, status colors, chart palettes, image treatments, and focus indicators. Validate both modes independently.

## Color QA

Check text and non-text contrast against the applicable WCAG criteria; selected, hover, disabled, error, success, and focus states; color-blind distinguishability; dark/light theme mapping; and contrast over images or gradients. Automated checks do not judge brand fit or visual hierarchy.

## P0 colour-step jobs

12-step semantic scale, same step = same job light/dark: 1 app bg · 2 subtle bg · 3 component bg · 4 component hover · 5 active/selected · 6 subtle border · 7 border/focus base · 8 hover border · 9 solid · 10 solid hover · 11 low-contrast text · 12 high-contrast text. Step 9 white text except sky/mint/lime/yellow/amber (dark text). Semantic roles only — never raw hex in components. Contrast: WCAG AA 4.5:1 text, 3:1 large/UI; APCA Lc 75 min body / 90 preferred. Reference neutrals (calibrate, don't copy): light fg `#1f2328`, muted `#656d76`, accent `#0969da`, border `#d0d7de`, dark canvas `#0d1117`; trust text `#0b0c0c`, focus `#ffdd00`, error `#ca3535`, success `#0f7a52`. Radius companions: 4/6–12/16/24, product default 6, trust 0 valid; borders over shadows for dense product separation.


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
