# Computer audit network policy

Network access is limited to fixed-domain lifecycle and security guidance. It must never use an authenticated browser session or transmit device inventory, names, paths, identifiers, findings, or raw command output.

## Allowed destinations

- `support.apple.com` and `apple.com` for Apple lifecycle and security guidance;
- `learn.microsoft.com` and `support.microsoft.com` for Windows lifecycle and security guidance;
- `ubuntu.com` and `debian.org` for Ubuntu and Debian lifecycle and security guidance;
- `cisa.gov`, `nist.gov`, and `cisecurity.org` for general control guidance.

Use a stateless network retrieval tool. Never use browser automation, the user's authenticated browser, cookies, saved sessions, search history, or account state. Do not use a general search engine when the authoritative destination is known.

Before the first request, state the destination, purpose, and non-sensitive query or document path. Comprehensive consent covers only the allowlist above. Any other domain or purpose is prohibited during the audit; record the affected control `unknown` instead of requesting an exception or expanded approval.

Do not run a native live update scan, package refresh, advisory command, or operating-system update check. Those commands may contact custom repositories, mirrors, proxies, authenticated sources, or undocumented service domains. Use cached local state, the fixed-domain documentation above, a visual status that does not initiate a check, or user confirmation; otherwise record pending-update status `unknown`.

Never put an installed application name, extension name, process, listener, path, username, device name, account name, serial, IP address, audit finding, or other local inventory in a URL, query, request body, header, or uploaded file.
