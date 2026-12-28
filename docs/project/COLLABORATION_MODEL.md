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

## Meta AI collaborators: Muse and Muse Code

The owner meant Meta's Muse. There are two relevant Meta products; do not confuse them:

- **Muse (personal AI agent):** Meta describes it as a personal agent that works through a dedicated secure VM and browser, accessed through the Muse app or WhatsApp. This may help with planning and general project tasks, but the public product information we reviewed does not establish a supported GitHub repository write/review integration for our use case.
- **Muse Code (coding agent):** Meta's terminal/CI coding agent built for Muse Spark. It can inspect a project, edit code, run commands, and, on supported builds, coordinate subagents and staged workflows. Its session messaging allows independent live sessions to hand off bounded tasks and review requests. Use this for actual coding collaboration if the owner can run it on a supported computer.

Official references:
- Muse personal agent: https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/
- Muse Code overview: https://dev.meta.ai/docs/muse-code
- Workflows: https://dev.meta.ai/docs/muse-code/workflows
- Session messaging: https://dev.meta.ai/docs/muse-code/session-messaging
- Permissions and safety: https://dev.meta.ai/docs/muse-code/permissions
- Authentication and billing: https://dev.meta.ai/docs/muse-code/auth
- Pricing and rate limits: https://dev.meta.ai/docs/pricing-rate-limits

### Recommended GRAAL agent split

| Participant | Best responsibility | Mode |
|---|---|---|
| Muse, Meta personal agent (project steward, owner decision 2026-12-28) | Roadmap, task decomposition, research, repository records, verification, integration synthesis | GitHub connector, approval-gated writes, branch + PR only |
| ChatGPT | Aside: optional reviewer opinion sought by owner, verified by steward before use | No write access, no parallel edits |
| Muse Code implementation session | Scoped implementation on its own branch/worktree | Write, approval-gated |
| Muse Code review session | Independent code, test, security, and maintainability review | Read-only |
| Muse Code | Optional future coding lane if owner gains a suitable computer/budget | Not required; not on critical path |
| Human owner | Product judgement, visual review, merge, release, spending and access approval | Final authority |

### Safe Muse Code trial

1. Do not install or run it on the default branch.
2. Use a local clone or isolated test copy; back up uncommitted work first.
3. Start with a read-only review of one PR. Ask it to return file/line references, test evidence, risks, and unanswered questions; do not allow writes in the review session.
4. If the review is useful, give an implementation session a separate Git worktree and one bounded task.
5. Run the tests, inspect the diff, request a separate review, and merge only through the normal GitHub PR path.
6. Confirm the account's current plan and usage allowance before use. Meta documents subscription and pay-as-you-go billing; do not assume the tool is free.
7. Use Standard mode and disable subscription Contributor mode for proprietary or private work unless the owner explicitly opts into its data-use terms. Keep API keys in a local secret store, never in prompts or repository files.
8. Do not use unrestricted/YOLO permissions. Keep approval and sandboxing enabled.

Meta documents that workflows and session messaging availability can vary by build/platform. Session messaging is documented for macOS/Linux; Windows does not currently have that feature in the product documentation we reviewed. If Muse Code cannot run on the owner's current device or account, keep it as a future review lane and use GitHub PR review or another available agent instead.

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
- Check whether subagents/workflows multiply model usage. Keep parallelism narrow.
- No agent should request or write credentials into repository files, prompts, or terminal arguments.
- If the current assistant cannot execute a task in the user's coding environment, it must create a precise handoff rather than claim it has done so.
