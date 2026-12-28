# GRAAL Work Queue

This is the canonical to-do list. Update it whenever work starts, finishes, becomes blocked, or changes priority. Do not maintain a conflicting private checklist.

Status vocabulary: `todo`, `in progress`, `blocked`, `in review`, `done`. A task is done only when its acceptance evidence is recorded in this file or a linked issue/PR.

## P0 — project continuity and safe delivery

| ID | Task | Owner | Status | Acceptance evidence |
|---|---|---|---|---|
| GRAAL-001 | Review and merge the project operating-model PR after human review | Repository owner | in review | PR #1 reviewed and merged by owner |
| GRAAL-002 | v0.2 archive inspection | Muse (steward) | done — closed as lost | Owner confirmed 2026-12-28 they do not have the ZIP; recorded in STATE.md; no import, no chasing |
| GRAAL-002b | Design Stage 1 validation/benchmark protocol and get owner approval | Muse (steward) | done | Protocol approved 2026-12-28, merged PR #2 (18d1f7e) |
| GRAAL-002c | Execute Stage 1 pilot runs and blind review | Muse (steward) + owner reviewer | todo | 12 evidence packs + pilot report per benchmarks/PILOT_RUN_PLAN.md |
| GRAAL-003 | Publish v0.2 via branch + PR only after GRAAL-002/002b; verify CI and reconcile state | Muse (steward) / CI | blocked by pilot report | PR merged by owner; green CI; commit linked in STATE.md |

## P1 — validate with real products

| ID | Task | Owner | Status | Acceptance evidence |
|---|---|---|---|---|
| GRAAL-004 | Choose a safe public or staging application for browser QA | Repository owner | todo | Authorized URL and scope recorded; no credentials in chat/CLI |
| GRAAL-005 | Run Playwright QA at desktop and mobile viewports | Assistant or local coding agent | todo | Report JSON, screenshots, and reviewed findings |
| GRAAL-006 | Run baseline vs GRAAL-assisted dashboard benchmark | Two independent agent runs | todo | Paired prompts, commits, screenshots, scores, and reviewer evidence |
| GRAAL-007 | Run checkout and marketing benchmark cases | Two independent agent runs | todo | Paired evidence sets and scored reports |

## P2 — collaboration and integration

| ID | Task | Owner | Status | Acceptance evidence |
|---|---|---|---|---|
| GRAAL-008 | (Optional future lane) Evaluate Muse Code if owner gains a suitable computer | Repository owner | todo | Only if device/budget exists; not on critical path |
| GRAAL-009 | Muse personal agent is project steward (owner decision 2026-12-28); ChatGPT is aside — reviewer only via owner, no write access, no parallel edits | Repository owner | done | Owner decision recorded in DECISIONS.md D-010; GitHub connector verified read access, writes approval-gated |
| GRAAL-010 | Validate the Figma MCP workflow using an available account/server | Repository owner + integration tester | todo | Reproducible read-only or token-export workflow and limitations |
| GRAAL-011 | Review skill overlap and external resource licenses | Independent reviewer | todo | Review notes and links to upstream licenses/docs |

## Task discipline

- Every task has one accountable owner; reviewers are separate.
- Parallelize only independent tasks and use separate branches/worktrees.
- Keep PRs small and scoped to one deliverable.
- A failing check is work to diagnose, not a reason to delete or skip the check.
- If a dependency or tool is unavailable, record the blocker and the lowest-cost alternative.
- Close a task only with evidence, not a verbal promise.
