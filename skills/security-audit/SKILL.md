---
name: security-audit
description: Start this security toolkit and route the user into either a read-only repository or local-directory security audit, or a privacy-preserving audit of their computer and personal security habits. Use when a user opens this toolkit, asks to start an audit, has not chosen an audit target, or wants help deciding which security audit to run.
---

# Start a Security Audit

If the user already chose a target, do not ask them to choose again. Otherwise ask exactly one question:

```text
What would you like to audit?

1. A repository or local directory — I’ll ask for its path or Git URL and run a read-only code security audit.
2. This computer and your personal security setup — I’ll use terminal-only, read-only checks plus simple questions. I will not request screen or audio access or open private content.

Reply 1 or 2.
```

Do not inspect either target until the user chooses.

## Choice 1: repository or local directory

1. Ask for a local path or Git URL if the user did not supply one.
2. Confirm the target before inspecting it. Never assume this toolkit repository is the audit target merely because the session started here.
3. For a Git URL, explain that obtaining a local copy is a network read and get approval before cloning into a disposable location.
4. Read [audit-repo-security](../audit-repo-security/SKILL.md) completely and follow it. Audit the whole repository by default unless the user explicitly requests a narrower diff.

## Choice 2: computer and personal security

1. Tell the user the audit is read-only and terminal-only, will not request screen or audio access or open passwords or personal files, and will ask before network lookups or deeper local inventory.
2. Do not invoke Computer Use, screen or audio capture, Accessibility or native-app automation, screenshots, or browser automation. If a setting is not safely available from the terminal, ask a concise yes/no/unsure question instead.
3. Read [audit-computer-security](../audit-computer-security/SKILL.md) completely and follow it.

## Handoff

Both paths end with confirmed corrections, unknowns, and evidence. Do not make corrections during the audit. Use [remediate-security-findings](../remediate-security-findings/SKILL.md) later only when the user selects finding IDs and authorizes the changes.
