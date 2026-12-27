# Resource Atlas — UI/UX, design systems, agent skills, and QA

**Reviewed:** 2026-12-27. This is a curated starting map, not a claim to list every available project. Re-check repository activity, release notes, license files, hosted-service pricing, and terms before adopting any resource. Links are provided for discovery; GRAAL does not redistribute third-party code, datasets, or design assets.

Legend:
- **OSS/local:** open-source software or standard that can be used locally; verify the repository license.
- **Free/hosted:** free tier or public docs, but service/feature limits may apply.
- **Paid/optional:** useful service or paid feature; not required for GRAAL.

## 1. High-value agent skills and design intelligence

| Resource | What it contributes | Model/tool fit | Cost/licensing notes |
|---|---|---|---|
| [Impeccable](https://github.com/pbakaus/impeccable) | Design vocabulary and commands for shaping, critiquing, auditing, polishing, typography, layout, motion, and “anti-slop” refinement. | Coding agents; install instructions in repo | Apache-2.0 repository; verify current version and install command. |
| [Emil Kowalski — Skills](https://github.com/emilkowalski/skills) | UI quality, motion, interaction, research, prototype variation, mobile behavior, and learning from corrections. | Skills-compatible coding agents | Open repository; inspect current license before redistribution. |
| [The Design Project — Agent Skills](https://github.com/thedesignproject/agent-skills) | Designer brain, agentic design systems, component metadata, Figma use, product context builder, UX audit, Chromatic setup. | Claude Code and other skill-compatible agents | Open repository; verify skill-by-skill requirements. |
| [Anthropic Skills](https://github.com/anthropics/skills) | Official agent-skill examples and reusable workflow instructions; includes frontend design guidance via official distribution. | Claude and compatible skill systems | Public repo; skill-specific terms and instructions apply. |
| [Google Stitch Skills](https://github.com/google-labs-code/stitch-skills) | Design/build/utility skills, design-to-code patterns, `DESIGN.md` and taste-oriented workflows. | Stitch MCP, Antigravity, Gemini CLI, Claude Code, Cursor and compatible agents | Apache-2.0 repository. Stitch service access/features are separate. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Searchable design reference database: styles, palettes, font pairings, chart guidance, UX rules and industry-specific suggestions. | Skills and coding agents | Check current database counts, release, and license. Treat generated suggestions as options, not rules. |
| [Taste](https://github.com/tyfarrago-hub/taste) | Specialized frontend/design workflow skills including build, audit, redesign, polish, and restyle tasks. | Compatible coding agents | Community project; inspect quality and license before adopting. |
| [skills.sh](https://skills.sh/) | Search, install, list, and update agent skills across supported agents. | CLI-based skill management | Free directory/CLI; individual skills have independent trust, licenses, and safety. |
| [Agent Skills specification](https://agentskills.io/) | Interoperable skill packaging and metadata conventions. | Cross-agent | Open specification; check current compatibility by agent. |
| [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code) | Broad discovery of Claude Code skills, hooks, agents, commands, and MCP servers. | Claude Code | Directory only; projects have independent licenses and risk. |

### Recommended strategy

Choose one primary art-direction authority (GRAAL art-direction, Impeccable, or Anthropic Frontend Design), one motion authority, one design-system workflow, and one visual QA workflow. Use the rest selectively. Installing overlapping skills can create contradictory rules.

## 2. Reference discovery and product-pattern research

| Resource | What it contributes | Cost/licensing notes |
|---|---|---|
| [Mobbin](https://mobbin.com/) and [Mobbin skills](https://github.com/mobbin/skills) | Searchable real app/web screens, flows, and design patterns; skill/MCP access for agents. | Commercial reference library; MCP access and search may require a paid plan. Screenshots are references, not reusable assets. |
| [Inspo MCP](https://github.com/Nutlope/inspo) / [inspo site](https://inspomcp.dev/) | Searchable production website references, extracted design-system hints, visual patterns, and code-oriented references. | Community project; check current data, license, indexing and API/service availability. |
| [UXKIN Agent](https://github.com/uxkin/agent) / [UXKIN](https://uxkin.com/) | Agent-oriented searchable UI references, screens, flows, and design systems. | Hosted reference service; subscription may be required. |
| [DesignTaste](https://github.com/ethanplusai/designtaste) / [DesignTaste site](https://designtaste.wtf/) | Curated website examples and MCP reference search for visual direction. | Check current collection size, terms, and license. |
| [Awwwards](https://www.awwwards.com/) | High-craft web experiences and interactive art direction. | Inspiration only; proprietary examples and assets remain owned by creators. |
| [Godly](https://godly.website/) | Curated website inspiration and unusual composition. | Inspiration only; do not copy assets or brand identity. |
| [SiteInspire](https://www.siteinspire.com/) | Website layout and visual references. | Inspiration only. |
| [Land-book](https://land-book.com/) | Landing page and marketing-site references. | Inspiration only; service features may be paid. |

**Research rule:** ask a design question before searching. Record the date, source, transferable pattern, context limitations, and what must not be copied. A screenshot proves appearance, not usability, conversion, or hidden behavior.

## 3. Design system and Figma infrastructure

| Resource | What it contributes | Cost/licensing notes |
|---|---|---|
| [Official Figma MCP](https://developers.figma.com/docs/figma-mcp-server/) | Selected frame/component/variable/layout context and write-to-canvas capabilities, depending on server, plan, seat, and permissions. | Figma is proprietary. Read rate limits and plan/seat restrictions. Not required for GRAAL. |
| [Figma MCP Server Guide](https://github.com/figma/mcp-server-guide) | Example configuration, skills, design-to-code and design-system workflows. | Documentation/skills are public; Figma terms and limitations still apply. |
| [Figma Code Connect](https://www.figma.com/developers/code-connect) | Maps design components to production code components. | Figma-specific; plan and tooling conditions apply. |
| [Tokens Studio Figma plugin](https://github.com/tokens-studio/figma-plugin) and [docs](https://docs.tokens.studio/) | Design-token management and synchronization between design and code repositories. | Plugin and features have their own terms/tiers; check current plan requirements. |
| [Style Dictionary](https://github.com/amzn/style-dictionary) | Transform design tokens into platform-specific outputs (CSS, JS, native platforms). | Open-source repository; verify license/current version. |
| [DTCG Design Tokens Format](https://www.designtokens.org/) | Interoperable token format. The v2025.10 format is a stable Community Group specification, not a W3C Recommendation. | Free specification; implementations may vary. |
| [Figma Community](https://www.figma.com/community) | Public design kits, community components, templates, and examples. | Individual file licenses/creator terms vary; do not assume redistribution rights. |

**Architecture recommendation:** designate one canonical token source. Synchronize Figma variables, code tokens, component docs, and AI metadata from it. Do not let each agent invent its own token system.

## 4. Open design systems and component foundations

Use these as references for production component behavior, accessibility patterns, token architecture, and documentation. They are not visual skins to copy blindly.

| System | Strength | Source |
|---|---|---|
| Radix Primitives | Accessible, unstyled primitives and behavioral details. | [GitHub](https://github.com/radix-ui/primitives) · [Docs](https://www.radix-ui.com/primitives) |
| shadcn/ui | Customizable source-owned components and registries. | [GitHub](https://github.com/shadcn-ui/ui) · [Docs](https://ui.shadcn.com/) |
| USWDS | Accessible, mobile-friendly components, patterns, tokens, and detailed usage guidance. | [GitHub](https://github.com/uswds/uswds) · [Docs](https://designsystem.digital.gov/) |
| GOV.UK Design System | Strong user-task patterns, forms, error handling, content design, and consistent components. | [Components](https://design-system.service.gov.uk/components/) · [Patterns](https://design-system.service.gov.uk/patterns/) · [GitHub](https://github.com/alphagov/govuk-frontend) |
| IBM Carbon | Extensive enterprise design system with React, web components, Sass, tokens, icons, and pictograms. | [GitHub](https://github.com/carbon-design-system/carbon) · [Docs](https://carbondesignsystem.com/) |
| Adobe Spectrum Web Components | Production-oriented web components based on Spectrum. | [GitHub](https://github.com/adobe/spectrum-web-components) · [Docs](https://spectrum.adobe.com/) |
| Tailwind CSS | Utility-first CSS framework and responsive styling primitives. | [GitHub](https://github.com/tailwindlabs/tailwindcss) · [Docs](https://tailwindcss.com/) |
| Material Design | Platform design guidance, interaction patterns, typography, color, layout, and motion. | [Guidelines](https://m3.material.io/) |
| Microsoft Fluent UI | Microsoft design language and component frameworks. | [GitHub](https://github.com/microsoft/fluentui) · [Docs](https://fluent2.microsoft.design/) |
| GitHub Primer | System for GitHub product interfaces, component behavior, and tokens. | [GitHub](https://github.com/primer) · [Docs](https://primer.style/) |

## 5. Browser automation, debugging, and visual QA

| Resource | What it contributes | Cost/licensing notes |
|---|---|---|
| [Playwright](https://github.com/microsoft/playwright) | Cross-browser automation, interaction, screenshots, testing, and trace capture. | Open-source; browser binaries and system dependencies required. |
| [Playwright CLI and skills](https://github.com/microsoft/playwright) | Agent-friendly CLI and skills for browser control and test workflows. | Open-source; command/skill surface changes over time. Follow official install docs. |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Browser debugging, console/network/performance context, and page inspection for agents. | Open-source project; requires Chrome/Chromium environment. |
| [Storybook](https://github.com/storybookjs/storybook) | Isolated component development, docs, interaction tests, and visual review. | Open-source core; addons and cloud services vary. |
| [Storybook MCP addon](https://storybook.js.org/addons/@storybook/addon-mcp) | Agent access to Storybook component context and related workflows. | Check preview/stability status and current docs. |
| [axe-core](https://github.com/dequelabs/axe-core) | Automated accessibility rules engine. | Open-source; detects only a subset of accessibility issues. |
| [pa11y](https://github.com/pa11y/pa11y) | Automated accessibility testing and reporting. | Open-source; automated results need human interpretation. |
| [Lighthouse](https://github.com/GoogleChrome/lighthouse) | Performance, accessibility, SEO, and best-practices audits. | Open-source; lab metrics vary with environment and do not replace user data. |
| [Chromatic](https://www.chromatic.com/) | Hosted visual testing and review workflows for Storybook. | Optional hosted service; free/paid quotas and features can change. |
| [Reg Suit](https://github.com/reg-viz/reg-suit) | Visual regression testing infrastructure. | Open-source; configure storage/CI as needed. |

### Practical local default

Start with Playwright + axe-core + Storybook. Add Chrome DevTools MCP for debugging. Use hosted visual review only if it materially improves collaboration. Do not treat a screenshot diff as a complete design judgment.

## 6. Motion, charts, and specialized UI

| Resource | What it contributes | Source |
|---|---|---|
| Motion | React/JS/Vue animation library and AI-accessible documentation/MCP; useful for purposeful interaction motion. | [GitHub](https://github.com/motiondivision/motion) · [Docs](https://motion.dev/) |
| React Aria | Accessible interaction primitives and behaviors for complex controls. | [GitHub](https://github.com/adobe/react-spectrum) · [Docs](https://react-spectrum.adobe.com/react-aria/) |
| Recharts | React chart components; use with careful data semantics and accessible summaries. | [GitHub](https://github.com/recharts/recharts) |
| Apache ECharts | Rich charting for dashboards and data-heavy applications. | [GitHub](https://github.com/apache/echarts) |
| D3 | Low-level data visualization primitives for bespoke analytical views. | [GitHub](https://github.com/d3/d3) |

## 7. Research, standards, and authoritative guidance

| Resource | Use it for | Source |
|---|---|---|
| WCAG 2.2 | Testable accessibility success criteria. | [W3C Recommendation](https://www.w3.org/TR/WCAG22/) |
| WAI-ARIA Authoring Practices Guide | Keyboard interaction and semantics for custom widgets. | [W3C WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/) |
| Nielsen Norman Group usability heuristics | Heuristic review; use as a starting set of broad principles. | [10 heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) |
| GOV.UK patterns | Task-focused design patterns and tested service guidance. | [Patterns](https://design-system.service.gov.uk/patterns/) |
| USWDS accessibility guidance | Component testing and accessibility process. | [Accessibility](https://designsystem.digital.gov/accessibility/) |
| MDN Web Docs | Web platform, responsive CSS, semantics, and browser behavior. | [MDN](https://developer.mozilla.org/) |
| web.dev | Performance, Core Web Vitals, accessibility and modern web practices. | [web.dev](https://web.dev/) |

## 8. Communities and places to learn

| Community | Focus | Link |
|---|---|---|
| The Design Project | Designers working with AI, Claude Code, Figma, and design systems. | [Community](https://thedesignproject.io/) · [Agent skills](https://github.com/thedesignproject/agent-skills) |
| Design Buddies | Broad design community, peer feedback, mentorship, and events. | [Community](https://www.designbuddies.community/) |
| MCP community | MCP servers, tools, interoperability, and integration engineering. | [MCP Discord/community](https://modelcontextprotocol.io/community/overview) |
| Tokens Studio community | Design tokens and design-to-code synchronization. | [Tokens Studio](https://tokens.studio/) |
| Figma Community | Public files, design kits, and plugin ecosystem. | [Community](https://www.figma.com/community) |
| r/FigmaDesign | Figma practice and integrations. | [Reddit](https://www.reddit.com/r/FigmaDesign/) |
| r/UXDesign | UX methods and critique. | [Reddit](https://www.reddit.com/r/UXDesign/) |
| r/ClaudeCode | Coding-agent skills, hooks, and workflows. | [Reddit](https://www.reddit.com/r/ClaudeCode/) |
| r/ClaudeAI | Claude workflows and experiments. | [Reddit](https://www.reddit.com/r/ClaudeAI/) |

## 9. Optional proprietary tools — explicitly not required

These can be useful, but GRAAL's core must remain usable without them:

- Figma and Figma MCP: design authoring and structured design context; proprietary platform and plan/seat constraints.
- Mobbin: high-quality product-reference research; commercial access.
- Claude Code, Cursor, v0, hosted design generators: AI/IDE services with changing plans and usage limits.
- Chromatic: hosted visual testing and collaboration; optional service.
- Cloud browser and hosted MCP services: review data retention, security, pricing, and permissions.

Before connecting any external service, check data policies, team permissions, rate limits, and whether private project data will be transmitted.

## 10. How to add a resource to GRAAL

A new entry should include:
- canonical project/standard URL;
- what problem it solves;
- whether it is OSS/local, free/hosted, or paid/optional;
- license or terms link;
- agent/framework compatibility;
- known limitations or risk;
- date last checked.

Do not add a tool solely because it is popular. Add it because it fills a documented gap in the workflow.
