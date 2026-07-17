# Repository instructions

This repository contains reusable security-audit and remediation skills for technical and non-technical users.

- Keep every artifact portable and safe to share. Do not add client names, private URLs, internal ticket prefixes, credentials, private architecture, or absolute user paths.
- Preserve the two read-only entry points: repository audit and computer audit.
- Keep remediation separate and limited to selected, confirmed finding IDs.
- Never treat a diff review as whole-repository coverage.
- Never treat installed software as proof of password-manager use, MFA, backups, or other human behavior.
- Never read or expose passwords, vault contents, recovery material, private keys, tokens, personal files, messages, or browser history.
- Require explicit coverage, unknowns, redacted evidence, approval, rollback, and verification.
- Never infer push, deployment, account, purchase, admin, destructive, or external-write authority from invoking a skill.
- Use current authoritative platform guidance and record when live verification was unavailable.
- Run `python3 scripts/validate.py` and the skill validator for every skill before committing.
