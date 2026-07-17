# Security Audit toolkit

When a fresh Claude Code session starts in this repository and the user has not already chosen an audit target, read `skills/security-audit/SKILL.md` and ask its two-option question before inspecting anything.

Route the answer as follows:

- Repository or local directory: collect the local path or Git URL, then follow `skills/audit-repo-security/SKILL.md`.
- Computer and personal security: follow `skills/audit-computer-security/SKILL.md`.

Do not assume this toolkit repository is the audit target. Keep both audits read-only. Do not begin remediation until the audit is complete and the user selects finding IDs.

For maintenance work on this toolkit, also follow `AGENTS.md`.
