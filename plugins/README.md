# Plugins

Place repo-local plugins in this folder.

Recommended shape:

```text
plugins/
`-- my-plugin/
    |-- .codex-plugin/
    |   `-- plugin.json
    `-- skills/
```

If a plugin should show up in your repo-local marketplace catalog, add an entry to `.agents/plugins/marketplace.json` or use the scaffolding script with `-AddToMarketplace`.

## Catalog

- `jira-mcp`: Jira-first Atlassian Rovo MCP plugin with a bundled MCP server configuration and usage skill.
