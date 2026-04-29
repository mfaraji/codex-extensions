#!/usr/bin/env python3
"""Validate the Codex skills workspace."""

import json
import re
import subprocess
import sys
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def print_ok(message: str) -> None:
    print(f"[OK] {message}")


def print_error(message: str) -> None:
    print(f"[ERROR] {message}")


def run_py_compile(root: Path) -> bool:
    scripts = [
        root / "scripts" / "new_codex_skill.py",
        root / "scripts" / "new_codex_plugin.py",
        root / "scripts" / "validate_repo.py",
    ]
    result = subprocess.run(
        [sys.executable, "-m", "py_compile", *(str(script) for script in scripts)],
        cwd=root,
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        print_error("Python script compilation failed.")
        print(result.stderr.strip())
        return False
    print_ok("Python scripts compile")
    return True


def validate_json_files(root: Path) -> bool:
    ok = True
    for path in sorted(root.rglob("*.json")):
        if ".git" in path.parts:
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
            print_ok(f"JSON valid: {path.relative_to(root)}")
        except Exception as exc:
            ok = False
            print_error(f"JSON invalid: {path.relative_to(root)} ({exc})")
    return ok


def find_skill_validator():
    candidates = []
    codex_home = Path.home() / ".codex"
    candidates.append(codex_home / "skills" / ".system" / "skill-creator" / "scripts" / "quick_validate.py")
    candidates.append(
        Path("C:/Users/MFaraji/.codex/skills/.system/skill-creator/scripts/quick_validate.py")
    )
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def fallback_validate_skill(skill_dir: Path, root: Path) -> bool:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        print_error(f"Missing SKILL.md: {skill_dir.relative_to(root)}")
        return False

    content = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        print_error(f"Missing YAML frontmatter: {skill_md.relative_to(root)}")
        return False

    frontmatter = match.group(1)
    name_match = re.search(r"^name:\s*(.+)$", frontmatter, re.MULTILINE)
    description_match = re.search(r"^description:\s*(.+)$", frontmatter, re.MULTILINE)
    if not name_match or not name_match.group(1).strip():
        print_error(f"Missing skill name: {skill_md.relative_to(root)}")
        return False
    if not description_match or not description_match.group(1).strip():
        print_error(f"Missing skill description: {skill_md.relative_to(root)}")
        return False

    print_ok(f"Skill frontmatter valid: {skill_dir.relative_to(root)}")
    return True


def validate_skills(root: Path) -> bool:
    skill_dirs = sorted(
        {
            path.parent
            for path in root.rglob("SKILL.md")
            if ".git" not in path.parts and "templates" not in path.parts
        }
    )
    validator = find_skill_validator()
    ok = True

    for skill_dir in skill_dirs:
        if validator:
            result = subprocess.run(
                [sys.executable, str(validator), str(skill_dir)],
                cwd=root,
                text=True,
                capture_output=True,
            )
            if result.returncode == 0:
                print_ok(f"Skill valid: {skill_dir.relative_to(root)}")
            else:
                ok = False
                print_error(f"Skill invalid: {skill_dir.relative_to(root)}")
                print((result.stdout + result.stderr).strip())
        else:
            ok = fallback_validate_skill(skill_dir, root) and ok

    if not skill_dirs:
        print_ok("No skills found")
    return ok


def main() -> None:
    root = repo_root()
    checks = [
        run_py_compile(root),
        validate_json_files(root),
        validate_skills(root),
    ]
    if not all(checks):
        raise SystemExit(1)
    print_ok("Repository validation passed")


if __name__ == "__main__":
    main()
