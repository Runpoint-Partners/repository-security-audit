# Computer and personal-security controls

Use this matrix for macOS, Windows, and Linux. Platform guides define the safe procedure, visibility, sensitive output, pass/fail mapping, and `unknown` fallback for each control. Never claim automated coverage when the matching platform procedure was not run successfully.

## Device baseline

| Control | What good looks like | Evidence type |
|---|---|---|
| DEVICE-01 Supported OS | The OS release still receives security updates | automated plus current authoritative lookup |
| DEVICE-02 Security updates | Automatic security updates are enabled and urgent updates are not pending | cached local state plus user confirmation; never start a live update scan |
| DEVICE-03 Disk encryption | The system volume is encrypted and a recovery method exists | automated status plus user confirmation; never view the recovery key |
| DEVICE-04 Screen lock | Password or biometric unlock is required after a short idle period and after sleep | automated when reliable; otherwise user confirmation |
| DEVICE-05 Firewall | Host firewall is enabled with no unexplained broad exceptions | automated status; interpret sharing services separately |
| DEVICE-06 Platform integrity | Secure Boot or the platform equivalent, code-signing protection, and built-in integrity controls are active | automated when supported |
| DEVICE-07 Malware protection | Built-in or managed anti-malware is active, updated, and not bypassed | automated where the OS exposes reliable status |
| DEVICE-08 Backups | Backups are configured, recent, separate from the internal disk, and restore has been tested | automated freshness plus user confirmation |
| DEVICE-09 Remote access | Remote login, screen sharing, remote desktop, and management services are disabled unless needed | automated where possible plus user confirmation |
| DEVICE-10 Network listeners | Listening services are expected, supported, and bound no more broadly than necessary | excluded until a separately audited local collector can redact before transcript capture |
| DEVICE-11 Managed state | Device-management enrollment and security tooling are recognized and not bypassed | automated status plus ownership context |

## Accounts and daily use

| Control | What good looks like | Evidence type |
|---|---|---|
| ACCOUNT-01 Password manager | A reputable manager is actively used for unique generated passwords | user-confirmed only; do not inventory installed applications |
| ACCOUNT-02 Manager protection | The vault has a strong unique password and MFA or passkey where supported | user-confirmed only; never inspect the vault |
| ACCOUNT-03 Critical-account MFA | Primary email, cloud storage, finance, source control, and admin accounts use MFA, preferably phishing-resistant passkeys/security keys | user-confirmed only; do not open or navigate account settings |
| ACCOUNT-04 Recovery | Recovery contacts and codes are current and stored outside the device and primary vault failure domain | user-confirmed only; never read codes |
| ACCOUNT-05 Least privilege | Daily work does not unnecessarily run as administrator/root | automated account-role context plus user confirmation |
| ACCOUNT-06 Phishing resilience | The user can identify, avoid, and report common phishing paths | user-confirmed guidance, not a technical pass/fail test |

## Applications and browsers

| Control | What good looks like | Evidence type |
|---|---|---|
| APP-01 Supported software | Installed browsers, communication tools, password managers, runtimes, and remote-access tools are supported and current | excluded until a separately audited local collector can redact before transcript capture |
| APP-02 Trusted sources | Applications come from trusted stores or verified publishers; unknown installers are investigated | user-confirmed only; do not inspect local application metadata |
| APP-03 Browser extensions | Extensions are few, intentional, supported, and minimally privileged | user confirmation only; do not open, view, or inventory an extension-management page |
| APP-04 Login persistence | Login items, scheduled tasks, launch agents, and startup services are expected | excluded until a separately audited local collector can redact before transcript capture |

## Developer and sensitive-data surface

| Control | What good looks like | Evidence type |
|---|---|---|
| DEV-01 SSH keys | Private keys have restrictive permissions, use modern algorithms, and stale keys are removed from services | user-confirmed only; no SSH inventory or key reads |
| DEV-02 Local secrets | Tokens and credentials are not stored in shell history, plaintext dotfiles, downloads, or repositories | user-confirmed only; no content or secret scanning |
| DEV-03 Toolchains | Package managers, runtimes, containers, and local services are supported and patched | excluded until a separately audited local collector can redact before transcript capture |
| DEV-04 Sharing | Sensitive work files are not unintentionally synced, shared, or exposed through local services | configuration evidence plus user confirmation |

## Limits

- An installed password manager does not prove unique passwords are in use.
- A browser extension does not prove the associated account is protected.
- MFA status usually cannot be inferred from the device.
- Backup configuration does not prove restore works.
- A process or listener is not malicious merely because it is unfamiliar.
- User confirmation does not prove the absence of malware or plaintext secrets.
