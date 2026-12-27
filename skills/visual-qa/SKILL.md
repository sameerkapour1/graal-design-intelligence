---
name: visual-qa
description: Validate a running interface using browser screenshots, viewport comparisons, visual hierarchy inspection, interaction testing, console diagnostics, and regression checks; produce reproducible defects and verify fixes.
license: MIT
metadata:
  author: GRAAL
  version: 0.1.0
---

# Visual QA

## Objective

Evaluate what users actually see and do, not merely the source code.

## Setup

- Start the app using the project's documented command.
- Record the URL, build/commit, browser, device scale factor, viewport, and relevant test data.
- Prefer Playwright CLI or Playwright tests. Chrome DevTools MCP can add console, network, and performance evidence.
- Use stable test data and deterministic font/image loading where possible.

## Minimum inspection matrix

For a typical responsive web product, inspect:
- 1440×900 desktop or the project's standard wide viewport;
- 1024×768 tablet/compact desktop;
- 390×844 mobile;
- 320px or 360px narrow layout where applicable;
- browser zoom at 200% and reflow behavior for relevant content-heavy pages.

Adapt the matrix to the supported product and platform. Do not claim coverage for sizes not inspected.

## Inspect

- Page shell, content bounds, grid, alignment, and scroll behavior.
- Typography roles, line lengths, wrapping, truncation, and numeral alignment.
- Spacing rhythm and consistency with tokens.
- Color roles, contrast, focus visibility, status and error distinction.
- Border, radius, elevation, icon and image consistency.
- Density and hierarchy relative to user task.
- Long, empty, loading, error, disabled, success, and permission states.
- Overflow, sticky/fixed elements, modal positioning, menus, tooltips, and touch targets.
- Console errors, failed requests, layout shifts, and slow assets.

## Visual comparison

If a reference exists, align viewport, content, font availability, and state before comparing. Use overlays or pixel diffs as evidence, not as an absolute definition of quality; responsive implementation may legitimately differ from a static frame.

## Defect format

For every issue include:
- ID and severity;
- URL/route and exact viewport;
- reproducible steps/state;
- screenshot or element evidence;
- expected behavior;
- actual behavior;
- likely cause if known;
- recommended fix;
- regression check.

## Fix loop

Prioritize blockers and high-impact issues, implement corrections, rerun the exact viewport/state, and then run a broader regression sweep. Do not stop after changing CSS without rendering again.

## Reporting

State exactly what was tested. A screenshot review is not an accessibility audit; an automated accessibility pass is not a usability test; a pixel diff is not a product judgment.
