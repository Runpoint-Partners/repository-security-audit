# Remediation contract

## Authority

Selecting a finding authorizes only the correction described in that finding and the minimum validation needed to prove it. It does not authorize unrelated cleanup, external communications, pushes, deployments, account access, credential rotation, software purchase, or production changes.

## Command and state classes

- `R0 read-only`: reads local state without network access.
- `R1 network-read`: checks advisories, updates, or account state without changing it.
- `M1 local-reversible`: changes user-level files or settings with a tested rollback.
- `M2 repository-write`: edits source/configuration inside an explicit branch and file scope.
- `M3 system-or-irreversible`: requires elevation, lacks a tested local rollback, or changes firewall, services, device policy, encryption, boot, or system-wide software.
- `M4 external-state`: changes a cloud, identity, financial, email, source-control, vendor, synchronized browser, network-storage, backup-provider, or billed service.
- `M5 destructive-or-lockout`: can delete data, remove access, rotate credentials, invalidate recovery, repartition storage, or cause loss of connectivity.

Run `R0` for verification. `R1`, `M1`, and `M2` require user authorization covering that batch. A change is `M1` only when it stays local, does not synchronize externally, and has a verified rollback. Require explicit per-item approval for `M3` and `M4`. Keep `M5` user-owned or IT-owned unless the user explicitly directs the exact action with a verified recovery path.

## Secrets and recovery

- Never ask a user to paste a password, token, private key, passkey, recovery key, or recovery code into chat or a terminal command visible to the agent.
- Never unlock or inspect a password-manager vault.
- Before encryption, credential, account, firewall, remote-access, or boot changes, verify a recovery and rollback path without viewing secret material.
- Redact sensitive command output and logs.

## Change budget

Every batch needs an allowlist of files or settings, an expected maximum change size, and a rollback. Stop when the actual change exceeds the budget or reveals a new architecture decision.

## External boundaries

Pushes, pull requests, deployments, tracker writes, emails, purchases, account invitations, and policy acknowledgements require separate authorization even when a local fix is complete.
