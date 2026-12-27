# GRAAL — Open Design Intelligence for AI Agents

**From generic AI-generated interfaces to intentional, accessible, production-minded product design.**

GRAAL is an agent-agnostic design intelligence toolkit: a compact core, specialist Agent Skills, reusable design knowledge, project templates, prompts, and lightweight validation tools.

> Status: early foundation (v0.1.0). GRAAL provides guidance and heuristics; it does not guarantee design quality or replace user research, browser testing, accessibility evaluation, or human design judgment.

## What GRAAL is

- **A design brain:** practical guidance for hierarchy, typography, color, interaction, responsive design, data-heavy interfaces, accessibility, motion, research, and visual quality.
- **Composable skills:** specialist workflows for product discovery, research, art direction, design systems, implementation, UX review, visual QA, accessibility, and motion.
- **Project context:** templates for product intent, visual direction, UX guidelines, component contracts, and token foundations.
- **A quality loop:** plan, implement, render, inspect, test, refine, and record approved learnings.
- **A resource atlas:** pointers to upstream tools and standards, with their licensing and service requirements kept separate.

## Core principles

1. Product intent before pixels.
2. Explicit art direction instead of generic defaults.
3. Reuse the project's real components and tokens.
4. Prefer accessible, semantic, responsive interfaces.
5. Validate rendered behavior, not just source code.
6. Separate evidence from assumptions; never claim tests that were not run.
7. Keep specialist skills modular and avoid conflicting instruction piles.
8. Learn from human-approved corrections, not silent self-modification.

## Repository map

```text
skills/                 Specialist Agent Skills
docs/brain/             Design knowledge base
docs/workflows/         Repeatable design-to-engineering workflows
docs/standards/         Token, accessibility, and quality guidance
docs/resources/         Curated upstream resource atlas
templates/              Project, UX, component, and token templates
prompts/                Reusable task prompts
tools/                  Dependency-light Python CLI
tests/                  Automated tests
```

## Quick start

Requirements: Python 3.10+.

```bash
python3 tools/graal.py --help
python3 tools/graal.py init ./my-product
python3 tools/graal.py install-skills ./my-product --skills all --agent agents
```

Then complete the generated `PRODUCT.md`, `DESIGN.md`, and `UX_GUIDELINES.md`. Treat them as project-specific source-of-truth documents.

Useful checks:

```bash
python3 tools/graal.py validate-skills
python3 tools/graal.py validate-tokens ./my-product/design-tokens/tokens.json
python3 tools/graal.py audit ./my-product
python3 -m unittest discover -s tests -v
```

The audit is heuristic, not a visual certification. Use a real browser workflow (for example Playwright), accessibility testing, and human review for production decisions.

## Agent compatibility

GRAAL uses the open Agent Skills format where practical and includes adapter guidance for common coding agents. Check each agent's current documentation for supported skill locations and project instruction files.

## Design system interoperability

Token guidance is aligned with the Design Tokens Community Group (DTCG) format direction. The DTCG format is a community specification; verify current compatibility in your chosen tooling.

## Contributing

Contributions are welcome: new knowledge modules, reproducible workflows, skills, tests, integrations, reference corrections, and translations. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Licensing

The original GRAAL code, documentation, templates, and skills in this repository are licensed under the MIT License unless a file says otherwise. Third-party projects and resources remain under their own licenses and terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Roadmap

- [ ] Publish and validate the complete source tree
- [ ] Expand automated tests and CI coverage
- [ ] Add reproducible browser-based visual QA examples
- [ ] Improve framework-specific adapters
- [ ] Build human-approved taste-learning and design-decision records
- [ ] Grow the resource atlas through reviewed contributions

**GRAAL is a toolkit for better design decisions—not a magic prompt.**
