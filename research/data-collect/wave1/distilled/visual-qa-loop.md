# GRAAL Workflow — Visual QA Loop (See-and-Fix)

**Status:** P0 distilled spec, mandatory for every GRAAL-assisted UI run.
**Source:** Data Collect Wave 1, `research/data-collect/wave1/03-visual-qa.md` (24 sources verified live 2026-12-28).
**Why this exists:** In the Stage 1 pilot (GRAAL 1–2 vs baseline), zero of six runs screenshot-inspected their own output. Visual QA was preached, never exercised. This spec makes seeing your own work a gate, not a suggestion.

## The Law

> **No evidence = run does not count.**
> A UI deliverable without an evidence pack (screenshots at both viewports, axe result, Lighthouse scores, critique log, diff) is not "done", not "shipped", and not eligible for benchmark scoring — regardless of how good the code looks. If you cannot capture it, say so explicitly and record why; never silently skip.

## Free Tool Stack (backbone, $0)

| Tool | Role | Licence | Atlas # |
|---|---|---|---|
| Playwright + `toHaveScreenshot` | Render, interact, capture, visual compare | Apache-2.0 | 1 |
| Playwright MCP (`npx @playwright/mcp`) | Agent inspects own output via accessibility tree + screenshots | Apache-2.0 | 2 |
| Chrome DevTools MCP | Console, network, traces, Lighthouse, a11y snapshot for agents | Apache-2.0 | 3 |
| axe-core + `@axe-core/playwright` | WCAG 2.0–2.2 automated accessibility gate | MPL-2.0 | 4–5 |
| Lighthouse + Lighthouse CI | Performance/a11y/best-practices scores + budgets | Apache-2.0 | 6 |
| pixelmatch | Iteration-to-iteration pixel diff with anti-aliasing detection | ISC | 8 |

Optional, never backbone: Storybook + addon-a11y (MIT, component states, #9), Pa11y (LGPL-3.0, second-opinion a11y, #17), Argos/Chromatic/Percy free tiers (5,000 snapshots/mo, hosted review UI only, #10–12), Puppeteer (Apache-2.0 fallback capture, #7).
Excluded: Figma MCP as backbone (Starter = 20 read calls/month; seat-gated, #19), Applitools (no free plan, $667/mo, #13), Lost Pixel (archived/sunset — do not adopt, #16), BackstopJS (seeking maintainer, #14).

## Setup (once per project)

```bash
npm i -D @playwright/test @axe-core/playwright pixelmatch pngjs @lhci/cli
npx playwright install --with-deps chromium
```

`playwright.config.ts` — two mandatory projects, deterministic capture:

```ts
import { defineConfig, devices } from '@playwright/test';
export default defineConfig({
  use: { baseURL: 'http://localhost:4173', timezoneId: 'UTC', locale: 'en-US' },
  expect: { toHaveScreenshot: { threshold: 0.2, maxDiffPixelRatio: 0.01, animations: 'disabled', caret: 'hide' } },
  projects: [
    { name: 'mobile-390', use: { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true } },
    { name: 'desktop-1280', use: { viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 } },
  ],
});
```

Serve the build before capture (`npx serve dist -l 4173` or the framework preview command). Never screenshot a dev server with HMR overlays.

## The Loop (minimum 2 iterations before delivery)

### 1. RENDER — deterministic or it didn't happen
- Freeze time and data: seed fixtures, mock APIs/clock (`page.clock`), fixed locale/timezone.
- Disable animations/transitions for capture; hide carets; mask dynamic regions (timestamps, avatars, ads) with `mask: [locator]`.
- Wait for fonts and network: `await page.evaluate(() => document.fonts.ready)` and `page.waitForLoadState('networkidle')`. A screenshot with fallback fonts is a false critique target.

### 2. CAPTURE — both viewports, all key states
For each surface, at **390×844** and **1280×800**:
- Viewport screenshot + full-page screenshot.
- States, scripted via Playwright interactions (not imagined): default, hover, focus-visible, active/pressed, empty, loading, error, success, disabled, long-content/overflow. Skip a state only if the surface genuinely lacks it — record the skip.
- Dark mode too, if the product ships it (light/dark side by side is a GRAAL owner rule).

```ts
await page.goto('/surface');
await page.evaluate(() => document.fonts.ready);
await page.screenshot({ path: `evidence/iter${n}/mobile-390-default.png` });
await page.screenshot({ path: `evidence/iter${n}/mobile-390-full.png`, fullPage: true });
await page.getByRole('button', { name: /pay/i }).hover();
await page.screenshot({ path: `evidence/iter${n}/mobile-390-hover.png` });
```

### 3. MEASURE — hard gates, numeric thresholds
All must pass or be explicitly waived with a written reason in the critique log:

| Gate | Tool | Threshold |
|---|---|---|
| Accessibility violations | axe-core | **0 critical, 0 serious.** Moderate/minor logged with fix-or-waive note |
| Console errors | Playwright `page.on('console'/'pageerror')` | **0 errors** (warnings logged) |
| Failed network requests | Playwright `requestfailed` / response ≥400 | **0** unexplained |
| Lighthouse Accessibility | Lighthouse CI | **≥ 95** |
| Lighthouse Performance | Lighthouse CI | **≥ 85** mobile profile; no regression > 3 points vs previous iteration |
| Lighthouse Best Practices | Lighthouse CI | **≥ 90** |
| Tap targets | DOM check / axe | Interactive elements **≥ 44×44 px** on mobile (24 px absolute WCAG 2.2 AA floor) |
| Horizontal overflow | `scrollWidth <= clientWidth` at 390 | **No overflow** |
| Contrast | axe (APCA spot-check for large display type) | WCAG AA: 4.5:1 body, 3:1 large |

```ts
import AxeBuilder from '@axe-core/playwright';
const results = await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21aa','wcag22aa']).analyze();
const blocking = results.violations.filter(v => ['critical','serious'].includes(v.impact));
expect(blocking, JSON.stringify(blocking, null, 2)).toEqual([]);
```

```jsonc
// lighthouserc.json
{ "ci": { "assert": { "assertions": {
  "categories:accessibility": ["error", { "minScore": 0.95 }],
  "categories:performance": ["warn", { "minScore": 0.85 }],
  "categories:best-practices": ["error", { "minScore": 0.90 }]
} } } }
```

### 4. SEE — vision critique against rubric + exemplars
The agent must actually view the screenshots (vision), side by side with: the brief, the scoring rubric, and the relevant exemplar pack (dashboard/checkout/marketing). Critique in writing, ranked by severity (P0 breaks trust/usability, P1 hurts quality, P2 polish), across: hierarchy, spacing rhythm, type scale/leading, colour jobs, density, alignment/grid, component states, icon/asset quality, trust signals (money, totals, next step), distinctiveness vs generic, and "would a senior designer ship this?" Name concrete fixes with values ("card padding 12→16, title 15→17/24"), never vibes ("make it pop").

### 5. FIX — top fixes only, then diff
Apply the ranked fixes; re-render; diff iteration N vs N−1 with pixelmatch to confirm the intended change landed and nothing else broke:

```js
import pixelmatch from 'pixelmatch'; import { PNG } from 'pngjs'; import fs from 'node:fs';
const a = PNG.sync.read(fs.readFileSync('evidence/iter1/mobile-390-default.png'));
const b = PNG.sync.read(fs.readFileSync('evidence/iter2/mobile-390-default.png'));
const diff = new PNG({ width: a.width, height: a.height });
const changed = pixelmatch(a.data, b.data, diff.data, a.width, a.height, { threshold: 0.2 });
console.log(`changed pixels: ${changed} (${(100*changed/(a.width*a.height)).toFixed(2)}%)`);
fs.writeFileSync('evidence/diff-iter1-iter2-mobile.png', PNG.sync.write(diff));
```

Report the diff ratio every iteration. A fix that changes 40% of pixels was not a fix, it was a redesign — say so.

### 6. REPEAT — minimum 2 full iterations
Loop steps 2–5 at least twice, or until the critique list has no P0/P1 items **and** all hard gates pass — whichever is later. One iteration is a draft; the second is where GRAAL earns its claim.

### 7. EVIDENCE PACK — attached to every delivery
```
evidence/
  iter1/  mobile-390-{default,full,states}.png  desktop-1280-{...}.png
  iter2/  (same)
  diff-iter1-iter2-{mobile,desktop}.png + ratios in log
  axe.json            (full violations/incomplete/passes)
  lighthouse.json     (scores, both viewports if run)
  console.log         (errors/warnings, or "0 errors")
  critique.md         (ranked critique per iteration, fixes applied, waivers with reasons)
```
Benchmark runs additionally seal the pack with the run log before blind judging.

### 8. REGRESSION — baselines in Git
Owner-approved screenshots become baselines via `toHaveScreenshot`; CI fails on unintended diff. Update baselines only in a reviewed commit (`npx playwright test --update-snapshots`), never auto-update in CI.

## Anti-Flake Rules
- Same OS/container for baseline generation and CI (font rendering differs across platforms — the #1 flake source).
- Deterministic data, frozen clock, seeded randomness; mask anything time/user-dependent.
- Starting tolerance: `threshold: 0.2`, `maxDiffPixelRatio: 0.01`; tighten per surface, never loosen to silence a real change.
- Wait for fonts + network idle + animation end before every capture; disable animations in capture config.
- Pin tool versions (Playwright, axe, Lighthouse) in lockfile; browser binaries via `playwright install` in CI.
- A flaky diff is investigated once, then masked or fixed — never re-run until green.

## Failure Modes (and required response)
| Failure | Response |
|---|---|
| Cannot render/capture (no browser, build fails) | Stop, report blocker, record in run log. Deliverable is incomplete — Law applies |
| Screenshot looks wrong but code "should" work | Believe the screenshot. Debug from pixels, console, DOM snapshot |
| Axe passes but design is ugly/generic | Gates are floors, not ceilings. Vision critique vs exemplars decides quality |
| Critique finds P0 but fix breaks a gate | Iterate again; never trade a hard gate for polish |
| Diff ratio huge / unexpected regions changed | Inspect diff image before proceeding; collateral breakage until proven otherwise |
| Baseline diff in CI after unrelated change | Treat as real until reviewed; update baseline only with visual review |
| Paid tool limits hit (Figma MCP, hosted VRT) | Fall back to free backbone; backbone must never depend on paid quota |

## Agent Checklist (copy into run log)
- [ ] Rendered locally, deterministic data/time, fonts loaded
- [ ] Captured 390×844 + 1280×800, viewport + full-page, key states (+ dark if shipped)
- [ ] Axe: 0 critical/serious · Console: 0 errors · No horizontal overflow · Targets ≥44px
- [ ] Lighthouse: a11y ≥95, perf ≥85, best-practices ≥90 (or waivers written)
- [ ] Vision critique written, severity-ranked, concrete values, vs rubric + exemplars
- [ ] ≥2 iterations, pixelmatch diff + ratio reported each time
- [ ] Evidence pack complete and attached — or run does not count
