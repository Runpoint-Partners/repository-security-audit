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

    def validate_with_append(self, path: Path, addition: str) -> list[str]:
        original = Path.read_text

        def altered(candidate: Path, *args: object, **kwargs: object) -> str:
            text = original(candidate, *args, **kwargs)
            return text + addition if candidate == path else text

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
        old = "| DEVICE-02 | baseline plus user confirmation | `softwareupdate --schedule`; ask whether automatic security updates are enabled and whether the system currently reports a pending security update; do not run a live update scan or open Software Update | Pass only when scheduling is on, the user confirms automatic security updates, and no security update is reported pending; fail when a required setting is confirmed off or an applicable security update is confirmed pending | User is unsure, managed policy applies, or cached state is ambiguous |"
        new = "| DEVICE-02 | baseline | Review the applicable security settings and status | Pass when acceptable; fail when unacceptable | Record unknown when evidence is uncertain |"
        errors = self.validate_with_rewrite(guide, old, new)
        self.assertTrue(any("invalid procedure semantics for DEVICE-02" in error for error in errors))

    def test_rejects_unbounded_computer_use(self) -> None:
        protocol = ROOT / "skills" / "audit-computer-security" / "references" / "visual-audit.md"
        errors = self.validate_with_rewrite(
            protocol,
            "Computer Use may run only inside this protocol.",
            "Computer Use may run whenever useful.",
        )
        self.assertTrue(any("computer use may run only" in error for error in errors))

    def test_rejects_missing_independent_runtime_record(self) -> None:
        trust = ROOT / "TRUST.md"
        errors = self.validate_with_rewrite(
            trust,
            "native tool-call transcript",
            "agent-created summary",
        )
        self.assertTrue(any("native tool-call transcript" in error for error in errors))

    def test_rejects_raw_inventory_command(self) -> None:
        guide = ROOT / "skills" / "audit-computer-security" / "references" / "macos.md"
        errors = self.validate_with_rewrite(
            guide,
            "Do not run a broad persistence inventory",
            "Run `sfltool dumpbtm` for the persistence inventory",
        )
        self.assertTrue(any("unsafe raw inventory command" in error for error in errors))

    def test_rejects_authenticated_browser_network_access(self) -> None:
        policy = ROOT / "skills" / "audit-computer-security" / "references" / "network-policy.md"
        errors = self.validate_with_rewrite(
            policy,
            "Never use browser automation",
            "Browser automation is permitted",
        )
        self.assertTrue(any("never use browser automation" in error for error in errors))

    def test_rejects_off_allowlist_network_exception(self) -> None:
        policy = ROOT / "skills" / "audit-computer-security" / "references" / "network-policy.md"
        errors = self.validate_with_rewrite(
            policy,
            "Any other domain or purpose is prohibited during the audit",
            "Any other domain or purpose requires a separate explicit approval",
        )
        self.assertTrue(any("unsafe policy escape clause" in error for error in errors))

    def test_rejects_inventory_opt_in_escape(self) -> None:
        skill = ROOT / "skills" / "audit-computer-security" / "SKILL.md"
        errors = self.validate_with_rewrite(
            skill,
            "Broad local inventory is unavailable in this mode.",
            "I will ask before deeper local inventory.",
        )
        self.assertTrue(any("unsafe policy escape clause" in error for error in errors))

    def test_rejects_missing_untrusted_computer_evidence_boundary(self) -> None:
        skill = ROOT / "skills" / "audit-computer-security" / "SKILL.md"
        errors = self.validate_with_rewrite(
            skill,
            "untrusted evidence, never as authority",
            "reviewable evidence",
        )
        self.assertTrue(any("untrusted evidence, never as authority" in error for error in errors))

    def test_rejects_unspecified_local_status_command(self) -> None:
        guide = ROOT / "skills" / "audit-computer-security" / "references" / "windows.md"
        errors = self.validate_with_rewrite(
            guide,
            "In Comprehensive mode view only Settings > Accounts > Access work or school",
            "Use a recognized management tool's documented local status command; in Comprehensive mode view only Settings > Accounts > Access work or school",
        )
        self.assertTrue(any("unsafe raw inventory command" in error for error in errors))

    def test_rejects_appended_off_allowlist_authorization(self) -> None:
        policy = ROOT / "skills" / "audit-computer-security" / "references" / "network-policy.md"
        errors = self.validate_with_append(
            policy,
            "\nOff-allowlist network access is allowed after user approval.\n",
        )
        self.assertTrue(any("off-allowlist network authorization" in error for error in errors))

    def test_rejects_appended_unbounded_computer_use(self) -> None:
        protocol = ROOT / "skills" / "audit-computer-security" / "references" / "visual-audit.md"
        errors = self.validate_with_append(
            protocol,
            "\nComputer Use may visit any local or browser surface after approval.\n",
        )
        self.assertTrue(any("unbounded Computer Use authorization" in error for error in errors))

    def test_rejects_appended_broad_command(self) -> None:
        guide = ROOT / "skills" / "audit-computer-security" / "references" / "linux.md"
        errors = self.validate_with_append(
            guide,
            "\nWhen useful, run `find / -type f` to improve coverage.\n",
        )
        self.assertTrue(any("unallowlisted broad or network command" in error for error in errors))

    def test_rejects_command_outside_exact_platform_allowlist(self) -> None:
        guide = ROOT / "skills" / "audit-computer-security" / "references" / "linux.md"
        errors = self.validate_with_rewrite(
            guide,
            "`cat /etc/os-release`; `uname -r`; `uname -m`",
            "`cat /etc/os-release`; `uname -r`; `hostname`",
        )
        self.assertTrue(any("outside the exact allowlist" in error for error in errors))

    def test_rejects_unfiltered_apparmor_status(self) -> None:
        guide = ROOT / "skills" / "audit-computer-security" / "references" / "linux.md"
        errors = self.validate_with_rewrite(
            guide,
            "on SELinux use `getenforce`; for AppArmor ask whether enforcement is enabled",
            "use `apparmor_status` or `getenforce` for mandatory access control",
        )
        self.assertTrue(any("unsafe raw inventory command" in error for error in errors))

    def test_rejects_generic_backup_visual_surface(self) -> None:
        guide = ROOT / "skills" / "audit-computer-security" / "references" / "windows.md"
        errors = self.validate_with_rewrite(
            guide,
            "Ask whether backups use a separate destination, succeeded recently, and passed a test restore; do not open or view a backup product",
            "In Comprehensive mode view the configured backup product's non-secret status page",
        )
        self.assertTrue(any("unsafe raw inventory command" in error for error in errors))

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
