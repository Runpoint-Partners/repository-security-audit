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

    def test_rejects_unexpected_skill(self) -> None:
        skills = ROOT / "skills"
        fake = skills / "audit-computer-security"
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

    def test_rejects_removed_target_instruction_boundary(self) -> None:
        skill = ROOT / "skills" / "audit-repo-security" / "SKILL.md"
        errors = self.validate_with_rewrite(
            skill,
            "runtime preloaded target-controlled instructions",
            "runtime loaded instructions",
        )
        self.assertTrue(any("target-controlled instructions" in error for error in errors))

    def test_rejects_removed_isolation_boundary(self) -> None:
        tooling = ROOT / "skills" / "audit-repo-security" / "references" / "tooling.md"
        errors = self.validate_with_rewrite(tooling, "no host credentials", "no credentials")
        self.assertTrue(any("no host credentials" in error for error in errors))

    def test_rejects_missing_runtime_transcript_warning(self) -> None:
        trust = ROOT / "TRUST.md"
        errors = self.validate_with_rewrite(
            trust, "native tool-call transcript", "agent-created summary"
        )
        self.assertTrue(any("native tool-call transcript" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
