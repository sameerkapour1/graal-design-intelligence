# GRAAL Stage 1 Pilot Run Plan (2026-12-28)
Protocol: benchmarks/PROTOCOL.md (approved, PR #2). GRAAL version under test: v0.1.0 frozen at 982bb82. The claimed v0.2 archive is lost/unverified and plays no part.

## Runs
12 runs: cases 01 dashboard, 02 checkout, 03 marketing x arms A baseline / B GRAAL-assisted x repetitions R1/R2.
- Same model/version and environment for both arms of a pair; record exact model, date, settings.
- Fresh isolated workspace/session per run; arm A receives brief only; arm B receives brief + GRAAL v0.1.0 skills/brain/workflow installed, and must follow its workflow (discover -> art direct -> systemize -> build -> critique -> test).
- Comparable budget per run: one continuous session, no human design hints mid-run; steward may only fix infrastructure failures, logged.
- Run order randomised across the 12; prompts verbatim archived. Crashes/timeouts/refusals are recorded as run outcomes, not silently retried; one infrastructure retry allowed if failure is provably environmental, both attempts logged.

## Capture per run (evidence pack)
benchmarks/results/<case>-<arm-sealed>-<rep>/ containing: prompt, model/date, duration, source files, screenshots 390x844 + 1280x800 full-page, browser QA notes (console errors, horizontal overflow, contrast spot checks), steward run log. Arm identity sealed in a separate key file not shown to reviewers until scoring is complete; outputs relabelled X/Y per pair with randomised side.

## Review
1. Owner blind pairwise vote per pair (6 pairs) after full view/scroll at both viewports, plus rubric scores using benchmarks/RUBRIC.md. Target <=60 minutes total, can split into two sessions.
2. Steward rubric scoring blind where practical; any conflict (steward ran arms) declared in report.
3. Optional independent reviewer / blind AI reviewer via owner; labelled as such.
Report: paired win/loss/tie, per-dimension paired differences, variance across repetitions, failure modes, reviewer agreement. No percentage-improvement or significance claims (pilot, n small).

## Gates after pilot
- Consistent GRAAL advantage >=2 of 3 cases, no accessibility/responsive regression: wording allowed is "pilot evidence GRAAL helps"; plan Phase B expansion + v0.2 rebuild spec informed by failures.
- Tie/loss, or decoration-only wins: fix brain/skills first; no v0.2 engineering publication.
- Either way: publish pilot report in repo via PR, including failures.
