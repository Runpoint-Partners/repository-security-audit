# Repository security domain matrix

Select domains from the inventory. Mark every domain `reviewed`, `not-applicable`, `excluded`, or `unknown`.

This matrix draws on the [NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final), [OWASP ASVS 5.0](https://owasp.org/www-project-application-security-verification-standard/), and [CIS Controls v8.1](https://www.cisecurity.org/controls/v8). These are coverage aids, not substitutes for a repository-specific threat model.

## 1. Architecture and threat model

- Assets, adversaries, entry points, trust boundaries, data flows, and privileged operations.
- Security assumptions, external dependencies, failure domains, and high-impact business actions.
- Isolation between users, accounts, organizations, tenants, environments, and workloads.

## 2. Identity and access lifecycle

- Registration, authentication, session creation, expiration, renewal, revocation, and logout.
- Authorization at every read, write, export, background task, websocket, webhook, and admin boundary.
- MFA, passkeys, SSO, account linking, recovery, invitations, role changes, service accounts, and dormant access.
- Brute force, credential stuffing, account enumeration, replay, and confused-deputy paths.

## 3. Input, output, and business logic

- Validation, canonicalization, encoding, file handling, deserialization, and parser limits.
- SQL, shell, template, log, header, path, prompt, and expression injection.
- XSS, CSRF, CORS, CSP, clickjacking, cookies, redirects, caching, and browser storage.
- SSRF, unsafe URLs, webhooks, callbacks, deep links, and request smuggling boundaries.
- State machines, idempotency, ordering, race conditions, partial failure, and abuse of valid workflows.

## 4. Data, privacy, and cryptography

- Data classification, minimization, purpose, retention, deletion, export, and legal/privacy constraints.
- Encryption at rest and in transit, key generation, storage, rotation, revocation, recovery, and algorithm choices.
- Randomness, signatures, certificates, hashing, token construction, and sensitive comparison behavior.
- Backups, restore testing, audit trails, sensitive logging, redaction, and data disposal.

## 5. Secrets and credentials

- Secrets in tracked files, ignored files, history, CI variables, artifacts, logs, client bundles, and examples.
- Scope, lifetime, rotation, least privilege, break-glass access, and response when exposure is possible.
- Never expose a secret value in the audit report. Record only type, location, and a redacted fingerprint when needed.

## 6. Dependencies and supply chain

- Direct and transitive advisories, reachability, lockfile integrity, update policy, and unsupported components.
- Package provenance, install scripts, dependency confusion, typosquatting, malicious updates, and vendored code.
- SBOM availability, build reproducibility, artifact signing, provenance, release permissions, and third-party actions.

## 7. Infrastructure and deployment

- Infrastructure-as-code, cloud IAM, network exposure, storage policy, containers, orchestration, DNS, and TLS.
- Environment separation, deployment credentials, CI token permissions, protected branches, approvals, and rollback.
- Debug features, test fixtures, development endpoints, insecure defaults, and production configuration drift.
- Mobile signing, entitlements, exported components, URL schemes, update channels, and release-build behavior.

## 8. Availability and operations

- Rate limits, quotas, resource exhaustion, amplification, expensive queries, job storms, and denial-of-service paths.
- Timeouts, retries, circuit breaking, idempotency, graceful degradation, and dependency failures.
- Security logs, monitoring, alerting, incident response, forensic usefulness, and recovery procedures.
- Backup freshness, restore evidence, disaster recovery, and single points of failure.

## 9. Verification and secure development

- Security requirements, ownership, code review, protected workflows, and separation of duties.
- Unit, integration, end-to-end, abuse-case, fuzz, property, migration, and release tests.
- Static analysis, dependency review, secret-exposure review under the tooling safety boundary, dynamic testing, and regression coverage.
- Root-cause prevention: shared fixes, guardrails, tests, linters, and documentation that prevent recurrence.
