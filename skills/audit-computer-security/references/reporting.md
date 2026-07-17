# Computer audit report

## Completion gate

Do not create the final report while consented checks or human-only questions are still pending. A mid-audit update must be titled `Audit in progress`, list what remains, and stay in the conversation rather than creating a final report artifact. The user may explicitly skip remaining checks; record them as `unknown` and then finish.

Return the final report in the conversation by default. Do not create a report file, temporary artifact, or repository write unless the user explicitly requests a file and approves its path. Warn that the report contains sensitive findings and restrict it to owner-only permissions where the platform supports that.

## Plain-English summary

Start with:

- audit mode: Private or Comprehensive, plus completed, skipped, and excluded scope;
- overall posture: urgent action, important improvements, routine improvements, or no confirmed failures;
- what was checked automatically and what required the user's answer;
- `Fix these first`: the three most important actions, why they matter, and who should act;
- confirmed failures by severity;
- important unknowns;
- whether the device appears managed and when IT must act.

Avoid unexplained acronyms, fear-based language, and process trivia. Do not mention this toolkit's validator or use its self-checks as evidence about the user's computer.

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

## Permission and action ledger

In the technical appendix, record the consented mode, the exact permission bundle, network destinations by purpose, terminal commands by control, and every Computer Use action using the ledger in [visual-audit.md](visual-audit.md). State plainly that the ledger is self-authored and not independent proof. Tell the user to compare it with the runtime's native tool-call transcript, note that neither is a tamper-proof operating-system log, and point to [TRUST.md](../../../TRUST.md) for independent review and permission revocation.

## User-only actions

Keep password changes, vault unlocks, MFA/passkey enrollment, recovery-code handling, financial accounts, and identity-provider recovery as guided user actions. The agent may explain where the user should go, but must not navigate or view those account surfaces or see or store secret values, even in Comprehensive mode.

## Unknowns

List each unknown, why it could not be checked safely, and the smallest user or IT action that would resolve it. Unknown does not mean failed.
