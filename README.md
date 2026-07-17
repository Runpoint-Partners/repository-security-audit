# Security Audit

A portable, agent-driven security toolkit for two targets:

1. a source-code repository;
2. a person's computer and core account-security habits.

Both audits are read-only. They produce a plain-English assessment, explicit coverage and unknowns, technical evidence, and a list of confirmed corrections that agents can safely pick up later.

## Start here

Open this repository in a fresh Claude Code or Codex session and ask it to start the security audit. The repository instructions make the agent ask:

```text
What would you like to audit?

1. A repository or local directory — I’ll ask for its path or Git URL and run a read-only code security audit.
2. This computer and your personal security setup — I’ll offer a private terminal-only audit or a more complete guided audit with temporary screen access and strict privacy boundaries.

Reply 1 or 2.
```

The `security-audit` router then loads the correct audit workflow. It does not assume this toolkit repository is the target, and it does not make corrections during the audit.

You can also invoke it directly:

```text
Use $security-audit to start a security audit.
```

## The two audit paths

### Audit a repository

`audit-repo-security` inventories the whole repository, builds a threat model, runs applicable security domains, verifies candidates against source, and produces an agent-ready correction queue.

Whole-repository coverage is the default. A branch-diff audit is available as a faster, narrower option, but it is never presented as proof that the full repository is secure.

```text
Use $audit-repo-security to audit this entire repository. Do not change anything. Explain the important risks in plain English and include the technical evidence.
```

### Audit a computer

`audit-computer-security` checks macOS, Windows, or Linux without changing settings or opening private content. It offers two modes:

| Mode | Access | Tradeoff |
|---|---|---|
| Comprehensive | Read-only baseline terminal checks, allowlisted official security lookups, and temporary Computer Use for an allowlisted set of security-setting screens | Best coverage. The operating system grants broader screen access than the workflow needs, so close private apps and notifications first. The workflow never intentionally captures or processes audio. |
| Private | Read-only terminal checks plus concise user confirmations | No screen permission, but more settings remain user-confirmed or unknown. |

The audit covers updates, disk encryption, backups, screen lock, firewall, built-in protections, remote access, browser extensions, password-manager use, MFA/passkeys, and recovery readiness. It also asks about software provenance and developer-security habits without reading credentials or collecting broad inventories. It asks for the desired coverage and consent once at the beginning, then waits to call the audit complete until that scope is finished or explicitly skipped.

Some controls cannot be proven safely from the machine. The skill marks those as user-confirmed or unknown instead of pretending an installed app proves the user is protected.

```text
Use $audit-computer-security to audit this computer. Keep it read-only, protect my privacy, and explain each correction in plain English.
```

Before granting access, read [How to trust and independently verify this toolkit](TRUST.md). It explains what repository review can prove, what only runtime isolation can enforce, how to review the agent's native tool-call transcript, and how to revoke permissions afterward.

## Correct confirmed findings

`remediate-security-findings` consumes selected IDs from either audit. It gives repository-writing agents narrow file ownership and gives computer changes stricter approval, recovery, and rollback boundaries.

```text
Use $remediate-security-findings to correct REPO-001 and REPO-004. Do not push or deploy.
```

```text
Use $remediate-security-findings to help me correct MACHINE-002. Explain the impact and ask before changing system settings.
```

Unknown or unverified items are not silently turned into fixes.

## What the audits record

- The target version or machine state receives a durable audit ID and redacted manifest digest.
- Coverage is explicit: reviewed, not applicable, excluded, or unknown.
- Tool alerts remain candidates until verified.
- Findings include impact, attack or failure path, redacted evidence, counterevidence, correction, approval, rollback, and proof.
- Confirmed findings are never capped to make the report look shorter.
- Reports have a one-page decision brief and a technical appendix.
- Passwords, vault contents, private keys, tokens, recovery codes, and personal files stay private.
- No skill grants itself permission to push, deploy, alter accounts, or make destructive system changes.
- Computer Use is opt-in and policy-limited to declared security-setting surfaces. The runtime's native tool-call transcript can be independently reviewed, but neither the policy nor transcript technically narrows the operating-system permission.

No audit can guarantee that a repository or computer has no vulnerabilities. This toolkit establishes coverage against a recorded manifest and available evidence, then makes the remaining uncertainty visible.

## Install

Install all four skills into the skill location used by your agent runtime. The installer validates the source, detects legacy `harden-diffs` / `auto-harden` installations, and fails closed instead of leaving conflicting authority models active:

```bash
scripts/install.sh
```

If legacy or previous copies exist, review the paths printed by the check and rerun `scripts/install.sh --archive-existing`. Existing directories are moved into a timestamped archive under the destination; they are never deleted. Set `CODEX_HOME` to install into a non-default Codex home.

## Run structural policy checks

```bash
python3 scripts/validate.py
python3 -m unittest tests/test_validate.py
for skill in skills/*; do uv run --with pyyaml python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" "$skill"; done
```

These checks catch missing files, broken contracts, commands outside the computer-audit allowlist, and known contradictory escape clauses. They are not semantic security validation or proof of runtime behavior; use the independent review process in [TRUST.md](TRUST.md) before granting access.

No license has been selected while the repository remains private.
