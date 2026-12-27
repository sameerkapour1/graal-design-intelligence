# Prompt: build or improve a reusable component system

Inspect existing project patterns and identify the canonical source of truth. Inventory components, token usage, variants, documentation, tests, and design-file mappings.

Produce a gap analysis before creating anything. For each proposed component specify purpose, when to use/not use, anatomy, API, supported variants, states, responsive behavior, accessibility contract, token dependencies, and test coverage.

Use semantic tokens and DTCG-compatible token files where appropriate. Keep primitive, semantic, and component tokens separate. Avoid speculative abstraction and one-off variants. Document migration impact and validation.

Create or update component stories for important states, run interaction and accessibility tests, and perform visual regression checks. Never claim system completeness based only on a component count.
