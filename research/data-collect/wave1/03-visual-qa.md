# GRAAL Data Collect Wave 1 — 03 Visual QA / See-and-Fix Tooling
Verified live via web search 2026-12-28. Free-first. Pilot context: GRAAL 1-2 vs baseline, zero screenshots in 6 runs — visual QA was preached, never exercised.

| # | Name | URL verified | What does | Extraction/integration target | Access/licence | Priority | Pilot metric |
|---|---|---|---|---|---|---|---|
|1|Playwright + toHaveScreenshot|https://documentation.platformos.com/best-practices/end-to-end-testing/visual-regression-testing|Browser automation, screenshots, built-in visual comparison (pixelmatch), viewports/devices|GRAAL render+capture+diff backbone; 390x844 & 1280x800 projects|Free, Apache-2.0 (Microsoft)|P0|Screenshot evidence in 100% runs; regression catches|
|2|Playwright MCP|https://agentscamp.com/tools/playwright-mcp|Agent browser control via accessibility tree, screenshots optional caps|Agent see/interact loop without vision guessing|Free, Apache-2.0, npx @playwright/mcp|P0|Agent inspects own output each iteration|
|3|Chrome DevTools MCP|https://chromium.googlesource.com/devtools/devtools-frontend/+/main/for_agents|Screenshots, console, network, performance traces, Lighthouse, a11y snapshot for agents|Deep debug + perf + console evidence in loop|Free, Apache-2.0, Node+Chrome|P0|Console errors 0; perf/a11y evidence attached|
|4|axe-core|https://www.deque.com/axe/axe-core/|WCAG 2.0-2.2 automated a11y engine, violations/incomplete/passes|Automated a11y gate in every QA run|Free MPL-2.0|P0|Axe violations -> 0 critical/serious|
|5|@axe-core/playwright (via axe wrappers)|https://www.qable.io/knowledge-hub/tools/axe-core|Official Playwright wrapper for axe|One-line a11y in Playwright QA script|Free MPL-2.0|P0|Same as axe, in-loop|
|6|Lighthouse + Lighthouse CI|https://checkops.com/tools/lighthouse-ci|Perf/a11y/best-practices/SEO audits, CI assertions/budgets|Quality gate scores + budgets per surface|Free Apache-2.0|P0|Lighthouse a11y/perf scores tracked, no regression|
|7|Puppeteer|https://developers.google.com/web/updates/2017/04/headless-chrome|Headless Chrome control, screenshots/PDF, CDP|Fallback capture engine, Chrome-only|Free Apache-2.0|P1|Capture reliability|
|8|pixelmatch|https://github.com/mapbox/pixelmatch|Tiny pixel diff with AA detection, diff image output|Diff iteration N vs N-1 and vs baseline/exemplar|Free ISC|P0|Diff ratio reported; unintended change detection|
|9|Storybook + addon-a11y|https://storybook.js.org/docs/10/writing-tests/accessibility-testing|Component workshop, axe per story, vision-defect simulation|Component-state QA (empty/loading/error/hover)|Free MIT|P1|Component states covered + a11y clean|
|10|Chromatic|https://dev.to/kiyoru365/argos-ci-vs-chromatic-vs-cypress-cloud-december-2026-free-visual-regression-frontend-testing-15ee|Hosted Storybook visual/interaction testing, UI review|Optional hosted review UI; free 5,000 snapshots/mo Chrome-only|Free tier; Starter $179/mo|P2|Review workflow if team grows|
|11|Argos CI|https://argos-ci.com/integrations/playwright|Open-source visual regression, local capture, PR diffs, MCP/skills|Hosted diff review free 5,000/mo individual; self-host possible|MIT core; Hobby free, Pro $100/mo|P1|PR visual diffs reviewed|
|12|Percy (BrowserStack)|https://better-design.com/blog/browserstack-percy|Cross-browser cloud re-render visual testing|Optional cross-browser check; free 5,000 screenshots/mo|Free tier; Desktop $199/mo annual|P2|Cross-browser diff count|
|13|Applitools Visual AI|https://www.gappsy.com/tools/applitools/|AI visual diff judging meaningful change, MCP, Figma/Storybook|Reference for AI-diff concept only; too expensive backbone|No free plan; $667/mo annual, 14-day trial|P3|False-positive rate benchmark idea|
|14|BackstopJS|https://checkops.com/tools/backstopjs|Self-hosted screenshot regression, Docker rendering, HTML report|Alternative local VRT; maintainer risk noted|Free MIT, seeking maintainer|P2|Local VRT without vendor|
|15|reg-suit|https://github.com/reg-viz/reg-suit|CLI image comparison, HTML report, S3/GCS baseline storage|Baseline storage pattern for CI|Free MIT|P2|Baseline history per commit|
|16|Lost Pixel|https://github.com/lost-pixel/lost-pixel|OSS Storybook/page VRT — ARCHIVED/sunset, team joined Figma|Do NOT adopt; study config patterns only|MIT but archived|P3|Avoid dead dependency|
|17|Pa11y / pa11y-ci|https://github.com/pa11y/pa11y|CLI a11y via HTML_CodeSniffer + axe runners, CI lists|Second-opinion a11y engine, URL-list audits|Free LGPL-3.0, Node 22.13+|P1|A11y issues axe alone misses|
|18|WAVE (WebAIM)|https://checkops.com/tools/wave|Visual a11y overlay icons on page, contrast checker|Human-readable a11y critique format for reports|Free web/extension; API paid credits|P1|Owner-readable a11y evidence|
|19|Figma MCP (official)|https://better-design.com/blog/figma-mcp|Read/write Figma via MCP; Starter 20 read calls/mo, Dev 200/day, Full 5,000/day Pro|Optional design-file bridge; NOT backbone on Figma Free|Seat-gated; Pro Dev $12/mo annual, Full $16|P2|Design-to-code fidelity when paid|
|20|browser-use|https://github.com/browser-use/browser-use|Python browser agent via CDP/REPL, CLI+MCP screenshot tool|Autonomous browse/critique experiments; pin versions|MIT; cloud paid optional|P2|Agent task completion in browser|
|21|Stagehand (Browserbase)|https://github.com/browserbase/stagehand|act/extract/observe AI primitives + Playwright-style API|Resilient interaction steps in QA flows|MIT free local; Browserbase paid optional|P2|Flow completion without brittle selectors|
|22|Playwright Cloud Browsers MCP (Azure)|https://learn.microsoft.com/en-us/azure/app-testing/playwright-cloud-browsers/quickstart-automate-browser-tasks-remote-mcp|Managed cloud browser via remote MCP|Only if local browser unavailable; Azure cost|Paid Azure subscription|P3|Capture when no local Chrome|
|23|Vitest browser mode screenshots (via Argos comparison)|https://github.com/argos-ci/argos-ci.com/blob/HEAD/articles/best-visual-regression-testing-tools/index.mdx|Component screenshot assertions in Vitest|Component-level diffs in unit workflow|Free MIT|P2|Component regression catches|
|24|Visual Regression Tracker / Screenshotbot OSS (via Argos self-hosted guide)|https://github.com/argos-ci/argos-ci.com/blob/HEAD/articles/self-hosted-visual-regression-testing/index.mdx|Self-hosted review UI options|Study review-UI patterns for GRAAL report|OSS editions, self-host cost|P3|Review UX quality|

## Practical GRAAL see-and-fix loop (free stack)
Stack: Playwright (capture+interact) + axe-core/playwright (a11y) + Lighthouse CI (perf/a11y gate) + pixelmatch (diff) + vision critique by agent/owner vs rubric+exemplars. Optional: Playwright MCP / Chrome DevTools MCP for agent-driven inspection. No paid backbone; Chromatic/Argos/Percy free tiers only as optional review UI.

Loop per surface, minimum 2 iterations before delivery:
1. RENDER: serve static/build locally; Playwright projects 390x844 (mobile, touch, DPR2) and 1280x800; freeze time/data, disable animations for capture, wait fonts+network idle.
2. CAPTURE: full-page + viewport screenshots both sizes; key states (default, hover/focus, empty, loading, error, success) via scripted interactions.
3. MEASURE: axe run (fail critical/serious), Lighthouse (record scores), console/network errors, layout checks (overflow, tap targets >=44px, contrast via axe).
4. SEE: agent views screenshots (vision) side-by-side with brief, rubric, exemplar pack; writes critique list ranked severity: hierarchy, spacing, type, colour, density, alignment, polish, trust.
5. FIX: apply top fixes only; re-render; pixelmatch diff vs previous iteration to confirm intended change, no collateral breakage.
6. REPEAT steps 2-5 at least twice or until critique list has no P0/P1 and axe/Lighthouse gates pass.
7. EVIDENCE PACK: before/after screenshots both viewports, diff image+ratio, axe JSON, Lighthouse scores, critique+fixes log. No evidence = run does not count (pilot rule).
8. REGRESSION: approved screenshots become baselines (toHaveScreenshot in Git); CI fails on unintended diff.

Anti-flake rules: same OS/container for baselines, mask dynamic content, deterministic data, threshold 0.2 + maxDiffPixelRatio 0.01 starting point, never auto-update baselines in CI.

## Verdict
Adopt P0 now: Playwright, Playwright MCP or DevTools MCP, axe-core, Lighthouse CI, pixelmatch. This closes GRAAL's biggest diagnosis gap at $0. Figma MCP and hosted VRT are optional accelerators, never backbone (seat/snapshot limits).
