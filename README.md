# GRAAL — Open Design Intelligence for AI Agents

**A free, open-source design brain, skill system, workflow, and quality toolkit for building exceptional user interfaces.**

GRAAL helps coding agents and product teams move from generic, template-like output to intentional, coherent, accessible, production-ready interfaces. It does this through explicit product context, art direction, design-system contracts, reusable specialist skills, evidence-based critique, and browser-level validation.

> GRAAL is not a magic prompt, a replacement for designers, or a guarantee of elite design. It is an extensible operating system for design work: a shared body of principles, constraints, workflows, checks, and references that makes good decisions easier to repeat.

## What is included

- **Core agent brain:** product-first, context-aware design rules in `AGENTS.md` and `CLAUDE.md`.
- **10 modular Agent Skills:** product discovery, design research, art direction, design systems, implementation, UX review, visual QA, accessibility, motion, and orchestration.
- **Design knowledge base:** practical guidance on hierarchy, typography, color, layout, density, data visualization, interaction, responsive behavior, content, accessibility, and quality.
- **Templates:** `PRODUCT.md`, `DESIGN.md`, `UX_GUIDELINES.md`, component contracts, design briefs, audit reports, and DTCG token examples.
- **Prompts:** reusable task briefs for new builds, redesigns, Figma implementation, critique, and refinement.
- **Free local toolkit:** a Python-standard-library CLI for project initialization, DTCG token sanity checks, environment diagnosis, and heuristic UI audits.
- **Resource atlas:** curated open-source tools, standards, design systems, research libraries, and optional commercial services.

## Principles

1. **Product before pixels.** Know the user, task, content, risk, and business goal before choosing a visual style.
2. **Specificity beats “modern”.** Define visual direction, references, information density, and constraints instead of relying on generic adjectives.
3. **A system beats a screenshot.** Reuse semantic tokens, components, variants, interaction contracts, and documented patterns.
4. **Taste is contextual.** Distinctive does not always mean loud; restraint, density, warmth, ornament, and motion must serve the product.
5. **No invented evidence.** Distinguish observed facts, assumptions, references, and suggestions.
6. **Review the rendered product.** Source code is not visual QA. Use real browser screenshots and interaction tests.
7. **Accessibility is part of quality.** Do not treat it as a final cosmetic pass.
8. **Human approval governs taste and risk.** Agents recommend and implement; people decide product intent and accept trade-offs.
9. **Learn without silently drifting.** Record approved corrections as rules; propose changes to canonical tokens and components for review.
10. **Prefer the smallest useful toolchain.** Optional integrations are adapters, not dependencies.

## Quick start

Requirements: Python 3.10+ for the local CLI. No Python packages are required.

```bash
# 1. Unpack or clone this repository, then enter a product repository.
cd /path/to/your-product

# 2. Run the GRAAL initializer from this repository.
python3 /path/to/GRAAL/tools/graal.py init .

# 3. Follow the generated PRODUCT.md and DESIGN.md templates.
# 4. Install skills into the shared .agents directory (or choose claude/cursor/all).
python3 /path/to/GRAAL/tools/graal.py install-skills . --skills all --agent agents

# 5. Validate your token file and run the first heuristic audit.
python3 /path/to/GRAAL/tools/graal.py validate-tokens design-tokens/tokens.json
python3 /path/to/GRAAL/tools/graal.py audit .
```

### Install skills

GRAAL follows the open [Agent Skills](https://agentskills.io/) format. It is designed to work with coding agents that support local skill directories. Copy individual skill directories into the location your agent expects. Typical locations include:

```text
.agents/skills/       # shared agent convention used by several tools
.claude/skills/       # Claude Code project skills
.cursor/skills/       # Cursor skills (check current Cursor docs)
```

For example:

```bash
mkdir -p .agents/skills
cp -R /path/to/GRAAL/skills/graal-core .agents/skills/
cp -R /path/to/GRAAL/skills/art-direction .agents/skills/
cp -R /path/to/GRAAL/skills/design-system .agents/skills/
cp -R /path/to/GRAAL/skills/ux-review .agents/skills/
cp -R /path/to/GRAAL/skills/visual-qa .agents/skills/
```

You can install the complete skill set or only the relevant modules. Do not install overlapping third-party design skills blindly; see [Skill composition](docs/workflows/SKILL_COMPOSITION.md).

## The GRAAL operating loop

```text
DISCOVER → DEFINE → RESEARCH → DIRECT → SYSTEMIZE → BUILD → INSPECT → TEST → REFINE → LEARN
```

| Stage | Required output | Gate to continue |
|---|---|---|
| Discover | Users, jobs, constraints, risk, success measures | Problem and audience are understood |
| Define | Requirements, journeys, content model, states | Important flows and edge cases are mapped |
| Research | Relevant references and pattern evidence | References are relevant, not blindly copied |
| Direct | Written art direction and anti-references | Visual decisions are explicit and testable |
| Systemize | Tokens, components, variants, usage rules | A source of truth exists or gaps are documented |
| Build | Accessible, reusable, responsive implementation | Existing architecture and components are respected |
| Inspect | Browser screenshots and annotated defects | Actual rendering has been reviewed |
| Test | Interaction, responsive, accessibility, content and regression checks | Critical defects are fixed or accepted explicitly |
| Refine | Corrections applied and rechecked | Visual/UX quality meets acceptance criteria |
| Learn | Approved lessons and system changes proposed | No silent token or rule drift |

## Recommended first workflow

1. Read `AGENTS.md` and `docs/brain/00-GRAAL-MANIFESTO.md`.
2. Run `/graal-core` (or ask your agent to follow `skills/graal-core/SKILL.md`).
3. Complete `PRODUCT.md`, `DESIGN.md`, and `UX_GUIDELINES.md` using the templates.
4. Use `design-research` and `art-direction` before coding a new experience.
5. Use `design-system` and `ui-implementation` to build with real tokens and components.
6. Use `ux-review`, `accessibility`, and `visual-qa` after implementation.
7. Record only human-approved lessons in `docs/brain/LEARNING_LOG.md`.

## Tooling philosophy

GRAAL's core is free, local, and open. It does not require Figma, Claude, Cursor, v0, Mobbin, or a hosted AI service. Those can improve specific workflows, but they are optional and may have plan limits or paid features.

The local CLI uses only Python's standard library. Browser, design, or model integrations are external tools. Start with the tool you already have; add integrations only when they solve an observed bottleneck.

See the [Resource Atlas](docs/resources/RESOURCE_ATLAS.md) for current references, project links, licensing caveats, and free/open-source alternatives.

## GRAAL CLI

```bash
python3 tools/graal.py --help
python3 tools/graal.py init ./my-app
python3 tools/graal.py install-skills ./my-app --skills graal-core,art-direction,design-system,ux-review,visual-qa --agent agents
python3 tools/graal.py doctor ./my-app
python3 tools/graal.py validate-tokens ./my-app/design-tokens/tokens.json
python3 tools/graal.py validate-skills
python3 tools/graal.py audit ./my-app --json
python3 tools/graal.py scorecard
```

The audit is intentionally **heuristic**. A static scan cannot determine whether an interface is good, inclusive, understandable, or on-brand. It finds evidence worth inspecting; it does not certify quality.

## Repo map

```text
AGENTS.md, CLAUDE.md             Agent-wide rules and adapter entrypoints
skills/                          Modular Agent Skills
 docs/brain/                      Design knowledge base and learning log
 docs/workflows/                  Repeatable process and skill composition
 docs/standards/                  Token, accessibility and quality references
 docs/resources/                  Curated external resources
 templates/project/               Product/design/UX/component templates
 templates/tokens/                DTCG token starter
 prompts/                         Copy-ready task briefs
 tools/graal.py                   Dependency-free CLI
 tests/                           CLI and token validator tests
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions should add measurable design value, cite sources, state assumptions, preserve accessibility, and include tests for tooling changes.

## License

GRAAL-authored content and code are licensed under the MIT License unless a file says otherwise. Third-party resources are linked, not bundled; their own licenses and terms apply. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
