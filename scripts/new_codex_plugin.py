#!/usr/bin/env python3
"""Create a Codex plugin from the repo templates."""

import argparse
import json
import re
from pathlib import Path


def normalize_name(value: str) -> str:
    normalized = value.strip().lower()
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized)
    normalized = re.sub(r"-{2,}", "-", normalized)
    return normalized.strip("-")


def title_case(value: str) -> str:
    return " ".join(part.capitalize() for part in value.split("-") if part)


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def write_templated_file(source: Path, destination: Path, replacements: dict) -> None:
    content = source.read_text(encoding="utf-8")
    for key, value in replacements.items():
        content = content.replace(key, value)

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content, encoding="utf-8")


def add_plugin_to_marketplace(marketplace_path: Path, plugin_name: str, category: str) -> None:
    marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
    plugins = marketplace.setdefault("plugins", [])
    if any(plugin.get("name") == plugin_name for plugin in plugins):
        raise SystemExit(f"Marketplace already contains a plugin entry for '{plugin_name}'.")

    plugins.append(
        {
            "name": plugin_name,
            "source": {
                "source": "local",
                "path": f"./plugins/{plugin_name}",
            },
            "policy": {
                "installation": "AVAILABLE",
                "authentication": "ON_INSTALL",
            },
            "category": category,
        }
    )
    marketplace_path.write_text(json.dumps(marketplace, indent=2) + "\n", encoding="utf-8")


def create_plugin(args: argparse.Namespace) -> Path:
    root = repo_root()
    plugin_name = normalize_name(args.name)
    if not plugin_name:
        raise SystemExit("Plugin name must include at least one letter or digit.")

    plugin_title = title_case(plugin_name)
    display_name = args.display_name or plugin_title
    short_description = args.short_description or f"Plugin for {display_name} workflows"

    target_dir = root / args.destination / plugin_name
    if target_dir.exists():
        raise SystemExit(f"Plugin already exists at {target_dir}")

    plugin_replacements = {
        "__PLUGIN_NAME__": plugin_name,
        "__PLUGIN_DESCRIPTION__": args.description,
        "__PLUGIN_DISPLAY_NAME__": display_name,
        "__PLUGIN_SHORT_DESCRIPTION__": short_description,
        "__PLUGIN_CATEGORY__": args.category,
    }

    plugin_template_root = root / "templates" / "plugin"
    write_templated_file(
        plugin_template_root / ".codex-plugin" / "plugin.json",
        target_dir / ".codex-plugin" / "plugin.json",
        plugin_replacements,
    )
    write_templated_file(
        plugin_template_root / "skills" / "README.md",
        target_dir / "skills" / "README.md",
        plugin_replacements,
    )
    assets_dir = target_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / ".gitkeep").write_text("", encoding="utf-8")

    if args.include_skill:
        skill_template_root = root / "templates" / "skill"
        skill_replacements = {
            "__SKILL_NAME__": plugin_name,
            "__SKILL_TITLE__": plugin_title,
            "__SKILL_DESCRIPTION__": "Describe what this bundled skill does and when to use it.",
            "__SKILL_DISPLAY_NAME__": display_name,
            "__SKILL_SHORT_DESCRIPTION__": f"Help with {display_name} workflows",
            "__SKILL_DEFAULT_PROMPT__": f"Use ${plugin_name} to help with this plugin's tasks.",
        }
        write_templated_file(
            skill_template_root / "SKILL.md",
            target_dir / "skills" / plugin_name / "SKILL.md",
            skill_replacements,
        )
        write_templated_file(
            skill_template_root / "agents" / "openai.yaml",
            target_dir / "skills" / plugin_name / "agents" / "openai.yaml",
            skill_replacements,
        )

    if args.add_to_marketplace:
        add_plugin_to_marketplace(root / ".agents" / "plugins" / "marketplace.json", plugin_name, args.category)

    return target_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a Codex plugin from templates.")
    parser.add_argument("name", help="Plugin name; normalized to kebab-case.")
    parser.add_argument("--description", default="Brief plugin description.", help="Plugin description.")
    parser.add_argument("--display-name", help="Human-friendly display name.")
    parser.add_argument("--short-description", help="Short plugin UI description.")
    parser.add_argument("--category", default="Productivity", help="Marketplace category.")
    parser.add_argument("--include-skill", action="store_true", help="Create a bundled skill.")
    parser.add_argument("--add-to-marketplace", action="store_true", help="Register in marketplace.json.")
    parser.add_argument("--destination", default="plugins", help="Destination folder.")
    args = parser.parse_args()

    target_dir = create_plugin(args)
    print(f"Created plugin: {target_dir}")


if __name__ == "__main__":
    main()
