# Codex Skills Workspace

This repository is set up to be the source of truth for your custom Codex and OpenAI skills and plugins. It gives you a clean place to author skills, bundle them into plugins, and keep reusable scaffolding close at hand.

## Layout

```text
.
|-- .agents/
|   `-- plugins/
|       `-- marketplace.json
|-- plugins/
|-- scripts/
|   |-- new_codex_plugin.py
|   |-- new_codex_skill.py
|   |-- New-CodexPlugin.ps1
|   `-- New-CodexSkill.ps1
|-- skills/
`-- templates/
    |-- plugin/
    `-- skill/
```

## What Goes Where

- `skills/`
  Store standalone skills that you want to version directly in this repo.
- `plugins/`
  Store repo-local plugins. Each plugin should contain a `.codex-plugin/plugin.json`.
- `templates/`
  Starter files used by the scaffolding scripts so new items stay consistent.
- `scripts/`
  Cross-platform Python helpers plus Windows PowerShell helpers for creating new skills and plugins quickly.
- `.agents/plugins/marketplace.json`
  Optional local marketplace catalog for repo-managed plugins.

## Quick Start

Create a standalone skill:

```bash
python scripts/new_codex_skill.py release-notes
```

Create a plugin and add it to the local marketplace file:

```bash
python scripts/new_codex_plugin.py team-tools --include-skill --add-to-marketplace
```

On systems where `python` is not the command name, use `python3` instead. Windows PowerShell equivalents are still available in `scripts/*.ps1`.

## macOS Setup

macOS usually provides `python3`, so use these commands:

```bash
python3 scripts/new_codex_skill.py release-notes
python3 scripts/new_codex_plugin.py team-tools --include-skill --add-to-marketplace
```

For the `jira-mcp` plugin, make sure Node.js and npm are installed so `npx` is available:

```bash
node --version
npx --version
```

If either command is missing, install Node.js from `https://nodejs.org/` or with Homebrew:

```bash
brew install node
```

## Included Skills

- `project-spec-writer`: Organizes project documents and creates or updates a traceable `spec.md` from briefs, notes, requirements, decisions, and related materials.

## Included Plugins

- `jira-mcp`: Connects Codex to Jira through Atlassian's Rovo MCP Server using the current `https://mcp.atlassian.com/v1/mcp/authv2` endpoint.

## Conventions

- Prefer lowercase kebab-case names such as `release-notes` or `github-helper`.
- Keep `SKILL.md` concise and push longer material into `references/` when needed.
- Use `agents/openai.yaml` for OpenAI-facing UI metadata on skills.
- Keep plugin manifests under `plugins/<plugin-name>/.codex-plugin/plugin.json`.
- Treat this repo as your authoring workspace; copy or publish finished assets elsewhere only when needed.

## Agent Notes

Codex agents should read `AGENTS.md` before making structural changes. It documents repo conventions, validation commands, plugin catalog rules, and safety notes for secrets.

## Validation

Run the repo validator after changing scripts, skills, plugins, or catalog files:

```bash
python scripts/validate_repo.py
```

Use `python3` on systems where `python` is not the command name. The validator checks Python scripts, JSON files, and skill metadata.

## Contributing

Use conventional commits for all future changes, such as `feat: add jira helper skill`, `fix: correct plugin manifest`, or `docs: update mac setup`.

## Suggested Workflow

1. Scaffold a new skill or plugin with the Python helpers.
2. Replace the placeholder metadata and prompts.
3. Add any `scripts/`, `references/`, or `assets/` that the skill needs.
4. Version everything here with git as your long-term catalog.
