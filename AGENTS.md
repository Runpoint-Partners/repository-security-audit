# Repository instructions

This repository contains reusable security-audit and remediation skills for technical and non-technical users.

## Fresh-session entrypoint

When a fresh session starts in this repository and the user asks to start or use the toolkit without already choosing a target, read `skills/security-audit/SKILL.md` and ask its two-option question before inspecting anything. If the user already chose a repository/directory or their computer/personal security, route directly to that path without asking again.

- Keep every artifact portable and safe to share. Do not add client names, private URLs, internal ticket prefixes, credentials, private architecture, or absolute user paths.
- Preserve the shared router and its two read-only audit paths: repository audit and computer/personal-security audit.
- Keep remediation separate and limited to selected, confirmed finding IDs.
- Never treat a diff review as whole-repository coverage.
- Never treat installed software as proof of password-manager use, MFA, backups, or other human behavior.
- Never read or expose passwords, vault contents, recovery material, private keys, tokens, personal files, messages, or browser history.
- For computer audits, use standard-user terminal commands only. Never invoke Computer Use, screen or audio capture, Accessibility or native-app automation, screenshots, or browser automation. Ask the user yes/no/unsure when a setting is not safely available from the terminal.
- Require explicit coverage, unknowns, redacted evidence, approval, rollback, and verification.
- Never infer push, deployment, account, purchase, admin, destructive, or external-write authority from invoking a skill.
- Use current authoritative platform guidance and record when live verification was unavailable.
- Run `python3 scripts/validate.py` and the skill validator for every skill before committing.
