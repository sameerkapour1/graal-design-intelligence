# Design token standard

GRAAL recommends the Design Tokens Community Group (DTCG) Format Module v2025.10 where interoperability is useful. It is a Community Group specification, not a W3C Recommendation; check the current status before depending on a specific feature.

## Token layers

- Primitive: raw scales and palette values.
- Semantic: intent-based roles used by components.
- Component: limited values for reusable component-specific needs.

## Rules

- Give tokens explicit `$type` values and meaningful descriptions.
- Use aliases for semantic relationships rather than repeating raw values.
- Name tokens by purpose, not by the screen on which they first appeared.
- Keep themes as explicit modes/sets; verify contrast and state semantics for every theme.
- Avoid one-off tokens unless a real, reusable need exists.
- Document deprecations, migration paths, and ownership.

## Minimal example

See `templates/tokens/tokens.example.json`. It is a starter fixture, not a recommended brand palette.

## Validation

The GRAAL CLI checks basic token structure and local alias references. It is not a full DTCG implementation or schema validator. Use a production token toolchain for exhaustive parsing and transforms.

Reference: https://www.designtokens.org/ and https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/
