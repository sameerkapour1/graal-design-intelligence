# GRAAL Decision Log

Record decisions that affect architecture, scope, security, project operations, or public claims. New decisions are appended with date and rationale; do not silently rewrite historical decisions.

## D-001 — GitHub is the canonical project record

**Date:** 2026-12-28  
**Decision:** The repository is the durable source of truth for the charter, status, work queue, decisions, implementation, and evidence links. Chat is an interface, not the only memory store.  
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
**Consequence:** Prefer tools already available to the owner; never enable metered model APIs or paid services without explicit approval.

## D-007 — Meta Muse collaboration (corrected 2026-12-28; see D-010)

**Date:** 2026-12-28  
**Correction:** The project owner meant Meta's Muse, not the unrelated MUSE repository previously researched. The earlier reference to myths-labs/muse was a misunderstanding and must not be treated as the intended collaborator.  
**Decision:** Evaluate Meta's Muse personal agent and, for repository engineering, Meta's separate Muse Code terminal/CI coding agent. Muse Code is the directly relevant coding tool: Meta documents subagents, staged/parallel workflows, independent sessions, session messaging, and Git worktree isolation.  
**Limits:** Meta's Muse personal agent is not known to us as a GitHub bot account that can simply be invited to this repository. Muse Code is run by a person in a project workspace; GitHub collaboration still happens through branches and pull requests. Some workflow features are rollout/build dependent, and session messaging is documented for macOS/Linux, not Windows.  
**Cost/privacy:** Muse Code requires Meta authentication. Meta documents subscription and pay-as-you-go billing; assume no free allowance unless the owner's account explicitly confirms it. Subscription Contributor mode can use submitted prompts, code, files, context, and responses to train future models; keep it off for GRAAL unless the owner explicitly chooses otherwise.  
**Consequence:** Keep GitHub project records canonical. Trial Muse Code only with an isolated clone/worktree, read-only review task first, no credentials in prompts, standard/non-training mode, and a spending limit of zero unless the owner approves a budget. Meta Muse personal-agent access can be explored separately; do not give it repository write permissions without an explicit security review.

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

## D-010 — Muse is steward; ChatGPT aside

**Date:** 2026-12-28
**Decision:** The owner chose Muse (Meta personal agent) as GRAAL project steward and collaborator. ChatGPT, which built v0.1.0 and drafted this operating model, is set aside: no repository write access, no steward role, no parallel edits. Its opinion may be sought by the owner as a reviewer and must be verified by the steward before use.
**Verified facts:** Muse is connected to this repository through the GitHub connector as the owner account, with the GRAAL repository selected. Read access, cloning, diffing and test runs were verified 2026-12-28 (Stage 0). Writes are approval-gated; Muse cannot create tags/releases through the connector (owner created v0.1.0 by phone). Earlier claims in this branch that Muse probably cannot clone/review/push were wrong and are superseded.
**Consequence:** One writer/steward at a time (D-004). Muse Code remains an optional future lane only if the owner gains a suitable computer and budget; it is not required.
