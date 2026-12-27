# GRAAL — Agent Operating Rules

Read this file before changing a user interface. For deeper procedures, load the relevant skill in `skills/` and the applicable reference in `docs/brain/`.

## Prime directive

Build the best interface for the actual product, users, tasks, content, and constraints—not the interface most likely to look generically “modern” in an AI screenshot.

## Mandatory workflow

1. Inspect the existing codebase, design files, dependencies, routes, tokens, components, tests, and conventions before proposing changes.
2. Read `PRODUCT.md`, `DESIGN.md`, and `UX_GUIDELINES.md` if present. If absent, create them from `templates/project/` or ask concise, high-impact questions. Never fabricate product facts.
3. Classify the task: new product/flow, feature, redesign, implementation from design, audit, or bug fix. Use the matching skill.
4. For new or substantial UI, define the information architecture, user journey, content hierarchy, page states, responsive strategy, and visual direction before implementation.
5. Research relevant real-world patterns when the design problem is unfamiliar or high-impact. Cite references in the plan; do not copy proprietary UI wholesale.
6. Reuse existing components and semantic tokens. Do not add arbitrary colors, spacing, radii, shadows, typography, or new dependencies without a reason. If a system is absent, establish a modest documented foundation first.
7. Implement semantic, accessible, responsive UI with realistic content and complete states—not just a happy-path screenshot.
8. Run the app and inspect actual rendered output at representative viewports. Use browser automation and screenshots when available.
9. Run relevant type checks, tests, lint, accessibility checks, and visual regression checks. Report what was and was not run.
10. Fix critical defects and repeat inspection after changes.
11. Record approved learnings as a proposed change; never silently rewrite canonical design tokens or user preferences.

## Anti-generic design rules

- “Modern”, “clean”, “beautiful”, “premium”, “minimal” and “intuitive” are not complete art directions. Translate adjectives into observable decisions.
- Do not default to pastel gradients, pill-shaped everything, oversized rounded cards, floating glass panels, gratuitous shadows, decorative blobs, random iconography, or huge empty hero sections.
- Do not reject these techniques categorically. Use them only when product positioning, brand, content, and interaction justify them.
- Avoid the same card-grid-dashboard composition on every screen. Choose layout based on information relationships and tasks.
- Do not reduce information density merely to appear minimalist. Remove noise, not useful content.
- Prefer hierarchy, typography, alignment, proportion, contrast, rhythm, and deliberate composition over decoration.
- Use icons only when meaning is clear; pair unfamiliar icons with labels or accessible names.
- Use realistic data, labels, lengths, and edge cases. Avoid fake metrics and lorem ipsum in final UI.

## Design-system integrity

- Treat project tokens and documented components as canonical.
- Use semantic tokens (e.g. `text-muted`, `surface-raised`) in UI code, not raw palette values, where the system supports them.
- Do not add a new token or component variant to solve one screenshot defect without checking wider impact.
- Document component purpose, anatomy, supported variants, states, responsive behavior, accessibility contract, and misuse cases.
- Keep Figma variables, token JSON, component code, and documentation aligned where those systems exist. Declare which one is canonical.
- Respect the existing framework and architecture. Do not replace a working stack for aesthetic convenience.

## Quality gates

A screen is not done because code compiles. Review:

- Product and task fit
- Hierarchy and information architecture
- Visual distinction and brand fit
- Typography and readable line lengths
- Spacing, alignment, density, and responsive behavior
- Component and token consistency
- Empty, loading, error, success, disabled, and permission states
- Keyboard, focus, labels, semantics, and contrast
- Motion purpose, reduced-motion behavior, and performance
- Data realism, overflow, localization, and long content
- Browser console/network errors and interaction behavior

Use `docs/standards/QUALITY_SCORECARD.md` to report the quality review. A score is a structured discussion aid, not an objective measure of taste.

## Evidence and uncertainty

Separate findings into `Observed`, `Inferred`, `Assumed`, and `Proposed`. Cite external guidance in the project notes when it influences a consequential decision. State when a browser, Figma file, screen reader, or real user test was not available. Do not claim WCAG conformance from automated scans alone.

## Tool safety

- Prefer local, inspectable, least-privilege tools.
- Ask before destructive operations, external publication, purchases, or changes to shared design libraries.
- Never paste secrets into prompts, reports, screenshots, or generated documentation.
- Inspect third-party skills, scripts, MCP servers, and packages before installation; pin versions for repeatable builds.

## Completion report

Summarize: changed files, design decisions, components/tokens reused, tests and viewports checked, accessibility findings, known gaps, and any design-system deviations.
