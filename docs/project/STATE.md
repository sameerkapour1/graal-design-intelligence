# GRAAL Project State

**Last reconciled:** 2026-12-28  
**Canonical repository:** https://github.com/sameerkapour1/graal-design-intelligence  
**Published branch:** `main`  
**Last inspected main commit:** `fc50d38e04de36964bff8f998b251d1501c6f7ff`  
**Current project phase:** Stage 0 freeze complete (v0.1.0 tagged); next is v0.2 archive inspection + Stage 1 validation/benchmark protocol before any v0.2 publication  
**Owner:** repository owner

## Verified facts

| Item | State | Evidence |
|---|---|---|
| Public GitHub repository | Published | Repository metadata and accessible main branch |
| v0.1 source foundation | Published and frozen | 80 tracked files at import commit `982bb82`; release/tag `v0.1.0` points at `982bb829cc4d1baf63d4cc6990bd44ed5c7f2fa2` (verified live 2026-12-28) |
| Main after v0.1 | CI-only changes | 81 files on main; post-import commits touch only workflow files; no v0.2 source published |
| CI configuration | Present | `.github/workflows/ci.yml` on main |
| v0.2.0 source archive | Reported built locally; NOT inspected by current steward; not imported | Archive is not in the steward's possession; owner to supply ZIP for inspection before any import decision |
| v0.2.0 Python tests | Reported passed locally (unverified) | 10/10 claimed 2026-12-28; must be re-run by steward on the inspected archive |
| Agent skill validation | Passed locally | 10/10 skills validated |
| Token sanity check | Passed locally | Example token file passed the GRAAL validator |
| Browser adapter syntax | Passed locally | Node `--check` passed |
| Browser run on a real product | Not run | No authorized target URL supplied |
| Benchmark comparison | Not run | Task briefs exist; no baseline/GRAAL results collected |
| Figma integration | Guide only | No API client or two-way sync is claimed |

## Current v0.2 package

The local v0.2 package adds:
- An evidence-backed evaluation command and rubric.
- Three benchmark briefs: analytics dashboard, checkout flow, and product marketing page.
- An optional Playwright browser QA adapter with screenshots, browser/network observations, and optional axe-core findings.
- A Figma MCP workflow guide (manual/agent-mediated, not automatic synchronization).
- Evaluation and validation documentation.

These additions are not published on `main` as of the commit recorded above. Do not describe v0.2 as released until the archive has been imported, the repository tree checked, and CI is green.

## Evidence labels

Use only these status terms:
- **Verified:** directly checked in the repository or by a recorded test result.
- **Built locally:** present in a local workspace/package but not yet published.
- **In review:** available in a branch or pull request, not merged.
- **Pending external run:** requires an agent, application URL, device, account, or human reviewer.
- **Blocked:** a named dependency prevents progress.
- **Not started:** no implementation or evidence exists.

Never infer "done" from an intention, a generated file, a green import workflow alone, or a test that was not run.

## Next action

Do NOT publish the v0.2.0 archive yet. Sequence: (1) owner supplies the v0.2 ZIP to the steward (Muse) for inspection — file list, diff vs v0.1.0, tests re-run; (2) Stage 1 validation/benchmark protocol is designed and approved; (3) only then is v0.2 built/published on a branch via PR with owner approval. Importing an uninspected archive is prohibited.
