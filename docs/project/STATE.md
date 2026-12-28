# GRAAL Project State

**Last reconciled:** 2026-12-28  
**Canonical repository:** https://github.com/sameerkapour1/graal-design-intelligence  
**Published branch:** `main`  
**Last inspected main commit:** `fc50d38e04de36964bff8f998b251d1501c6f7ff`  
**Current project phase:** v0.2 engineering package verification and publication  
**Owner:** repository owner

## Verified facts

| Item | State | Evidence |
|---|---|---|
| Public GitHub repository | Published | Repository metadata and accessible main branch |
| v0.1 source foundation | Published | 80 tracked files at the successful import commit |
| CI configuration | Present | `.github/workflows/ci.yml` on main |
| v0.2.0 source archive | Built locally; not yet imported to main | Local archive `GRAAL-v0.2.0.zip`; ZIP integrity check passed |
| v0.2.0 Python tests | Passed locally | 10/10 tests passed on 2026-12-28 |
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

Publish the verified local v0.2.0 archive using the repository's existing `Import complete GRAAL source archive` workflow, then verify the v0.2 files on main and inspect the CI result. The repository owner performs the mobile upload of the ZIP if no direct binary upload path is available to the current assistant connection.
