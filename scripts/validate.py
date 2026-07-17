#!/usr/bin/env python3
"""Validate the structure and local references of the skill bundle."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
LINK = re.compile(r"\[[^]]+\]\(([^)]+\.md)\)")


def frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    _, raw, body = text.split("---\n", 2)
    values: dict[str, str] = {}
    for line in raw.strip().splitlines():
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip()
    return values, body


def main() -> int:
    errors: list[str] = []
    skill_dirs = sorted(path for path in SKILLS.iterdir() if path.is_dir())

    for skill_dir in skill_dirs:
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.exists():
            errors.append(f"{skill_dir}: missing SKILL.md")
            continue

        try:
            metadata, body = frontmatter(skill_file)
        except ValueError as exc:
            errors.append(f"{skill_file}: {exc}")
            continue

        if set(metadata) != {"name", "description"}:
            errors.append(f"{skill_file}: frontmatter must contain only name and description")
        if metadata.get("name") != skill_dir.name:
            errors.append(f"{skill_file}: name must match directory")
        if not metadata.get("description"):
            errors.append(f"{skill_file}: description is required")
        if "TODO" in body:
            errors.append(f"{skill_file}: unresolved TODO")

        for relative in LINK.findall(body):
            target = (skill_dir / relative).resolve()
            if not target.exists():
                errors.append(f"{skill_file}: missing linked file {relative}")

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix not in {".md", ".yaml", ".yml", ".py"}:
            continue
        text = path.read_text(encoding="utf-8")
        user_home_pattern = "/" + "Users" + r"/[^/]+/"
        if re.search(user_home_pattern, text):
            errors.append(f"{path}: contains an absolute user path")
        if re.search(r"https?://(?:www\.)?linear\.app/", text):
            errors.append(f"{path}: contains a tracker URL")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(skill_dirs)} skills and their local references.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
