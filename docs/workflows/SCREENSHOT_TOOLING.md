# GRAAL Screenshot Tooling — Verified Working (2026-12-28)

## What works (proven)
Workspace-local **Chromium Headless Shell r1148 (Chromium 131)** driven by Python Playwright in a venv.
Proof: `proof/case01-X-390.png` (780×1688 @2x), `proof/case01-X-1280.png` (1280×800), visually inspected — real render, charts/KPIs/alerts correct. Bonus finding: case01-X has horizontal overflow at 390 (report.json flags it).

## Use it
```bash
cd ~/workspace/graal/tools
.venv/bin/python shot.py <file.html> <outdir> [--full]
# → <name>-390.png, <name>-1280.png, <name>-report.json (console errors + overflow)
```
Direct CLI fallback (no Playwright):
```bash
browsers/headless-shell/chrome-linux/headless_shell --no-sandbox --disable-gpu \
  --hide-scrollbars --window-size=390,844 --screenshot=out.png file:///abs/path.html
```

## Setup from scratch (~1 min, if tools/ wiped)
```bash
python3 -m venv ~/workspace/graal/tools/.venv
~/workspace/graal/tools/.venv/bin/pip install playwright
cd ~/workspace/graal/tools
curl -L -o shell.zip "https://cdn.playwright.dev/dbazure/download/playwright/builds/chromium/1148/chromium-headless-shell-linux.zip"
unzip -q shell.zip -d browsers/headless-shell && rm shell.zip
```

## What failed and why (do not retry)
- No system chromium/chrome/wkhtmltoimage/weasyprint installed.
- `playwright install --only-shell chromium` — downloader fails in this sandbox (proxy/socket), stalls ~3 min then errors. **Use curl direct to cdn.playwright.dev instead** (100MB in ~5s).
- System/bundled Chrome routes reported WebGL domain-policy blocks in pilot run-logs.
- Google Fonts may fail in headless (proxy not passed to browser): screenshots can show fallback fonts. Judge layout, note font caveat, 0 JS errors is the console gate.

## Fallback ladder for agents
1. `shot.py` (Playwright + local headless shell) — states, console, overflow, full-page.
2. headless_shell CLI `--screenshot` — viewport only, no interaction.
3. Re-run curl setup above if binary missing.
4. Static code critique ONLY if 1–3 impossible — log as NOT visually verified (QA law: run doesn't count as evidence).

## Cost
browsers/ 309MB + .venv/ 185MB in workspace. Free, no account. Keep — deleting re-breaks every pilot.
