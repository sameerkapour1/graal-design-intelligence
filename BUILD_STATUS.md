# GRAAL build status

**Release:** 0.1.0  
**Build date:** 2026-12-27  
**License:** MIT for GRAAL-authored content and code  
**Runtime:** Python 3.10+ for the local CLI; no third-party Python dependencies  
**Network:** Not required by the core toolkit

## Included

- 10 modular Agent Skills.
- Agent instruction adapters for AGENTS.md, Claude Code, Codex-oriented projects, Gemini, Cursor, and GitHub Copilot.
- 16 design-brain topics plus an index and approved learning log.
- 7 workflow guides, including Figma-to-code, connector policy, skill composition, and visual QA.
- Resource atlas covering open-source tools, design systems, standards, communities, and optional hosted products.
- Product/design/UX/component/QA templates and DTCG token starter.
- 6 reusable task prompts.
- Python-standard-library CLI: `init`, `install-skills`, `doctor`, `validate-tokens`, `validate-skills`, `audit`, and `scorecard`.
- Unit tests and GitHub Actions CI workflow.

## Verification performed for this build

- Unit test suite: 4 tests passed.
- Example DTCG-style token file: basic structure and local alias checks passed.
- Agent Skill validation: 10 skills passed frontmatter/name/body checks.
- Skill installer smoke test: all 10 skills installed into a temporary `.agents/skills` project directory.
- CLI help and Python compilation checks passed.

## Known limitations

- The token validator is a small sanity checker, not a complete DTCG schema implementation or token transformer.
- The project audit is heuristic and intentionally reports prompts for review; it cannot determine design quality, usability, brand fit, or WCAG conformance.
- GRAAL does not bundle AI models, Figma, paid reference databases, hosted browser services, or third-party repositories.
- Agent-specific skill discovery and MCP configuration vary by client and may change. Follow each tool's current documentation.
- The knowledge base is a curated synthesis, not an exhaustive encyclopedia. External sources and projects need periodic maintenance.
