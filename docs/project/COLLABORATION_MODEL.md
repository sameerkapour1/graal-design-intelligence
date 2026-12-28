# GRAAL Collaboration Model

## Roles

| Role | Responsibility | Authority |
|---|---|---|
| Product owner (repository owner) | Mission, scope, priorities, risk tolerance, release approval | Final decision-maker |
| Project steward / orchestrator | Maintain state, break work into tasks, coordinate handoffs, report evidence | No unilateral release or destructive authority |
| Implementer agent | Make one scoped change on an isolated branch/worktree | May propose; may not self-approve |
| Independent reviewer | Inspect diff, tests, security, scope, and evidence | Can request changes; does not decide product strategy |
| QA / benchmark operator | Run deterministic checks, browser tests, and paired benchmark tasks | Reports results and limitations |
| Human design reviewer | Assess usability, visual quality, accessibility, and product fit | Human judgement is required for subjective acceptance |

An AI can cover more than one role across different tasks, but it must not be the only implementer and approver for the same change.

## Why collaborate with MUSE?

The current project reference is **MUSE — Memory-Unified Skills & Execution**, upstream: https://github.com/myths-labs/muse (MIT). Its published description positions it as a project notebook and continuity runtime: it stores roles, decisions, progress, unresolved issues, evidence, and next actions, and supports handoffs between compatible coding assistants.

MUSE is not itself a human GitHub account that can be invited as a repository collaborator. It is also not a replacement for a code reviewer or for GRAAL's design intelligence. It may be useful as a local continuity companion when work is done in Codex or Claude Code. Its website describes native shared continuity for those clients; other tools are described as using skill adapters rather than equivalent certified continuity.

Recommended division:
- **GRAAL:** design and engineering knowledge, quality rubric, skills, tools, and benchmarks.
- **MUSE (optional):** session continuity, saved work lanes, handoffs, and cross-session project notes.
- **GitHub:** canonical files, issues, branches, pull requests, tests, and evidence links.
- **Human owner:** scope, safety, quality judgement, merge/release, and external access approval.

Do not install MUSE automatically into the project owner's environment from this chat. First review the current upstream installation guide, inspect scripts and hooks, back up the workspace, install in a test copy, verify save/resume and rollback, and then decide whether to adopt it.

## Multi-agent collaboration protocol

1. The steward selects one task from `WORK_QUEUE.md` and writes acceptance criteria.
2. A research agent may gather evidence read-only.
3. One implementer owns one branch/worktree and records commits.
4. A second agent reviews the diff without modifying the same worktree.
5. CI and task-specific tests run.
6. A human owner reviews high-impact, subjective, or destructive changes.
7. The steward updates `STATE.md`, `WORK_QUEUE.md`, and `DECISIONS.md` as needed.

Never let multiple agents make concurrent edits to the same files. For parallel work, assign disjoint file ownership and separate branches/worktrees.

## Free-tier operating constraints

- Do not assume paid model, API, browser, or design-tool access.
- Use the tools already available to the owner first.
- Keep a small number of high-value agents; multiple agents are not automatically better.
- Research and review can be read-only and cheap; delegate implementation only when a local coding runtime is available.
- No agent should request or write credentials into repository files, prompts, or terminal arguments.
- If the current assistant cannot execute a task in the user's coding environment, it must create a precise handoff rather than claim it has done so.
