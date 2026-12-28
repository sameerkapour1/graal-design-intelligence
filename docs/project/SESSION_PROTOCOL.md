# GRAAL Session Protocol

This protocol prevents project drift across chats, context resets, tools, and agent handoffs.

## At the start of every work session

1. Read `docs/project/CHARTER.md`, `STATE.md`, `WORK_QUEUE.md`, and the recent entries in `DECISIONS.md`.
2. Inspect the actual repository branch and latest commit. Do not trust remembered hashes.
3. Check the working tree and existing local changes before editing.
4. Choose one task with a clear acceptance test.
5. State the target branch, files expected to change, risk, and rollback path.

## During work

- Use a feature branch; avoid writing to main.
- Keep one writer per worktree.
- Make small commits at meaningful checkpoints.
- Do not delete or bulk-overwrite files to make a test pass.
- Run relevant tests after each substantive change.
- Keep evidence: commit SHA, command, result, and any limitations.
- Stop and report if a tool fails, permissions are missing, or assumptions no longer hold.

## At the end of every work session

1. Record what changed and link the branch/PR/commit.
2. Update `STATE.md` with verified facts only.
3. Update `WORK_QUEUE.md` statuses and next actions.
4. Append decisions to `DECISIONS.md`.
5. Record failing and unrun checks; do not hide them.
6. Leave one concrete next action for the next session.

## Status report format

- **Goal:** one sentence.
- **Completed:** changes actually made.
- **Evidence:** commit/PR, tests, CI logs, screenshots.
- **Not done:** work not attempted or not verified.
- **Risks/blockers:** explicit.
- **Next action:** one accountable step.

## Recovery and rollback

- Never rewrite the default branch history.
- For a bad PR, close or update the branch; do not delete data to hide it.
- For a bad merge, prefer a revert commit.
- Before a wide import or migration, record the base commit and inspect the exact file list.
- Preserve uploaded source archives until the import and post-import checks are verified; remove them only as an explicit cleanup step after successful verification.
