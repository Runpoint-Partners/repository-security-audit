# macOS read-only checks

These procedures target supported macOS releases and standard-user visibility. If a command is missing, errors, returns partial data, conflicts with visible effective state, or is not documented for the installed release, record `unknown`. Do not use `sudo`. Suppress raw output and redact hostnames, usernames, serials, addresses, paths, app inventories, and backup destinations.

`baseline` procedures may run after the opening privacy notice. `deep` procedures require informed opt-in for the named data category and approved roots. Do not use Computer Use, screen or audio capture, screenshots, Accessibility automation, or native-app automation. For settings that lack a reliable terminal check, ask the user for a yes/no/unsure confirmation; never view the setting yourself.

## Procedure matrix

| Controls | Scope | Procedure | Pass/fail mapping | Unknown fallback |
|---|---|---|---|---|
| DEVICE-01 | baseline | `sw_vers`; `uname -m`; compare with current Apple support guidance using an approved network lookup | Pass only when the installed release is supported; fail when authoritative guidance says it is unsupported | No current lookup or ambiguous lifecycle |
| DEVICE-02 | baseline plus user confirmation | `softwareupdate --schedule`; ask whether every switch under System Settings > General > Software Update > Automatic Updates is on; with network approval, `softwareupdate --list` | Pass only when the user confirms every applicable automatic-update switch is on and no security update is pending; fail when a required switch is confirmed off or an applicable security update is pending | User is unsure, managed policy applies, network lookup is declined, or command output is ambiguous |
| DEVICE-03 | baseline | `fdesetup status`; ask whether recovery is stored separately without viewing it | Pass when FileVault is on and recovery is confirmed; fail when FileVault is off or recovery is explicitly absent | Deferred/in-progress status or recovery unsure |
| DEVICE-04 | baseline plus user confirmation | Ask whether System Settings > Lock Screen requires a password after screen saver or display off and uses a short idle lock; do not open or view the setting | Pass when the user confirms both protections; fail when the user confirms either is disabled or excessively delayed | User is unsure or the setting is managed |
| DEVICE-05 | baseline | `/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate`; `--getstealthmode` | Pass when firewall is enabled and exceptions are understood; fail only after ownership, management, and network context are considered | Conflicting managed state or exceptions cannot be interpreted |
| DEVICE-06 | baseline | `spctl --status`; `csrutil status` | Pass when Gatekeeper and System Integrity Protection are enabled; fail when disabled without a verified intentional exception | Nonstandard/unsupported status |
| DEVICE-07 | baseline | Confirm current macOS built-in malware protections are present from supported OS state; verify managed endpoint status through its documented local status surface when applicable | Pass only with supported OS plus non-bypassed built-in or managed protection; fail on a verified bypass or disabled managed protection | No reliable effective-status surface |
| DEVICE-08 | baseline | `tmutil latestbackup`; `tmutil status`; ask about separate destination and a recent test restore | Pass when a recent separate backup and restore test are established; fail when explicitly absent or stale | Non-Time-Machine backup cannot be verified or destination/restore is unsure |
| DEVICE-09 | baseline plus user confirmation | Ask whether Remote Login, Screen Sharing, Remote Management, File Sharing, or related services under System Settings > General > Sharing are enabled and intentional; do not open or view the setting | Pass when services are confirmed disabled or justified; fail when a service is confirmed enabled and unnecessary | User is unsure or effective state is managed |
| DEVICE-10 | deep: listeners | `lsof -nP -iTCP -sTCP:LISTEN` | Pass when every summarized listener is expected and minimally bound; fail only for a verified unnecessary exposure | Process ownership or binding cannot be established |
| DEVICE-11 | baseline | `profiles status -type enrollment`; identify recognized endpoint tooling without listing all apps | Pass when management state matches ownership and controls are not bypassed; fail on a verified bypass | Enrollment or tooling state is ambiguous |
| ACCOUNT-05 | baseline | `id -Gn`; ask whether daily work unnecessarily uses administrator privileges | Pass when privilege use is appropriate; fail only when unnecessary daily admin use is confirmed | Group membership lacks usage context |
| APP-01 | deep: applications | `system_profiler SPApplicationsDataType`; retain only security-relevant names and versions; current-version lookup needs network approval | Pass/fail only for individually verified supported or unsupported security-relevant apps | Inventory incomplete or current lookup unavailable |
| APP-02 | deep: applications | For a named app, `spctl -a -vv <approved-app-path>` plus the user's confirmation of its source or publisher | Pass for a verified trusted signer and user-confirmed trusted source; fail for a verified untrusted signer or source | Provenance cannot be established |
| APP-03 | deep: browser extensions | Review a user-provided extension list or consented local metadata for name, publisher, update status, and permissions; do not open or automate the browser | Pass for an intentional, supported, minimally privileged set; fail only for a verified unsafe or unwanted extension | User declines, no list is provided, or state cannot be established safely |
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
