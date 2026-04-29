#!/usr/bin/env python3
"""Create a Codex skill from the repo templates."""

import argparse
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


def create_skill(args: argparse.Namespace) -> Path:
    root = repo_root()
    skill_name = normalize_name(args.name)
    if not skill_name:
        raise SystemExit("Skill name must include at least one letter or digit.")

    skill_title = title_case(skill_name)
    display_name = args.display_name or skill_title
    short_description = args.short_description or f"Help with {display_name} workflows"
    default_prompt = args.default_prompt or f"Use ${skill_name} to help with this task."

    target_dir = root / args.destination / skill_name
    if target_dir.exists():
        raise SystemExit(f"Skill already exists at {target_dir}")

    replacements = {
        "__SKILL_NAME__": skill_name,
        "__SKILL_TITLE__": skill_title,
        "__SKILL_DESCRIPTION__": args.description,
        "__SKILL_DISPLAY_NAME__": display_name,
        "__SKILL_SHORT_DESCRIPTION__": short_description,
        "__SKILL_DEFAULT_PROMPT__": default_prompt,
    }

    template_root = root / "templates" / "skill"
    write_templated_file(template_root / "SKILL.md", target_dir / "SKILL.md", replacements)
    write_templated_file(
        template_root / "agents" / "openai.yaml",
        target_dir / "agents" / "openai.yaml",
        replacements,
    )
    return target_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a Codex skill from templates.")
    parser.add_argument("name", help="Skill name; normalized to kebab-case.")
    parser.add_argument(
        "--description",
        default="Describe what this skill does and when to use it.",
        help="SKILL.md frontmatter description.",
    )
    parser.add_argument("--display-name", help="Human-friendly display name.")
    parser.add_argument("--short-description", help="Short OpenAI UI description.")
    parser.add_argument("--default-prompt", help="Default prompt for agents/openai.yaml.")
    parser.add_argument("--destination", default="skills", help="Destination folder.")
    args = parser.parse_args()

    target_dir = create_skill(args)
    print(f"Created skill: {target_dir}")


if __name__ == "__main__":
    main()
