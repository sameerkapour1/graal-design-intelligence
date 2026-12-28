---
name: visual-qa
description: Validate a running interface using browser screenshots, viewport comparisons, visual hierarchy inspection, interaction testing, console diagnostics, and regression checks; produce reproducible defects and verify fixes.
license: MIT
metadata:
  author: GRAAL
  version: 0.2.0-dev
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

## The Law (P0, mandatory)

> **No evidence = run does not count.** A UI deliverable without an evidence pack (screenshots at both viewports, axe result, Lighthouse scores, critique log, diff) is not done, not shipped, and not benchmark-eligible. If you cannot capture it, say so explicitly and record why; never silently skip. (Pilot lesson: 0 of 6 runs screenshot-inspected their own output.)

## Free backbone stack ($0)

| Tool | Role | Licence |
|---|---|---|
| Playwright + `toHaveScreenshot` | Render, interact, capture, compare | Apache-2.0 |
| Playwright MCP / Chrome DevTools MCP | Agent inspects own output, console, traces | Apache-2.0 |
| axe-core + `@axe-core/playwright` | WCAG automated gate | MPL-2.0 |
| Lighthouse CI | Perf/a11y/best-practices budgets | Apache-2.0 |
| pixelmatch | Iteration diffs | ISC |

Excluded as backbone: Figma MCP (Starter 20 read calls/month), Applitools ($667/mo), Lost Pixel (archived), BackstopJS (seeking maintainer). Hosted VRT free tiers = optional review UI only.

Setup: `npm i -D @playwright/test @axe-core/playwright pixelmatch pngjs @lhci/cli && npx playwright install --with-deps chromium`. Config: projects `mobile-390` (390×844, DPR 2, touch) and `desktop-1280` (1280×800); `toHaveScreenshot: { threshold: 0.2, maxDiffPixelRatio: 0.01, animations: 'disabled', caret: 'hide' }`; timezone UTC, locale fixed. Serve the build, never an HMR dev server.

## The loop — minimum 2 iterations

1. **Render deterministically:** seed fixtures, mock clock/APIs, disable animations, mask dynamic regions, `await document.fonts.ready` + networkidle before capture. Fallback-font screenshots are false critique targets.
2. **Capture:** both viewports, viewport + full-page, scripted states: default, hover, focus-visible, active, empty, loading, error, success, disabled, long-content/overflow (+ dark mode side by side if shipped). Record any skipped state.
3. **Measure — hard gates:** axe **0 critical / 0 serious**; console **0 errors**; failed requests **0** unexplained; Lighthouse a11y **≥95**, performance **≥85** (no >3pt regression), best-practices **≥90**; tap targets **≥44×44px** mobile; **no horizontal overflow** at 390; contrast WCAG AA 4.5:1 body / 3:1 large. Waivers need a written reason in the critique log.
4. **See:** actually view screenshots (vision) against brief + rubric + exemplar pack. Written critique ranked P0 (breaks trust/usability) / P1 (hurts quality) / P2 (polish), fixes as concrete values ("card padding 12→16"), never vibes ("make it pop").
5. **Fix + diff:** apply ranked fixes, re-render, pixelmatch diff vs previous iteration, report changed-pixel ratio every iteration. A 40% diff was a redesign — say so.
6. **Repeat** steps 2–5 at least twice, or until no P0/P1 remain **and** all gates pass — whichever is later.
7. **Evidence pack** attached to every delivery: `evidence/iter{n}/` screenshots, diff images + ratios, `axe.json`, `lighthouse.json`, `console.log`, `critique.md` (ranked critique, fixes, waivers).
8. **Regression:** owner-approved screenshots become Git baselines; CI fails on unintended diff; update baselines only in reviewed commits, never auto-update in CI.

## Anti-flake rules

Same OS/container for baselines and CI (font rendering is flake source #1); frozen clock/seeded data; mask time/user-dependent regions; tolerance starts 0.2 / 0.01, tighten per surface, never loosen to silence a real change; pin tool versions; a flaky diff is investigated once then masked or fixed — never re-run until green.

## Failure modes

Cannot capture → stop, report blocker, deliverable incomplete (Law applies). Screenshot contradicts code → believe the screenshot. Axe passes but design is generic → gates are floors; vision critique vs exemplars decides. Fix breaks a gate → iterate again; never trade a hard gate for polish.


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.

## Working screenshot setup — verified 2026-12-28 (use this, not retries)

Full record: `docs/workflows/SCREENSHOT_TOOLING.md`. Proven: workspace-local Chromium Headless Shell r1148 (Chromium 131) + Python Playwright venv; real renders at 390×844@2x and 1280×800, console + overflow report.

```bash
cd ~/workspace/graal/tools
.venv/bin/python shot.py <file.html> <outdir> [--full]
# → <name>-390.png, <name>-1280.png, <name>-report.json (console errors + overflow)
```

Setup from scratch if `tools/` wiped (~1 min). **Curl trick is mandatory:** `playwright install` downloader fails/stalls in this sandbox — fetch the shell zip directly from cdn.playwright.dev:

```bash
python3 -m venv ~/workspace/graal/tools/.venv
~/workspace/graal/tools/.venv/bin/pip install playwright
cd ~/workspace/graal/tools
curl -L -o shell.zip "https://cdn.playwright.dev/dbazure/download/playwright/builds/chromium/1148/chromium-headless-shell-linux.zip"
unzip -q shell.zip -d browsers/headless-shell && rm shell.zip
```

Do not retry: system chromium (absent), `playwright install --only-shell` (proxy/socket stall), bundled Chrome (WebGL domain-policy blocks). Google Fonts may fail headless — judge layout, note font caveat, 0 JS errors is the console gate. Keep `browsers/` + `.venv/` (~494MB) — deleting re-breaks every pilot.

### Fallback ladder (in order, log which rung)
1. `shot.py` — states, console, overflow, full-page.
2. `browsers/headless-shell/chrome-linux/headless_shell --no-sandbox --disable-gpu --hide-scrollbars --window-size=390,844 --screenshot=out.png file:///abs/path.html` — viewport only.
3. Re-run curl setup if binary missing.
4. Static code critique ONLY if 1–3 impossible — log NOT visually verified; per the Law the run does not count as evidence.

### Ambition-raising critique step (mandatory each iteration)
Defect-fixing alone lost dashboard 3/3 (`benchmarks/DASHBOARD_WOUND.md`): 4 screenshot iterations fixing overflow/wrapping still lost to a no-screenshot baseline. Each iteration must therefore include, beside defect fixes:
- **Squint test** — hierarchy legible blurred/at thumbnail size?
- **Density test** — data-ink per viewport; flag cards >25% empty, chart plot >240px under-filled.
- **"What would baseline add?" pass** — name the content/actions/rows a strong conventional build would include; add at least one richness upgrade (specific alerts with IDs/places/times, actions, rows) per iteration.
- **Content-floor count** — visible words/buttons/rows vs brief floor (ops dashboard ≥380 words) recorded in the evidence pack.

## Subtraction & Taste Iteration (rep3, 2026-12-28)
Rep3: 4 QA iterations fixed geometry while dashboard shipped 891 words + mid-word pill wraps. Iterations must raise calm/taste, not only fix defects.

Iteration sequence (minimum): 1 defect fix → 2 ambition/content-band → 3 subtraction/taste gate.
- **Count every iteration:** visible words, buttons, total-mentions (checkout), accent count. Bands: dashboard 380–520 words/≤14 buttons, checkout 380–480/total ≤5. Over band = cut before any addition.
- **Subtraction iteration mandatory:** remove/merge ≥1 element; duplicate entity/time across panels merged; screenshot diff shows calmer hierarchy. Justify surviving panels in one sentence each in run log.
- **Calm-density screenshot checks:** body 13.5–14px, secondary ≥12.5px, padding 16–20px, saturated bars/contrasting peak, squint test = verdict→KPIs→chart→alerts in that order, no text-wall banner.
- **Mobile polish gate at 390:** pills never wrap mid-word ("Delaye d" = fail), steps one line, sticky bar overlaps nothing, tables intact. Any wrap/overlap = P0, iterate.
- **Checkout craft screenshot check:** display headline, ≥96px product visual, warm palette, no pre-selected payment visible, placeholders present.
- **Taste gate:** score 8-dimension rubric from final screenshots; dashboard calm ≥8, checkout trust ≥8/craft ≥7. Below = taste iteration (type pairing, colour, hierarchy), not content addition.
- **Exemplar side-by-side:** final screenshot beside 1 named exemplar; log 3 gaps with values + top-gap fix proof.
- Run log records counts per iteration, subtraction made, rubric scores, exemplar gaps. No counts = QA incomplete.
