from __future__ import annotations

import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.validate import ROOT, validate


class BundleValidationTests(unittest.TestCase):
    def validate_with_rewrite(self, path: Path, old: str, new: str) -> list[str]:
        original = Path.read_text

        def altered(candidate: Path, *args: object, **kwargs: object) -> str:
            text = original(candidate, *args, **kwargs)
            return text.replace(old, new) if candidate == path else text

        with patch.object(Path, "read_text", altered):
            return validate(ROOT)

    def test_current_bundle_is_valid(self) -> None:
        self.assertEqual(validate(ROOT), [])

    def test_rejects_legacy_skill_coexistence(self) -> None:
        skills = ROOT / "skills"
        fake = skills / "auto-harden"
        original_iterdir = Path.iterdir
        original_is_dir = Path.is_dir

        def altered(path: Path):
            entries = list(original_iterdir(path))
            return iter(entries + [fake]) if path == skills else iter(entries)

        def altered_is_dir(path: Path) -> bool:
            return True if path == fake else original_is_dir(path)

        with patch.object(Path, "iterdir", altered), patch.object(Path, "is_dir", altered_is_dir):
            errors = validate(ROOT)
        self.assertTrue(any("must contain exactly" in error for error in errors))

    def test_rejects_content_free_platform_procedure(self) -> None:
        guide = ROOT / "skills" / "audit-computer-security" / "references" / "macos.md"
        old = "| DEVICE-02 | baseline plus user confirmation | `softwareupdate --schedule`; ask whether every switch under System Settings > General > Software Update > Automatic Updates is on; with network approval, `softwareupdate --list` | Pass only when the user confirms every applicable automatic-update switch is on and no security update is pending; fail when a required switch is confirmed off or an applicable security update is pending | User is unsure, managed policy applies, network lookup is declined, or command output is ambiguous |"
        new = "| DEVICE-02 | baseline | Review the applicable security settings and status | Pass when acceptable; fail when unacceptable | Record unknown when evidence is uncertain |"
        errors = self.validate_with_rewrite(guide, old, new)
        self.assertTrue(any("invalid procedure semantics for DEVICE-02" in error for error in errors))

    def test_rejects_removed_no_visual_access_boundary(self) -> None:
        skill = ROOT / "skills" / "audit-computer-security" / "SKILL.md"
        errors = self.validate_with_rewrite(
            skill,
            "Do not invoke Computer Use",
            "Computer Use may be invoked",
        )
        self.assertTrue(any("do not invoke computer use" in error for error in errors))

    def test_rejects_status_contract_drift(self) -> None:
        report = ROOT / "skills" / "audit-computer-security" / "references" / "reporting.md"
        errors = self.validate_with_rewrite(report, "user-confirmed-fail", "user-confirmed")
        self.assertTrue(any("user-confirmed-fail" in error for error in errors))

    def test_rejects_remediation_status_drift(self) -> None:
        skill = ROOT / "skills" / "remediate-security-findings" / "SKILL.md"
        errors = self.validate_with_rewrite(
            skill,
            "`verified-fail` / `user-confirmed-fail` for a computer correction",
            "`confirmed` for every correction",
        )
        self.assertTrue(any("computer correction" in error for error in errors))

    def test_rejects_removed_untrusted_code_boundary(self) -> None:
        tooling = ROOT / "skills" / "audit-repo-security" / "references" / "tooling.md"
        errors = self.validate_with_rewrite(tooling, "no host credentials", "no credentials")
        self.assertTrue(any("no host credentials" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
