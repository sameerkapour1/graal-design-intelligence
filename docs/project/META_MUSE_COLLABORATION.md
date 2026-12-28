# Working with Meta Muse and Muse Code

**Purpose:** Define a safe, cost-aware way to use Meta's agents as collaborators on GRAAL. This guide distinguishes Meta's personal agent from its coding agent.

## Product distinction

### Muse personal agent

Meta describes Muse as a personal AI agent running in a dedicated Muse Secure VM with its own browser. It can act across supported apps and is accessible through the Muse app or WhatsApp. It may be useful for reminders, planning, and supported web/app tasks.

Do not assume that the personal Muse app can be invited as a GitHub collaborator, clone repositories, review code, or push commits. We have not verified a supported GitHub integration for this workflow.

Official overview: https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/

### Muse Code

Muse Code is Meta's terminal/CI coding agent built for Muse Spark. It can plan, edit files, and run commands under approval and OS sandbox controls. On supported builds, it provides subagents, multi-agent workflows, and session messaging between independent sessions.

Official docs:
- Overview: https://dev.meta.ai/docs/muse-code
- Workflows: https://dev.meta.ai/docs/muse-code/workflows
- Session messaging: https://dev.meta.ai/docs/muse-code/session-messaging
- Permissions and safety: https://dev.meta.ai/docs/muse-code/permissions
- Auth and billing: https://dev.meta.ai/docs/muse-code/auth
- Pricing: https://dev.meta.ai/docs/pricing-rate-limits

## Recommended GRAAL use

Use Muse Code as a second opinion, not as an unrestricted co-owner.

**Reviewer session (read-only):**
- Inspect a named PR or branch.
- Check architectural fit, test coverage, security, data loss risks, CLI behavior, and documentation accuracy.
- Return findings with exact file/line references and commands to reproduce.
- Do not edit files, merge, push, delete, or change repository settings.

**Implementation session (isolated worktree):**
- Work on one issue with explicit acceptance criteria.
- Use a separate Git worktree/branch.
- Add tests with the implementation.
- Commit changes on its branch and open a PR.
- Never share a writable worktree with another agent.

Meta documents session messaging as coordination among independent sessions; a receiving session may need to approve a peer. Messages from peers cannot grant permissions or approve tool calls. Workflows can coordinate child agents and phases, but the feature may not be available on every build/platform and can increase token consumption.

## Install and verify (only when a suitable computer is available)

Meta documents these installation commands:

```bash
# macOS / Linux
curl -fsSL https://dev.meta.ai/install.sh | bash

# Windows PowerShell
irm https://dev.meta.ai/install.ps1 | iex

# Verify install
muse --version
```

Then:
1. Review Meta's current installation, security, privacy, and billing docs.
2. Start in a disposable clone of GRAAL, not the only copy and not the default branch.
3. Trust the workspace only after reviewing its project instructions, hooks, and scripts.
4. Keep the default approval and sandbox layers on; avoid `--yolo`, `--disable-approval`, and `--disable-sandbox`.
5. Start with a read-only review. Only use an isolated worktree for any implementation.
6. Record the model/version, tool version, plan/usage mode, prompt, commit, and review evidence.

## Cost and privacy

Muse Code requires a Meta credential. Meta documents browser sign-in or API-key authentication, plus subscription and pay-as-you-go options. Do not assume browser sign-in means unlimited or free use. Check the account plan and usage controls first.

Meta documents a Standard mode where submitted content is not used to train Meta models. Its subscription Contributor mode offers more usage in exchange for permission to use prompts, code, files, context, and responses to train future models; the docs state subscription plans default to Contributor mode, with a settings control to switch it off. For GRAAL, keep Contributor mode off unless the repository owner explicitly chooses otherwise after reviewing the terms.

Never paste GitHub tokens, passwords, API keys, private customer data, or signing secrets into a prompt. Do not put secrets in the repository. Use local secret stores or CI secrets only when a task genuinely needs them.

## Constraints and fallback

- Muse Code runs on macOS, Linux, and Windows.
- Meta's docs describe session messaging on macOS/Linux; it is unavailable on Windows in the current docs.
- Workflow orchestration availability depends on installed build and rollout.
- A browser-hosted personal Muse agent is not automatically an accessible coding environment.
- If the owner has only a phone and no remote terminal/computer, do not ask them to install a desktop CLI on the phone. Keep the task in the queue and continue with GitHub-based review or the current assistant's available tools.

## GRAAL's non-negotiable collaboration rules

- GitHub files and PRs remain the source of truth.
- One writer per worktree.
- Every implementation receives a separate review and CI run.
- The repository owner approves merges, releases, external permissions, and spending.
- No force-pushes, destructive cleanup, or broad permission grants without explicit approval.
