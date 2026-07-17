---
name: audit-computer-security
description: Run a privacy-preserving, terminal-only, read-only security audit of a person's macOS, Windows, or Linux computer and core account habits without requesting screen or audio access. Use when technical or non-technical users want plain-English checks for updates, encryption, backups, firewall, platform protections, remote access, password-manager use, MFA or passkeys, browsers, software, developer credentials, and an agent-ready correction queue.
---

# Audit Computer Security

Inspect the current computer without changing it. Explain each step in plain language and produce the same quality of evidence for technical and non-technical users.

Read:

- [controls.md](references/controls.md) for the control matrix and verification limits.
- The matching operating-system guide: [macos.md](references/macos.md), [windows.md](references/windows.md), or [linux.md](references/linux.md).
- [reporting.md](references/reporting.md) for the output contract.
- [sources.md](references/sources.md) for authoritative guidance.

## Privacy and safety contract

- Do not modify settings, install software, request administrator elevation, reboot, remove applications, or change accounts.
- Use standard-user shell or terminal commands only for automated local evidence.
- Do not invoke Computer Use, screen recording, screen capture, audio capture, Accessibility automation, native-app automation, screenshots, or browser automation.
- If a control is available only through a settings screen or account page, ask one concise yes/no/unsure question. You may tell the user where to look, but do not open the screen, navigate it, or watch them.
- If shell access is unavailable, mark automated controls `unknown`; never fall back to visual access.
- Never read or expose password-manager vault contents, passwords, passkeys, recovery codes, private keys, authentication tokens, personal documents, messages, or browser history.
- Never upload inventories, identifiers, manifests, or scan results to a third party without explicit approval.
- Redact usernames, device names, serial numbers, IP addresses, paths, email addresses, account names, recovery destinations, and secret-like values from the report.
- Summarize installed applications, browser extensions, login items, and listening services by risk; do not publish a person's full inventory unless they ask.
- If a check requires elevation, account login, a vault unlock, or an external service, mark it `user-confirmation` or `unknown` instead of bypassing the boundary.
- The baseline audit may read only the operating-system and protection status named in the platform guide. Application inventories, browser profiles or extensions, login or startup items, listeners, developer-key metadata, and local secret scans are a separate deep inventory requiring informed opt-in.
- Before a deep inventory, name the data categories and approved roots. Do not follow symlinks, leave those roots, retain raw output, or inspect personal-content directories.

Before collecting evidence, tell the user: “This audit is read-only and terminal-only. I will not request screen or audio access or look inside your passwords or personal files. The baseline checks only system security status; I will ask simple questions when a setting cannot be checked safely, and I will ask before any network lookup or deeper local inventory.”

## 1. Establish context

1. Detect the operating system and version with the matching guide.
2. Ask or infer only when safe whether the computer is personal, employer-managed, or shared.
3. If it is managed, record management status and treat organizational policy as authoritative. Do not recommend bypassing device management, endpoint protection, VPN, certificates, or access controls.
4. Assign a durable audit ID. Record the audit time, OS family and build, support status when verifiable, architecture, and whether commands have standard-user or administrator visibility.
5. Build a redacted target manifest from the evidence records, command versions, visibility, and consented scope. Hash it and include the audit ID and manifest digest in every correction.

## 2. Run local read-only checks

Use the OS guide to collect baseline evidence without elevation. Every control must use the guide's explicit procedure and pass/fail mapping; when the procedure is unsupported, unavailable, or ambiguous, mark it `unknown` rather than improvising. Optional deep controls require informed opt-in. Cover:

- supported OS and security updates;
- full-disk encryption and recovery readiness without viewing the key;
- automatic screen lock and login protection;
- firewall, malware protection, secure boot, and platform integrity;
- backups and evidence of recent success without exposing destinations;
- remote access, sharing, unnecessary listeners, and management enrollment;
- browsers, extensions, installed software, update sources, and unsupported applications when deep inventory is approved;
- local administrator use and, when deep inventory is approved, developer credentials, SSH key permissions, and plaintext-secret risk.

Network-read checks, full malware scans, breach lookups, and deep secret scans require explicit approval. Secret scans must remain local and report only file paths and redacted fingerprints.

## 3. Verify human-only controls

Some of the most important protections cannot be proven from the computer. Ask concise yes/no/unsure questions for:

- active use of a reputable password manager with unique generated passwords;
- a strong, unique password for the password manager itself;
- MFA or passkeys on primary email, password manager, financial accounts, cloud storage, source control, and administrative accounts;
- recovery methods and offline recovery codes stored safely;
- ability to restore an important file from backup;
- recognition and reporting of phishing attempts.

Installed software is not proof of use. Never claim the password-manager or MFA control passed solely because an app or extension exists.

## 4. Classify evidence

For every control use one status:

- `verified-pass`: directly confirmed by safe local evidence;
- `verified-fail`: directly shown to be absent or unsafe;
- `user-confirmed-pass`: the user explicitly confirmed the safe state;
- `user-confirmed-fail`: the user explicitly confirmed the unsafe or absent state;
- `unknown`: could not be checked safely;
- `not-applicable`: does not apply, with reason.

Only `verified-fail` and `user-confirmed-fail` controls become corrections. Human-only failures are non-automatable and user-owned. Unknowns remain visible but non-deployable.

## 5. Build the correction queue

Follow [reporting.md](references/reporting.md). Assign IDs such as `MACHINE-001`. For each correction include the audit ID and manifest digest, plain-English impact, redacted evidence, severity, automatable status, exact approval boundary, rollback, verification, and whether the user, an agent, or IT must act.

Do not promise “secure.” Report coverage, findings, and unknowns honestly.
