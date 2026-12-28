# GRAAL Work Queue

This is the canonical to-do list. Update it whenever work starts, finishes, becomes blocked, or changes priority. Do not maintain a conflicting private checklist.

Status vocabulary: `todo`, `in progress`, `blocked`, `in review`, `done`. A task is done only when its acceptance evidence is recorded in this file or a linked issue/PR.

## P0 — protect continuity and publish v0.2

| ID | Task | Owner | Status | Acceptance evidence |
|---|---|---|---|---|
| GRAAL-001 | Upload `GRAAL-v0.2.0.zip` to repository root and run the import workflow | Repository owner + assistant | todo | Successful workflow run and v0.2 files present on main |
| GRAAL-002 | Verify CI on the imported v0.2 commit | Assistant / CI | blocked by GRAAL-001 | Green CI run; logs linked in project state |
| GRAAL-003 | Reconcile manifest, README, build status, and published file tree | Assistant | todo | File counts and version fields checked against main |

## P1 — validate with real products

| ID | Task | Owner | Status | Acceptance evidence |
|---|---|---|---|---|
| GRAAL-004 | Choose a safe public or staging application for browser QA | Repository owner | todo | Authorized URL and scope recorded; no credentials in chat/CLI |
| GRAAL-005 | Run Playwright QA at desktop and mobile viewports | Assistant or local coding agent | todo | Report JSON, screenshots, and reviewed findings |
| GRAAL-006 | Run baseline vs GRAAL-assisted dashboard benchmark | Two independent agent runs | todo | Paired prompts, commits, screenshots, scores, and reviewer evidence |
| GRAAL-007 | Run checkout and marketing benchmark cases | Two independent agent runs | todo | Paired evidence sets and scored reports |

## P2 — improve collaboration and integration

| ID | Task | Owner | Status | Acceptance evidence |
|---|---|---|---|---|
| GRAAL-008 | Trial MUSE continuity workflow alongside GRAAL | Repository owner + compatible coding agent | todo | Installation reviewed, backup/rollback tested, one lane saved and resumed |
| GRAAL-009 | Validate the Figma MCP workflow using an available account/server | Repository owner + integration tester | todo | Reproducible read-only or token-export workflow and limitations |
| GRAAL-010 | Review skill overlap and external resource licenses | Independent reviewer | todo | Review notes and links to upstream licenses/docs |

## Task discipline

- Every task has one accountable owner; reviewers are separate.
- Parallelize only independent tasks and use separate branches/worktrees.
- Keep PRs small and scoped to one deliverable.
- A failing check is work to diagnose, not a reason to delete or skip the check.
- If a dependency or tool is unavailable, record the blocker and the lowest-cost alternative.
- Close a task only with evidence, not a verbal promise.
