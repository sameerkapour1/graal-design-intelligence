# Working with Meta Muse on GRAAL

**Owner decision (2026-12-28):** Muse, Meta's personal AI agent, is GRAAL's project steward and collaborator. ChatGPT is set aside as an optional reviewer only (no write access, no parallel edits).

## Verified setup

- Muse runs in a dedicated secure VM with persistent files/memory and a browser, accessed from the owner's phone.
- Muse is connected to this repository through the GitHub connector as the owner account, GRAAL repository selected.
- Verified 2026-12-28: read access, clone, repo-vs-archive diff, test runs (4/4), skill validation (10/10), live tag verification.
- Writes are approval-gated by the owner. Muse cannot create tags/releases through the connector; the owner created release v0.1.0 (tag at `982bb82`) by phone.
- The owner is phone-only (Motorola Moto G15, free tiers). Do not require desktop CLIs, paid models, or paid design tools.

## Operating rules

- Small verifiable stages: one milestone, one branch, tests, diff shown to owner, publish, verify live, report done vs remaining.
- Never "complete everything" in one run; the steward must push back on oversized commands and propose the staged version.
- No deletions, renames, goal changes, or repository changes without an explicit list the owner approves.
- "Done" means tests run and files verified in the repository, with commit hash.
- ChatGPT or any other AI output is source material to verify, not truth.
- No secrets in prompts, chat, or repository files.

## Muse Code (optional future lane)

Meta's separate terminal/CI coding agent may be evaluated only if the owner gains a suitable computer and confirms cost/privacy terms. It is not required for GRAAL and is not on the critical path.
