# Review lenses

Use these briefs as independent assignments. Each reviewer receives the same evidence packet and reads source directly.

## Lens 1: Correctness and security

Review only correctness, abuse resistance, data integrity, and security boundaries. Leave architecture consistency and coverage completeness to the other lenses.

Hunt for:

- input edge cases: empty, null, oversized, negative, Unicode, duplicate, reordered, expired, and malformed values;
- authorization missing at read, write, export, background-job, websocket, webhook, and administrative boundaries;
- cross-account or cross-tenant access caused by missing ownership predicates;
- injection paths: SQL, shell, template, log, prompt, header, URL, path traversal, and unsafe deserialization;
- SSRF, open redirects, untrusted deep links, and user-controlled network destinations;
- secret or token exposure through source, logs, client bundles, crash reports, build artifacts, or CI output;
- authentication that fails open, session fixation, replay, insecure token storage, or incorrect expiry handling;
- missing `await`, swallowed failures, double completion, retry duplication, non-idempotent handlers, and race conditions;
- lossy conversions, overflow, timezone errors, and string/number identifier confusion;
- unsafe file permissions, temporary-file handling, or archive extraction;
- mobile release risks: debug flags in release builds, exported Android components, permissive URL schemes, insecure local storage, biometric bypass, overbroad entitlements, signing-key exposure, or development endpoints in production;
- deployment risks: overbroad CI permissions, unpinned third-party actions, secrets crossing trust boundaries, missing environment separation, or unsafe rollback behavior.

Do not recommend speculative controls without a concrete threat path in the changed code. Do not silence type or runtime failures with broad casts, empty catches, ignored promises, or weakened assertions.

For every finding, state the trigger, impact, exact source location, bounded fix, and a test or command that proves remediation.

## Lens 2: Architecture and project policy

Review only architecture, repository rules, locked decisions, dependency direction, and consistency with established seams. Leave line-level correctness and test completeness to the other lenses.

Read the repository's own instructions and relevant architecture decisions before judging the diff.

Hunt for:

- bypassed authentication, authorization, storage, eventing, logging, validation, networking, or cryptography seams;
- dependencies flowing opposite the repository's established layering;
- duplicated policy or protocol logic that should use an existing shared implementation;
- new configuration sources that conflict with the repository's source of truth;
- public API or schema changes without compatible migration, versioning, or consumers;
- release logic that differs silently across platforms or environments;
- mobile/web behavior divergence that is accidental rather than documented;
- production paths coupled to test fixtures, local-only assumptions, or development services;
- supply-chain changes that bypass lockfiles, provenance, review, or minimum-permission conventions;
- patterns that conflict with a nearby, tested implementation in the same codebase;
- model calls used for deterministic routing, validation, retries, permissions, or status transitions;
- defenses that violate an explicit non-goal or broaden scope without reducing a demonstrated risk.

For class findings, name the enumeration method and inspect every analogous path inside the changed surface before reporting.

## Lens 3: Coverage, documentation, and operations

Review only whether the change is proven, observable, supportable, and accurately documented. Leave production-code correctness and architecture policy to the other lenses.

Hunt for:

- changed public functions, handlers, schemas, migrations, or jobs with no direct test;
- happy-path-only tests that omit authorization failures, malformed input, retries, partial failure, cancellation, timeout, or concurrency;
- tests that pass only because they mock away the actual boundary under change;
- mobile tests that cover development builds but not release configuration, background/foreground transitions, deep links, denied permissions, offline recovery, or upgrade paths;
- deployment changes without a non-destructive build, configuration validation, smoke test, rollback check, or artifact inspection;
- stale comments, runbooks, environment-variable docs, diagrams, examples, or rule citations;
- missing structured logs, metrics, audit events, or actionable error context on a new failure path;
- operational behavior with no owner-visible signal or recovery procedure;
- CI changes that no longer exercise the commands developers are told to run;
- tests weakened, skipped, reordered, or made timing-dependent to accommodate the diff.

Apply gap semantics to taxonomy: a repeated missing-test pattern is a class finding only after enumerating every affected entry point in the reviewed scope.

For each gap, provide a three-to-five-line test, documentation, or operational proof sketch.

## Shared output

Return only findings supported by evidence:

```markdown
| Finding | Severity | File:Line | Tag | Recommended fix | Proof |
|---|---|---|---|---|---|
```

If nothing qualifies, return `No verified findings` plus the files and commands reviewed.
