# Tool stacks by budget and maturity

GRAAL is designed to function even with only a local coding agent and a browser. Add integrations when they solve a specific bottleneck.

## Zero-cost / local-first baseline

- Agent: any tool that can read repository files and execute local commands (free tiers and local models vary).
- Context: GRAAL `AGENTS.md`, skills, project docs, token files.
- UI foundation: existing project components, or open-source primitives such as Radix and a source-owned component approach such as shadcn/ui.
- Browser QA: Playwright.
- Accessibility automation: axe-core.
- Component documentation: Storybook.
- Static helper: `python3 tools/graal.py audit .`.

This baseline avoids requiring Figma, Mobbin, hosted browser services, or commercial screenshot products. “Zero-cost” assumes you already have a computer and browser; AI inference may have a separate cost.

## Designer-led workflow

- Figma (optional) + official Figma MCP when available.
- Tokens Studio or equivalent token workflow.
- GRAAL design-system and art-direction skills.
- Storybook for component states.
- Playwright for real browser checks.

Figma itself is not open source, and MCP access has plan/seat/rate-limit constraints. A code-first token system remains a viable alternative.

## Open-source-first production workflow

- Product context and skills: GRAAL.
- Tokens: DTCG JSON + Style Dictionary.
- Components: Radix primitives / React Aria / a documented in-house design system.
- Styling: existing CSS architecture or Tailwind CSS.
- Motion: Motion library where needed.
- Docs: Storybook.
- QA: Playwright + axe-core + Lighthouse + visual screenshot comparison.
- CI: GitHub Actions or another CI provider.

## Avoid premature complexity

Do not start with many MCP servers. First identify the missing capability: design-context retrieval, reference research, component documentation, browser control, or regression testing. Add one integration, measure whether it improves work, and keep the ability to remove it.
