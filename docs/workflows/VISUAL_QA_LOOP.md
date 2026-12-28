# Visual QA and correction loop

1. Start app with deterministic data and fonts where possible.
2. Capture reference state at a known viewport.
3. Inspect page geometry, hierarchy, typography, density, states, responsive behavior, and interaction.
4. Record defects with severity and evidence.
5. Fix one coherent defect group at a time.
6. Capture again at the same viewport/state.
7. Confirm the targeted issue is fixed and no regression was introduced.
8. Expand the sweep to related components and viewports.
9. Run accessibility and interaction checks.
10. Report tested/untested surfaces accurately.

Do not use a pure pixel-difference percentage as the quality score. Dynamic text, antialiasing, font rendering, and legitimate responsive behavior can create differences that are not defects.

## P0 mandatory spec (supersedes informal loop above where they conflict)

**The Law: no evidence = run does not count.** No evidence pack (both-viewport screenshots, axe, Lighthouse, critique log, diff) = not done, not benchmark-eligible. Cannot capture → report blocker explicitly, never silently skip.

**Stack ($0 backbone):** Playwright + toHaveScreenshot (Apache-2.0), Playwright/Chrome DevTools MCP, axe-core (MPL-2.0), Lighthouse CI (Apache-2.0), pixelmatch (ISC). Figma MCP/Applitools/Lost Pixel/BackstopJS excluded as backbone (quota, cost, archived, unmaintained).

**Capture:** 390×844 (DPR2, touch) + 1280×800; viewport + full-page; scripted states default/hover/focus/active/empty/loading/error/success/disabled/overflow (+dark side by side if shipped); deterministic data/clock, fonts loaded (`document.fonts.ready`), animations disabled, dynamic regions masked; config threshold 0.2, maxDiffPixelRatio 0.01.

**Hard gates:** axe 0 critical/serious · console 0 errors · failed requests 0 unexplained · Lighthouse a11y ≥95, perf ≥85 (≤3pt regression), best-practices ≥90 · targets ≥44px · no horizontal overflow at 390 · contrast 4.5:1/3:1. Waivers written in critique log.

**Loop (≥2 iterations):** render → capture → measure → vision-critique vs brief/rubric/exemplars (P0/P1/P2, concrete-value fixes) → fix → pixelmatch diff + ratio reported → repeat until no P0/P1 and gates pass, whichever later.

**Evidence pack:** `evidence/iter{n}/` screenshots, diff images + ratios, `axe.json`, `lighthouse.json`, `console.log`, `critique.md`. Baselines in Git, CI fails on unintended diff, updates only in reviewed commits.

**Anti-flake:** same OS/container for baselines+CI; frozen clock/seeded data; pin versions; flaky diff investigated once, never re-run until green.


> **P0 payload source:** Data Collect Wave 1 distillation — `research/data-collect/wave1/distilled/` (visual-qa-loop.md, craft-recipe.md, component-state-matrix.md), from 118 atlas sources in `research/data-collect/wave1/`. Values marked ⚠️ are unverified GRAAL defaults, never cite as research.
