# GRAAL Roadmap

This roadmap is outcome-led. Each stage must pass its exit gate before being labelled complete.

## Stage 0 — Published foundation (v0.1.0)

**Status:** Complete and published.

Includes the original agent skills, design knowledge base, templates, prompts, resource atlas, CLI, tests, and repository governance files.

## Stage 1 — Validation protocol, then engineering toolkit (v0.2.0)

**Status:** Protocol not yet designed; v0.2 archive reported built locally but uninspected — publication is gated, not pending.

Order of work: (a) inspect the v0.2 archive, (b) design and approve the benchmark/validation protocol (Stage 2 cases and rubric) BEFORE publishing engineering changes, (c) publish v0.2 on a branch via PR. Validation design precedes engineering publication so the toolkit is built to be measured.

Deliverables:
- Evidence-backed evaluation schema and CLI.
- Benchmark task briefs and a repeatable comparison protocol.
- Optional Playwright browser QA adapter.
- Figma MCP workflow guide with clear limits.
- Tests, CI coverage, and honest build-status documentation.

Exit gate:
- Archive was inspected (file list + diff vs v0.1.0 recorded) before import, and imported without replacing repository-owned workflow files.
- All 10 or more tests pass in CI.
- All skills and token examples validate.
- CLI help and integration syntax checks pass.
- The published tree contains the new evaluator, benchmark cases, browser adapter, and docs.

## Stage 2 — Real-world validation (v0.3.0)

**Status:** Not started; requires real agent runs and a target application.

Run a small, controlled pilot:
1. Select three benchmark cases: dashboard, checkout, and marketing page.
2. Select at least two agent environments available without requiring a paid upgrade.
3. For each case, run a baseline attempt and a GRAAL-assisted attempt using the same model/version, task brief, constraints, and comparable time/token budget where possible.
4. Capture source commit, prompts, environment, screenshots at desktop and mobile sizes, browser QA output, and reviewer notes.
5. Have at least one independent reviewer score outputs with the same rubric; keep the reviewer blind to run type where practical.
6. Publish results, failures, limitations, and sample size. Do not claim statistical significance from a small pilot.

Exit gate:
- All six paired runs (3 cases × baseline/GRAAL) have traceable artifacts, or any unavailable runs are explicitly marked.
- Every score has evidence and a reviewer.
- Findings produce a prioritized improvement list.

## Stage 3 — Integration hardening (v0.4.0)

**Status:** Partially prototyped; field validation pending.

Priorities:
- Make the Playwright adapter easy to install and run in a user's own app.
- Add optional axe-core checks with triage guidance.
- Test output/report stability and failure behavior.
- Validate Figma MCP workflows against current Figma/MCP capabilities; only implement API automation when a supported, secure interface is available.
- Add adapters only when there is a user-tested use case.

Exit gate:
- Integration smoke tests pass in CI.
- At least one authorized demo/staging app has a published QA report.
- Setup, security, and rollback instructions are verified.

## Stage 4 — Stable release (v1.0.0)

**Status:** Long-term target.

Proposed release criteria:
- Clean install and documented quick start on supported environments.
- CI passes on supported Python and Node versions.
- Benchmark pilot completed and published.
- Browser QA is tested on a real application.
- All quality claims are bounded by documented evidence.
- No known critical security or data-loss issue.
- Maintainer, contribution, release, and compatibility policies are in place.

## Out of scope until evidence justifies it

- Large agent orchestration frameworks.
- Mandatory hosted services or paid APIs.
- Automatic bidirectional Figma sync.
- Autonomous changes to a user's main branch.
- More skills whose value is not demonstrated by a benchmark or real usage.
