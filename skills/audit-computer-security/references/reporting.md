# Computer audit report

## Plain-English summary

Start with:

- overall posture: urgent action, important improvements, routine improvements, or no confirmed failures;
- what was checked automatically and what required the user's answer;
- the three most important actions and why they matter;
- confirmed failures by severity;
- important unknowns;
- whether the device appears managed and when IT must act.

Avoid unexplained acronyms and avoid fear-based language.

## Coverage

```markdown
| Control | Status | Redacted evidence | What remains unknown |
|---|---|---|---|
```

Use `verified-pass`, `verified-fail`, `user-confirmed-pass`, `user-confirmed-fail`, `unknown`, or `not-applicable`.

## Agent-ready correction queue

Assign stable IDs such as `MACHINE-001`.

```markdown
| ID | Correction | Severity | Plain-English impact | Automatable | Actor | Approval | Rollback | Verification |
|---|---|---|---|---|---|---|---|---|
```

Actors are `agent`, `user`, or `IT`. Only `verified-fail` and `user-confirmed-fail` enter this queue. Human-only failures are non-automatable and user-owned.

For each item retain a detailed record:

- affected control;
- audit ID and redacted target-manifest digest;
- redacted evidence and collection method;
- severity and confidence;
- current state and desired state;
- correction steps without secret material;
- whether admin access, reboot, network access, external account login, or recovery readiness is required;
- rollback and proof of success.

## User-only actions

Keep password changes, vault unlocks, MFA/passkey enrollment, recovery-code handling, financial accounts, and identity-provider recovery as guided user actions. The agent may explain where the user should go, but must not navigate account settings, view the user's screen, or see or store secret values.

## Unknowns

List each unknown, why it could not be checked safely, and the smallest user or IT action that would resolve it. Unknown does not mean failed.
