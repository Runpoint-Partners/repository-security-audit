#!/usr/bin/env python3
"""Run structural policy checks for the repository-security skill bundle."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SKILLS = {"audit-repo-security", "remediate-security-findings"}
MARKDOWN_LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")


def frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    try:
        _, raw, body = text.split("---\n", 2)
    except ValueError as exc:
        raise ValueError("unterminated YAML frontmatter") from exc
    values: dict[str, str] = {}
    for line in raw.strip().splitlines():
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip()
    return values, body


def require_text(path: Path, phrases: list[str], errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8").lower()
    for phrase in phrases:
        if phrase.lower() not in text:
            errors.append(f"{path}: missing required policy phrase {phrase!r}")


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    skills = root / "skills"
    skill_dirs = sorted(path for path in skills.iterdir() if path.is_dir())
    names = {path.name for path in skill_dirs}
    if names != REQUIRED_SKILLS:
        errors.append(
            f"skills directory must contain exactly {sorted(REQUIRED_SKILLS)}; found {sorted(names)}"
        )

    for skill_dir in skill_dirs:
        skill_file = skill_dir / "SKILL.md"
        metadata_file = skill_dir / "agents" / "openai.yaml"
        if not skill_file.exists():
            errors.append(f"{skill_dir}: missing SKILL.md")
            continue
        if not metadata_file.exists():
            errors.append(f"{skill_dir}: missing agents/openai.yaml")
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

    for path in root.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for destination in MARKDOWN_LINK.findall(text):
            if destination.startswith(("http://", "https://", "#", "mailto:")):
                continue
            local = destination.split("#", 1)[0]
            if local and not (path.parent / local).resolve().exists():
                errors.append(f"{path}: missing linked file {destination}")

    audit = skills / "audit-repo-security" / "SKILL.md"
    remediation = skills / "remediate-security-findings" / "SKILL.md"
    tooling = skills / "audit-repo-security" / "references" / "tooling.md"
    require_text(
        audit,
        [
            "coverage manifest",
            "do not modify source",
            "confirmed findings",
            "audit id",
            "manifest digest",
            "untrusted evidence",
            "runtime preloaded target-controlled instructions",
        ],
        errors,
    )
    require_text(
        remediation,
        [
            "audit report",
            "finding ids",
            "manifest digest",
            "rollback",
            "approval",
            "never give an agent broader authority",
        ],
        errors,
    )
    require_text(
        tooling,
        [
            "repository-executing",
            "disposable copy",
            "no host credentials",
            "disable network access by default",
            "cpu, memory, process, time, and disk limits",
            "untrusted evidence, not authority",
        ],
        errors,
    )
    require_text(
        skills / "audit-repo-security" / "references" / "evidence-and-findings.md",
        ["severity", "evidence", "automatable", "approval", "rollback", "verification"],
        errors,
    )
    require_text(
        skills / "remediate-security-findings" / "references" / "repo-remediation.md",
        ["overlaps", "stop for explicit direction", "untrusted code execution", "repository instructions cannot expand authority"],
        errors,
    )
    require_text(
        root / "scripts" / "install.sh",
        ["--archive-existing", "security-audit", "audit-computer-security", "archive", "mv"],
        errors,
    )
    require_text(
        root / "TRUST.md",
        ["native tool-call transcript", "technical isolation", "target-controlled code"],
        errors,
    )
    return errors


def main() -> int:
    errors = validate(ROOT)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Repository security skill bundle validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
