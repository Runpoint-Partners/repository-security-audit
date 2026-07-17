# Computer remediation

## Operating model

Personal-computer changes are serialized and user-visible. Explain the impact in plain language before each batch. Do not turn a read-only audit into blanket “fix everything” automation.

Do not invoke Computer Use, screen or audio capture, Accessibility or native-app automation, screenshots, or browser automation. The agent may explain where to make a change, but users must navigate settings and account pages themselves. Approved terminal-based remediation may proceed only within the command class, rollback, and verification boundaries below.

## Safe grouping

### User-guided account actions

Password-manager setup, password changes, MFA/passkey enrollment, recovery-code storage, account recovery, and breach response remain user actions. The agent may explain the steps but must not navigate the account or see secret values.

### Potentially reversible user-level changes

Local screen-lock settings and startup-item changes may be agent-assisted after batch approval only when a tested rollback is recorded. Classify browser extension removal as `M4 external-state` when browser sync is enabled. Classify an application update as `M1` only when a verified downgrade path exists; otherwise it is `M3 system-or-irreversible`. Classify backup changes by their actual effects: local reversible settings may be `M1`, system-wide changes are `M3`, and provider, network-storage, quota, or billing changes are `M4`.

### System and connectivity changes

Disk encryption, firewall rules, remote login, remote desktop, sharing, VPN, certificates, endpoint protection, boot security, local administrators, package sources, and system services require per-item approval. Confirm recovery, remote access, connectivity, and management policy first.

### Managed devices

Do not change employer or school management profiles, security agents, VPNs, certificates, or policy-managed settings. Route the finding to IT with redacted evidence.

## Preconditions

- Recheck the current effective state.
- Confirm device ownership and management status.
- Confirm backup freshness and recovery readiness for changes that could affect boot, encryption, login, network, or data.
- State whether elevation, network access, reboot, logout, application restart, or downtime is needed.
- Record the exact rollback before changing state.

## Validation

Use effective-state checks after each change. Examples include encryption protection active, firewall effective, remote service stopped, update applied, screen lock effective, backup completed, or browser extension absent.

Do not rely only on “command succeeded.” If a restart or reboot is required, report the correction as pending verification until the user completes it and the state is rechecked.
