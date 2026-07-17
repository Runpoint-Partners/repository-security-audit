---
name: security-audit
description: Start this security toolkit and route the user into either a read-only repository or local-directory security audit, or a privacy-preserving audit of their computer and personal security habits. Use when a user opens this toolkit, asks to start an audit, has not chosen an audit target, or wants help deciding which security audit to run.
---

# Start a Security Audit

If the user already chose a target, do not ask them to choose again. Otherwise ask exactly one question:

```text
What would you like to audit?

1. A repository or local directory — I’ll ask for its path or Git URL and run a read-only code security audit.
2. This computer and your personal security setup — I’ll offer a private terminal-only audit or a more complete guided audit with temporary screen access and strict privacy boundaries.

Reply 1 or 2.
```

Do not inspect either target until the user chooses.

## Choice 1: repository or local directory

1. Ask for a local path or Git URL if the user did not supply one.
2. Confirm the target before inspecting it. Never assume this toolkit repository is the audit target merely because the session started here.
3. For a Git URL, explain that obtaining a local copy is a network read and get approval before cloning into a disposable location.
4. Read [audit-repo-security](../audit-repo-security/SKILL.md) completely and follow it. Audit the whole repository by default unless the user explicitly requests a narrower diff.

## Choice 2: computer and personal security

1. Read [audit-computer-security](../audit-computer-security/SKILL.md) completely and follow it.
2. Let that skill ask the user to choose Private or Comprehensive mode before inspecting the computer. Do not silently choose the broader mode.

## Handoff

Both paths end with confirmed corrections, unknowns, and evidence. Do not make corrections during the audit. Use [remediate-security-findings](../remediate-security-findings/SKILL.md) later only when the user selects finding IDs and authorizes the changes.
