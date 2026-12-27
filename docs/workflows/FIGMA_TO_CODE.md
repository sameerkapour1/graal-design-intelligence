# Figma-to-code workflow

## Before connecting

- Confirm that the user has permission to access the Figma file.
- Identify whether Figma or code is canonical for tokens and components.
- Inspect available code components and mapping conventions.
- Review the selected frame, component instances, variables, assets, layout constraints, and responsive behavior.

## With an MCP connector

1. Retrieve a focused selection/frame and relevant design-system context, not the entire file indiscriminately.
2. Inspect variable names and component variants; do not rely only on rendered appearance.
3. Map each design component to an existing implementation component where possible.
4. Translate Auto Layout into flex/grid constraints, not a pile of absolute positions.
5. Record ambiguous measurements, detached components, missing assets, and behavior not represented in the design.
6. Implement responsive and interaction logic that may not be captured in the static design.
7. Inspect the rendered result at matching viewport/state.
8. Compare and fix issues; report deviations.

## Caveats

An MCP connector transmits design context. It does not automatically infer product intent, make good UX decisions, guarantee pixel parity, or ensure accessible behavior. Hosted connectors can have plan limits, seat restrictions, permissions, and changing capabilities. Keep the integration optional and respect current vendor terms.
