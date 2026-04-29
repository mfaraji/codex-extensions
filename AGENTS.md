# Agent Guide

This repo is the source of truth for custom Codex/OpenAI skills and local plugins.

## Orientation

- Standalone skills live in `skills/<skill-name>/`.
- Repo-local plugins live in `plugins/<plugin-name>/`.
- Plugin manifests live at `plugins/<plugin-name>/.codex-plugin/plugin.json`.
- Plugin MCP configs live at `plugins/<plugin-name>/.mcp.json` when needed.
- Repo-local plugin catalog entries live in `.agents/plugins/marketplace.json`.
- Reusable scaffolds live in `templates/`.
- Cross-platform generators live in `scripts/new_codex_skill.py` and `scripts/new_codex_plugin.py`.

## Common Tasks

Create a standalone skill:

```bash
python scripts/new_codex_skill.py my-skill
```

Create a plugin with a bundled skill and marketplace entry:

```bash
python scripts/new_codex_plugin.py my-plugin --include-skill --add-to-marketplace
```

Use `python3` on systems where `python` is not available.

## Skill Rules

- Keep skill folders named exactly like the skill `name` in `SKILL.md`.
- Keep `SKILL.md` concise and procedural.
- Put detailed docs in `references/`, deterministic helpers in `scripts/`, and reusable output files in `assets/`.
- Include `agents/openai.yaml` for UI metadata.
- Do not add extra README-style docs inside individual skills unless the user explicitly asks; skills should stay lean.

## Plugin Rules

- Keep plugin folders named exactly like `.codex-plugin/plugin.json` `name`.
- Keep required plugin manifests at `.codex-plugin/plugin.json`.
- If adding a plugin to the catalog, append to `.agents/plugins/marketplace.json` and keep `source.path` as `./plugins/<plugin-name>`.
- Include `policy.installation`, `policy.authentication`, and `category` for every marketplace entry.
- Do not store API keys, OAuth tokens, passwords, or personal secrets in plugin files.

## Validation

Run the repo validator after edits:

```bash
python scripts/validate_repo.py
```

Use `python3` on systems where `python` is not available. The validator checks Python scripts, JSON files, and skill metadata. It uses the Codex skill validator when available and falls back to a basic frontmatter check otherwise.

For a single skill, you can still run the Codex skill validator directly:

```bash
python C:/Users/MFaraji/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/project-spec-writer
```

Use the bundled Codex Python runtime if the global `python` command is missing on Windows.

## Git Hygiene

- Preserve user edits and unrelated local changes.
- Use conventional commits for all commits, such as `feat: add jira helper skill`, `fix: correct plugin manifest`, or `docs: update mac setup`.
- Current repo identity should be `mfaraji <faraji66@gmail.com>`.
