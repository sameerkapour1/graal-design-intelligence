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
