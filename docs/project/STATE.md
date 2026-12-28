# GRAAL Project State

**Last reconciled:** 2026-12-28  
**Canonical repository:** https://github.com/sameerkapour1/graal-design-intelligence  
**Published branch:** `main`  
**Last inspected main commit:** `fc50d38e04de36964bff8f998b251d1501c6f7ff`  
**Current project phase:** Stage 0 freeze complete (v0.1.0 tagged); Stage 1 protocol approved and merged (PR #2); v0.2 archive recorded lost 2026-12-28; next is pilot runs with frozen v0.1.0  
**Owner:** repository owner

## Verified facts

| Item | State | Evidence |
|---|---|---|
| Public GitHub repository | Published | Repository metadata and accessible main branch |
| v0.1 source foundation | Published and frozen | 80 tracked files at import commit `982bb82`; release/tag `v0.1.0` points at `982bb829cc4d1baf63d4cc6990bd44ed5c7f2fa2` (verified live 2026-12-28) |
| Main after v0.1 | CI-only changes | 81 files on main; post-import commits touch only workflow files; no v0.2 source published |
| CI configuration | Present | `.github/workflows/ci.yml` on main |
| v0.2.0 source archive | LOST / unverified — closed 2026-12-28 | Owner confirmed they do not have the ZIP; it existed only in the crashed ChatGPT session. Do not chase, import, or cite its claims. Claimed features are rebuild candidates only |
| v0.2.0 Python tests | Unverified claim, archive lost | 10/10 was claimed; no archive exists to re-run. Treat as no evidence |
| Agent skill validation | Passed locally | 10/10 skills validated |
| Token sanity check | Passed locally | Example token file passed the GRAAL validator |
| Browser adapter syntax | Passed locally | Node `--check` passed |
| Browser run on a real product | Not run | No authorized target URL supplied |
| Benchmark comparison | Not run | Task briefs exist; no baseline/GRAAL results collected |
| Figma integration | Guide only | No API client or two-way sync is claimed |

## v0.2 status

There is no v0.2 package. The claimed additions (evaluation command, benchmark briefs, Playwright adapter, Figma guide) were never inspected and the archive is lost. Benchmark briefs now exist independently in `benchmarks/cases/` under the approved protocol. Evaluator/Playwright/Figma work may be rebuilt later, informed by pilot evidence, on branches via PR.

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

Run the Stage 1 pilot per `benchmarks/PROTOCOL.md` and `benchmarks/PILOT_RUN_PLAN.md` using frozen GRAAL v0.1.0 (`982bb82`): 3 cases x 2 arms x 2 repetitions, blinded review, evidence packs. No v0.2 rebuild or publication before pilot report and owner approval.
