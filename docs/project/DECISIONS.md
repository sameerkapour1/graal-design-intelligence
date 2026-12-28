# GRAAL Decision Log

Record decisions that affect architecture, scope, security, project operations, or public claims. New decisions are appended with date and rationale; do not silently rewrite historical decisions.

## D-001 — GitHub is the canonical project record

**Date:** 2026-12-28  
**Decision:** The repository is the durable source of truth for the charter, status, roadmap, work queue, decisions, implementation, and evidence links. Chat is an interface, not the only memory store.  
**Reason:** Conversations can be truncated, compacted, unavailable, or resumed with incomplete context.  
**Consequence:** Every meaningful work session must reconcile `STATE.md` and `WORK_QUEUE.md`.

## D-002 — No direct-to-main implementation by default

**Date:** 2026-12-28  
**Decision:** Product and governance changes are made on short-lived feature branches and submitted as pull requests.  
**Reason:** Isolate work, preserve reviewability, and make rollback/recovery straightforward.  
**Consequence:** Never force-push or rewrite the default branch. For urgent fixes, still use a branch and a small PR.

## D-003 — Preserve first; destructive actions require explicit approval

**Date:** 2026-12-28  
**Decision:** No deleting, bulk replacement, renaming, history rewriting, branch deletion, or force-pushing without explicit repository-owner approval after the exact impact is explained.  
**Reason:** Avoid accidental loss and protect the user's existing work.  
**Consequence:** Imports must exclude repository-owned workflow files unless their replacement is separately reviewed. Use additive changes by default.

## D-004 — One active writer per worktree

**Date:** 2026-12-28  
**Decision:** Only one agent writes to a given working tree at a time. Parallel agents use separate branches/worktrees and distinct task scopes.  
**Reason:** Avoid conflicting edits, stale assumptions, and cross-agent overwrites.  
**Consequence:** Integrate parallel work through reviewed PRs, not shared uncoordinated edits.

## D-005 — Independent review before merge

**Date:** 2026-12-28  
**Decision:** The implementer does not act as the sole reviewer of its own changes. A second agent or human reviews the diff and evidence.  
**Reason:** Reduce hallucination, confirmation bias, and regressions.  
**Consequence:** If no second reviewer is available on the free tier, keep the PR open and record the missing review rather than fabricate approval.

## D-006 — Free/local-first core

**Date:** 2026-12-28  
**Decision:** Core GRAAL remains free, local, and dependency-light. Paid models and hosted services are optional, never prerequisites.  
**Reason:** Preserve access for the project owner and contributors on free tiers.  
**Consequence:** Prefer Python standard library, GitHub-hosted public repository workflows, local browser tooling, and existing agent access.

## D-007 — MUSE is an optional continuity companion, not a dependency

**Date:** 2026-12-28  
**Decision:** Evaluate MUSE from https://github.com/myths-labs/muse as an optional project notebook and continuity workflow. Do not treat the MUSE project as a GitHub collaborator identity or assume it can autonomously edit GRAAL.  
**Reason:** MUSE documents persistent project lanes, decisions, progress, evidence, and handoffs; its website describes native continuity support for Codex and Claude Code, while other clients use skill adapters.  
**Consequence:** Keep the same information in GRAAL's repository documents so the project remains understandable without MUSE. Trial install only after reading its current docs, reviewing scripts/hooks, backing up the workspace, and testing rollback.

## D-008 — Evidence labels govern project status

**Date:** 2026-12-28  
**Decision:** Use `verified`, `built locally`, `in review`, `pending external run`, `blocked`, and `not started`.  
**Reason:** Prevent confusing generated artifacts with published and tested features.  
**Consequence:** All status claims link to a commit, CI run, test report, screenshot, issue, or explicit external dependency.

## D-009 — Human owner approves public releases and access

**Date:** 2026-12-28  
**Decision:** The repository owner approves release tags, merges to main, paid service adoption, secrets, and external collaborator permissions.  
**Reason:** AI tools can make mistakes and should not silently expand access or spend.  
**Consequence:** AI may prepare PRs and release notes but cannot claim approval on the owner's behalf.
