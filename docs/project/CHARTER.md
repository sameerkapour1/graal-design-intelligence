# GRAAL Project Charter

**Project:** GRAAL — Open Design Intelligence for AI Agents  
**Status:** Foundation published and frozen as release v0.1.0 (tag at commit `982bb829cc4d1baf63d4cc6990bd44ed5c7f2fa2`); v0.2 work is gated behind archive inspection and a validation protocol (see STATE.md)  
**Canonical project record:** this repository, especially `docs/project/`  
**Project owner / final product decision-maker:** repository owner

## Mission

Build a free, open-source, agent-agnostic design intelligence toolkit that helps AI coding agents and product teams make better, more distinctive, usable, accessible, and production-aware interface decisions.

GRAAL should improve the quality of the process and the evidence behind decisions. It must not promise that a prompt, model, score, or automated scan can guarantee excellent design.

## Outcomes that matter

1. Agents discover users, jobs, content, constraints, and risk before styling.
2. Art direction is explicit, product-specific, and supported by relevant references.
3. Tokens, components, variants, and interaction states are coherent and reusable.
4. Interfaces are reviewed in a real browser at meaningful viewports.
5. Accessibility and UX risks are tested, not merely described.
6. Evaluation claims are traceable to screenshots, test outputs, reviewer notes, and reproducible tasks.
7. Approved lessons improve the shared design brain without silent drift.

## Non-goals

- Replacing product designers, user research, or human approval.
- Claiming objective "taste" scores or WCAG conformance from heuristic scans.
- Requiring paid models, Figma, hosted browser services, or commercial reference databases.
- Bundling third-party projects or copying their skills without permission and license review.
- Shipping autonomous destructive actions against user repositories.

## Product principles

- Free and local-first core; integrations remain optional.
- Agent-agnostic formats and explicit adapters.
- Evidence before status claims.
- One task, one accountable writer, one reviewable change set.
- Preserve user work; never delete, force-push, or overwrite unrelated files as a shortcut.
- Human approval controls scope, release, and product trade-offs.
- Prefer small, reversible changes over large speculative rewrites.

## Definition of success

GRAAL is useful when a team can install it, apply its workflow to a real interface task, inspect the resulting implementation, and compare the outcome with a baseline using a documented rubric and evidence. Version 1.0 requires repeatable field evidence, not just more documentation or more skills.

## Authority

The repository owner approves product direction, public releases, destructive operations, external collaborator access, and any paid service. AI contributors may research, propose, implement on isolated branches, and review; they do not approve their own work for release.
