# macOS read-only checks

These procedures target supported macOS releases and standard-user visibility. If a command is missing, errors, returns partial data, conflicts with visible effective state, or is not documented for the installed release, record `unknown`. Do not use `sudo`. Suppress raw output and redact hostnames, usernames, serials, addresses, paths, app inventories, and backup destinations.

`baseline` procedures may run after the opening privacy notice. `deep` procedures require informed opt-in for the named data category and approved roots. UI procedures are user-visible confirmations; do not capture unrelated screen content.

## Procedure matrix

| Controls | Scope | Procedure | Pass/fail mapping | Unknown fallback |
|---|---|---|---|---|
| DEVICE-01 | baseline | `sw_vers`; `uname -m`; compare with current Apple support guidance using an approved network lookup | Pass only when the installed release is supported; fail when authoritative guidance says it is unsupported | No current lookup or ambiguous lifecycle |
| DEVICE-02 | baseline | `softwareupdate --schedule`; inspect System Settings > General > Software Update > Automatic Updates for checking, downloading, installing macOS updates, and installing Security Responses/system files; with network approval, `softwareupdate --list` | Pass only when every applicable automatic-update switch is on and no security update is pending; fail when a required switch is off or an applicable security update is pending | Managed policy, network lookup declined, settings unavailable, or ambiguous output |
| DEVICE-03 | baseline | `fdesetup status`; ask whether recovery is stored separately without viewing it | Pass when FileVault is on and recovery is confirmed; fail when FileVault is off or recovery is explicitly absent | Deferred/in-progress status or recovery unsure |
| DEVICE-04 | baseline UI | System Settings > Lock Screen: confirm password is required after screen saver or display off and a short idle lock is configured | Pass/fail from the effective visible settings | Settings unavailable, managed, or not confirmed |
| DEVICE-05 | baseline | `/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate`; `--getstealthmode` | Pass when firewall is enabled and exceptions are understood; fail only after ownership, management, and network context are considered | Conflicting managed state or exceptions cannot be interpreted |
| DEVICE-06 | baseline | `spctl --status`; `csrutil status` | Pass when Gatekeeper and System Integrity Protection are enabled; fail when disabled without a verified intentional exception | Nonstandard/unsupported status |
| DEVICE-07 | baseline | Confirm current macOS built-in malware protections are present from supported OS state; verify managed endpoint status through its documented local status surface when applicable | Pass only with supported OS plus non-bypassed built-in or managed protection; fail on a verified bypass or disabled managed protection | No reliable effective-status surface |
| DEVICE-08 | baseline | `tmutil latestbackup`; `tmutil status`; ask about separate destination and a recent test restore | Pass when a recent separate backup and restore test are established; fail when explicitly absent or stale | Non-Time-Machine backup cannot be verified or destination/restore is unsure |
| DEVICE-09 | baseline UI | System Settings > General > Sharing: confirm Remote Login, Screen Sharing, Remote Management, File Sharing, and related services are intentional | Pass when disabled or justified; fail when enabled and not needed | Effective state cannot be viewed or is managed |
| DEVICE-10 | deep: listeners | `lsof -nP -iTCP -sTCP:LISTEN` | Pass when every summarized listener is expected and minimally bound; fail only for a verified unnecessary exposure | Process ownership or binding cannot be established |
| DEVICE-11 | baseline | `profiles status -type enrollment`; identify recognized endpoint tooling without listing all apps | Pass when management state matches ownership and controls are not bypassed; fail on a verified bypass | Enrollment or tooling state is ambiguous |
| ACCOUNT-05 | baseline | `id -Gn`; ask whether daily work unnecessarily uses administrator privileges | Pass when privilege use is appropriate; fail only when unnecessary daily admin use is confirmed | Group membership lacks usage context |
| APP-01 | deep: applications | `system_profiler SPApplicationsDataType`; retain only security-relevant names and versions; current-version lookup needs network approval | Pass/fail only for individually verified supported or unsupported security-relevant apps | Inventory incomplete or current lookup unavailable |
| APP-02 | deep: applications | For a named app, `spctl -a -vv <approved-app-path>` plus its visible source/publisher metadata | Pass for verified trusted source and publisher; fail for a verified untrusted source | Provenance cannot be established |
| APP-03 | deep: browser extensions | Open each browser's extension-management UI with the user and review name, publisher, update status, and permissions | Pass for an intentional, supported, minimally privileged set; fail only for a verified unsafe or unwanted extension | User declines or browser state cannot be inspected safely |
| APP-04 | deep: persistence | `sfltool dumpbtm`; summarize only unfamiliar or high-risk background items | Pass when items are expected; fail only for verified unwanted persistence | Ownership or purpose cannot be established |
| DEV-01 | deep: `~/.ssh` metadata | Without following symlinks, list top-level filenames and modes; run `ssh-keygen -lf` on approved `.pub` files only | Pass when private-key modes are restrictive and public algorithms are supported; fail on a verified weak algorithm or broad private-key permission | Key type, ownership, or service staleness cannot be established |
| DEV-02 | deep: named roots | Use an approved local redacting scanner against explicit roots; never scan personal-content directories or show values | Fail only for a verified plaintext credential location; a clean scan is not a pass for the whole device | No safe scanner, incomplete roots, or ambiguous match |
| DEV-03 | deep: toolchains | Run `--version` only for named installed toolchains; current support/advisory lookup needs network approval | Pass/fail per individually verified toolchain | Version or support status unavailable |
| DEV-04 | baseline plus user confirmation | Reuse DEVICE-09 and ask whether sensitive work is intentionally synced or shared | Pass/fail only from effective configuration plus explicit context | Sharing scope cannot be established |

ACCOUNT-01 through ACCOUNT-04 and ACCOUNT-06 use the human-only questions in the control matrix. Record `user-confirmed-pass`, `user-confirmed-fail`, or `unknown`; installed software never proves a pass. Never request a vault unlock, password, recovery material, or account login.

## Interpretation notes

- Never request or display a FileVault recovery key.
- `softwareupdate --list` is a network read and requires approval.
- A disabled firewall is a finding only after device management and network context are considered.
- Report only backup existence, activity, and age; redact destination and path.
- A process, extension, application, or background item is not unsafe merely because it is unfamiliar.
