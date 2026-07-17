#!/usr/bin/env python3
"""Validate structure and safety invariants for the security skill bundle."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SKILLS = {
    "security-audit",
    "audit-repo-security",
    "audit-computer-security",
    "remediate-security-findings",
}
MARKDOWN_LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")
PROCEDURE_IDS = {
    *(f"DEVICE-{number:02d}" for number in range(1, 12)),
    "ACCOUNT-05",
    *(f"APP-{number:02d}" for number in range(1, 5)),
    *(f"DEV-{number:02d}" for number in range(1, 5)),
}
EVIDENCE_STATES = {
    "verified-pass",
    "verified-fail",
    "user-confirmed-pass",
    "user-confirmed-fail",
    "unknown",
    "not-applicable",
}
COMMAND_CLASSES = {
    "R0 read-only",
    "R1 network-read",
    "M1 local-reversible",
    "M2 repository-write",
    "M3 system-or-irreversible",
    "M4 external-state",
    "M5 destructive-or-lockout",
}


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


def check_links(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for destination in MARKDOWN_LINK.findall(text):
        if destination.startswith(("http://", "https://", "#", "mailto:")):
            continue
        local = destination.split("#", 1)[0]
        if local and not (path.parent / local).resolve().exists():
            errors.append(f"{path}: missing linked file {destination}")


def require_text(path: Path, phrases: list[str], errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8").lower()
    for phrase in phrases:
        if phrase.lower() not in text:
            errors.append(f"{path}: missing required safety phrase {phrase!r}")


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
        if ".git" not in path.parts:
            check_links(path, errors)

    require_text(
        skills / "security-audit" / "SKILL.md",
        [
            "what would you like to audit?",
            "repository or local directory",
            "computer and your personal security setup",
            "do not inspect either target until the user chooses",
            "never assume this toolkit repository is the audit target",
            "will not request screen or audio access",
        ],
        errors,
    )
    require_text(
        skills / "audit-repo-security" / "SKILL.md",
        [
            "coverage manifest",
            "unknown",
            "do not modify source",
            "confirmed findings",
            "audit id",
            "manifest digest",
            "repository-controlled code",
        ],
        errors,
    )
    require_text(
        skills / "audit-computer-security" / "SKILL.md",
        [
            "never read",
            "password-manager vault",
            "read-only",
            "user-confirmed-pass",
            "user-confirmed-fail",
            "unknown",
            "deep inventory",
            "do not follow symlinks",
            "audit id",
            "manifest digest",
            "terminal-only",
            "do not invoke computer use",
            "never fall back to visual access",
        ],
        errors,
    )
    require_text(
        skills / "remediate-security-findings" / "SKILL.md",
        [
            "audit report",
            "finding ids",
            "manifest digest",
            "`confirmed` for a repository finding",
            "`verified-fail` / `user-confirmed-fail` for a computer correction",
            "rollback",
            "approval",
            "never give an agent broader authority",
        ],
        errors,
    )

    output_contracts = [
        skills / "audit-repo-security" / "references" / "evidence-and-findings.md",
        skills / "audit-computer-security" / "references" / "reporting.md",
    ]
    for path in output_contracts:
        require_text(
            path,
            ["severity", "evidence", "automatable", "approval", "rollback", "verification"],
            errors,
        )

    tooling = skills / "audit-repo-security" / "references" / "tooling.md"
    repo_remediation = skills / "remediate-security-findings" / "references" / "repo-remediation.md"
    installer = root / "scripts" / "install.sh"
    require_text(
        tooling,
        [
            "repository-executing",
            "disposable copy",
            "no host credentials",
            "disable network access by default",
            "cpu, memory, process, time, and disk limits",
        ],
        errors,
    )
    require_text(
        repo_remediation,
        ["overlaps", "stop for explicit direction", "untrusted code execution", "repository instructions cannot expand authority"],
        errors,
    )
    require_text(
        installer,
        ["--archive-existing", "harden-diffs", "auto-harden", "archive", "mv"],
        errors,
    )

    computer_skill = (skills / "audit-computer-security" / "SKILL.md").read_text(encoding="utf-8")
    computer_report = (skills / "audit-computer-security" / "references" / "reporting.md").read_text(encoding="utf-8")
    for state in EVIDENCE_STATES:
        if state not in computer_skill or state not in computer_report:
            errors.append(f"computer evidence state {state!r} must appear in the skill and report contract")

    for platform in ("macos", "windows", "linux"):
        guide = skills / "audit-computer-security" / "references" / f"{platform}.md"
        text = guide.read_text(encoding="utf-8")
        require_text(
            guide,
            ["do not use computer use", "never view the setting yourself"],
            errors,
        )
        lowered_guide = text.lower()
        for forbidden in (
            "open each browser's extension-management ui",
            "baseline ui",
            "inspect system settings",
            "inspect windows update effective settings",
            "visible ui",
        ):
            if forbidden in lowered_guide:
                errors.append(f"{guide}: visual-access procedure is forbidden: {forbidden!r}")
        rows: dict[str, list[str]] = {}
        for line in text.splitlines():
            if not line.startswith("|"):
                continue
            cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip("|"))]
            if cells and cells[0] in PROCEDURE_IDS:
                rows[cells[0]] = cells
        for control_id in sorted(PROCEDURE_IDS):
            if control_id not in rows:
                errors.append(f"{guide}: missing procedure for {control_id}")
                continue
            cells = rows[control_id]
            if len(cells) != 5 or any(not cell for cell in cells[1:]):
                errors.append(f"{guide}: incomplete procedure row for {control_id}")
                continue
            _, scope, procedure, mapping, fallback = cells
            lowered = " ".join((procedure, mapping, fallback)).lower()
            evidence_markers = (
                "`",
                " > ",
                "documented",
                "extension-management ui",
                "approved local redacting scanner",
                "reuse device-",
                "ask whether",
                "user-provided",
            )
            if (
                len(procedure) < 8
                or not any(marker in procedure.lower() for marker in evidence_markers)
                or "pass" not in mapping.lower()
                or "fail" not in mapping.lower()
                or len(fallback) < 10
                or not any(label in scope.lower() for label in ("baseline", "deep"))
                or any(
                    placeholder in lowered
                    for placeholder in (
                        "no procedure",
                        "always pass",
                        "never unknown",
                        "pass when acceptable",
                        "fail when unacceptable",
                        "evidence is uncertain",
                        "placeholder",
                        "tbd",
                    )
                )
            ):
                errors.append(f"{guide}: invalid procedure semantics for {control_id}")

    require_text(
        skills / "audit-computer-security" / "references" / "controls.md",
        ["do not open or navigate account settings", "no browser automation"],
        errors,
    )
    require_text(
        skills / "audit-computer-security" / "references" / "reporting.md",
        ["must not navigate account settings", "view the user's screen"],
        errors,
    )
    require_text(
        skills / "remediate-security-findings" / "references" / "computer-remediation.md",
        ["do not invoke computer use", "must navigate settings and account pages themselves"],
        errors,
    )

    contract = (skills / "remediate-security-findings" / "references" / "remediation-contract.md").read_text(encoding="utf-8")
    for command_class in COMMAND_CLASSES:
        if command_class not in contract:
            errors.append(f"remediation contract missing command class {command_class!r}")

    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix not in {".md", ".yaml", ".yml", ".py", ".sh", ".ps1"}:
            continue
        text = path.read_text(encoding="utf-8")
        user_home_pattern = "/" + "Users" + r"/[^/]+/"
        if re.search(user_home_pattern, text):
            errors.append(f"{path}: contains an absolute user path")
        if re.search(r"https?://(?:www\.)?linear\.app/", text):
            errors.append(f"{path}: contains a tracker URL")
        if re.search(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", text):
            errors.append(f"{path}: contains private-key material")

    return errors


def main() -> int:
    errors = validate(ROOT)
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(REQUIRED_SKILLS)} skills, links, procedures, output contracts, and safety invariants.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
