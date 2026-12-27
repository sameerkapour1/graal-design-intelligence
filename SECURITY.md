# Security policy

GRAAL itself is designed to run locally and uses Python's standard library for its CLI. It does not collect telemetry or send project files anywhere.

## Third-party skills and MCP servers

Skills, scripts, browser extensions, npm packages, MCP servers, and hosted connectors execute with the permissions of the environment in which they run. Review source code, package provenance, permissions, network behavior, and dependencies before installing. Pin known-good versions or commits. Use a disposable branch or sandbox for unfamiliar tools.

Never expose API keys, access tokens, customer data, private Figma files, or production credentials to untrusted agents or integrations.

Report a security issue privately to the repository maintainer before public disclosure. Do not include live credentials or sensitive user data in issues.
