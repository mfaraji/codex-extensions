---
name: jira-mcp
description: Use when Codex should work with Jira through the Atlassian Rovo MCP Server, including searching Jira issues, summarizing assigned work, creating or updating issues from notes/specs, linking Jira work to Confluence context, or checking Atlassian project activity. This skill depends on the bundled atlassian-rovo-mcp MCP server and an authenticated Atlassian Cloud account with the necessary Jira permissions.
---

# Jira MCP

## Overview

Use the bundled `atlassian-rovo-mcp` MCP server for Jira work. The server connects to Atlassian's Rovo MCP endpoint through `mcp-remote`, then opens Atlassian authentication when needed.

The Atlassian Rovo MCP Server can expose Jira, Confluence, and Compass tools. Treat this plugin as Jira-first, but use related Confluence or Compass tools when the user asks for cross-linked Atlassian context.

## Connection

The plugin MCP config starts:

```powershell
npx -y mcp-remote@latest https://mcp.atlassian.com/v1/mcp/authv2
```

Expect a browser-based OAuth flow on first use or after token expiry. Do not ask the user for Jira passwords or API tokens unless they explicitly choose an API-token setup and confirm their Atlassian admin allows it.

## Workflow

1. Confirm the user wants to act in Jira before making write operations such as creating, updating, transitioning, or linking issues.
2. Use read operations first to resolve project keys, issue IDs, assignees, statuses, and existing related work.
3. For issue creation from notes, convert each item into a clear summary, description, issue type, priority, and acceptance criteria when available.
4. For updates, preserve existing issue context and make the smallest change that satisfies the request.
5. Summarize completed Jira changes with issue keys and links when the MCP tool returns them.

## Safety

- Respect the user's existing Atlassian permissions; do not imply access beyond what the MCP server provides.
- Ask for confirmation before bulk writes, status transitions, destructive changes, or edits that could notify many people.
- If organization controls block access, mention that an Atlassian admin may need to allow the MCP client domain or adjust Rovo MCP settings.
- If IP allowlisting blocks access, tell the user the network or VPN IP may need to be allowlisted for Jira or Rovo.

## References

- Atlassian Rovo MCP Server getting started: `https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/`
- Atlassian desktop client setup: `https://support.atlassian.com/atlassian-rovo-mcp-server/docs/setting-up-ides/`

