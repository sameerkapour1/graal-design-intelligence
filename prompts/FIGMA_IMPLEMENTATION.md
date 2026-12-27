# Prompt: implement a Figma design in production code

Inspect the selected Figma frame and the existing codebase before implementation. Use the approved Figma connector if available, but treat its output as design context rather than a complete specification.

1. Identify frame dimensions, nested components, variables, typography, assets, layout constraints, and variants.
2. Map Figma components to existing production components and semantic tokens.
3. Identify detached instances, ambiguous states, missing assets, and behavior not represented in the frame.
4. Preserve responsive intent and semantic layout; prefer flex/grid constraints over brittle absolute positioning.
5. Implement accessible behavior and all necessary states, not only the static frame.
6. Run the page and compare real browser output at a matching viewport and relevant responsive widths.
7. Report deviations from Figma and why they were necessary.

Do not create new one-off components or raw values if the system already provides an equivalent. Do not write into shared Figma libraries without explicit approval.
