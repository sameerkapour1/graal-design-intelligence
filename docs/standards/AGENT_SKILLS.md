# Agent Skills interoperability

GRAAL uses the open Agent Skills format: a skill is a directory containing a `SKILL.md` with YAML frontmatter (`name`, `description`, optional metadata) and task instructions. See https://agentskills.io/ for the current specification and supported metadata.

Keep skills:
- narrowly scoped and discoverable;
- explicit about when to use and when not to use them;
- action-oriented and testable;
- free of unnecessary duplication;
- honest about external dependencies and permissions.

Skills are not automatically safe. Review referenced scripts, commands, and MCP permissions before installing. Different agents may support different metadata, paths, or tool invocation mechanisms; use the relevant current client documentation.
