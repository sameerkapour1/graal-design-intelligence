# MCP and connector integration policy

MCP can provide structured context and tool access to an agent. It does not add design judgment by itself. Choose connectors based on a documented need and keep their permissions narrow.

## Recommended connector roles

| Need | Candidate | Notes |
|---|---|---|
| Design file context and Figma canvas operations | [Official Figma MCP](https://developers.figma.com/docs/figma-mcp-server/) | Hosted/proprietary service; access, write operations, seat requirements, rate limits, and terms can change. |
| Browser debugging and live page inspection | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Use in a local development browser; inspect network and console output for sensitive data. |
| Real browser interaction and screenshots | [Playwright](https://playwright.dev/) / [Playwright CLI](https://github.com/microsoft/playwright) | Local automation is a strong default; prefer controlled test data. |
| Component knowledge | [Storybook](https://storybook.js.org/) and its [MCP addon](https://storybook.js.org/addons/@storybook/addon-mcp) | Expose documented components and states to agents; check addon maturity. |
| Product reference search | [Mobbin skills](https://github.com/mobbin/skills), [Inspo MCP](https://github.com/Nutlope/inspo) | Reference data may be commercial or hosted. Do not pass private project information without approval. |
| Motion documentation | [Motion MCP](https://motion.dev/) | Optional documentation retrieval; local library usage remains separate. |

## Figma remote server example

Figma's documented remote MCP endpoint is currently `https://mcp.figma.com/mcp`. A minimal generic HTTP MCP configuration may look like this in clients that support the same schema:

```json
{
  "servers": {
    "figma": {
      "type": "http",
      "url": "https://mcp.figma.com/mcp"
    }
  }
}
```

This is illustrative, not universal. Follow your agent's current MCP client setup and Figma's current authorization, seat, plan, and rate-limit requirements. Do not copy credentials into a repository.

## Security checklist

- Confirm the connector's publisher and canonical repository/domain.
- Review current documentation, permissions, tool list, and data handling.
- Prefer local or read-only capabilities unless writing is necessary.
- Ask before editing a shared Figma library, creating public files, or changing external systems.
- Use a sandbox/branch for unfamiliar servers and skills.
- Do not transmit production credentials, regulated data, customer data, or private source files to unapproved services.
- Pin package versions where possible and monitor security advisories.
- Remove connectors that are no longer used.

## Current Figma caveat

The current Figma MCP documentation describes a remote server with canvas-write features. Writing outside drafts requires the remote server and a Full seat; read-tool limits vary by plan/seat. For example, Figma currently documents a low monthly read-call allowance for Starter and View/Collab seats, while Dev/Full seats on qualifying paid plans use per-minute limits. These policies can change; check [Figma's live plan/permissions guidance](https://developers.figma.com/docs/figma-mcp-server/) before depending on the integration. This is why the Figma path is optional and GRAAL keeps a code-first route.
