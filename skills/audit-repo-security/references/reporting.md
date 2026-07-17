# Repository audit report

Write for a decision-maker first and an engineer second.

## 1. Decision brief

Keep this to one page:

- overall posture: urgent action, material gaps, manageable gaps, or no confirmed findings;
- what was audited, durable audit ID, target-manifest digest, frozen HEAD SHA, and whether scope was repository or diff;
- the three most important risks in plain English;
- who or what could be affected;
- immediate decisions or approvals needed;
- confirmed finding counts by severity;
- the most important unknowns and exclusions;
- a clear statement that no audit guarantees the absence of vulnerabilities.

Avoid acronyms unless immediately explained.

## 2. Coverage manifest

```markdown
| Surface or domain | Status | Evidence reviewed | Exclusion or unknown reason |
|---|---|---|---|
```

Report totals for `reviewed`, `not-applicable`, `excluded`, and `unknown`.

## 3. Agent-ready correction queue

```markdown
| ID | Correction | Severity | Impact | Automatable | Approval | Rollback | Verification |
|---|---|---|---|---|---|---|---|
```

Include only confirmed findings. Preserve the full required finding record in the appendix.

## 4. Needs verification and unknowns

List what evidence would resolve each item and whether a human, runtime owner, or external system is needed.

## 5. Technical appendix

- audit ID, redacted target manifest, manifest digest, and tool versions;
- threat model and data-flow summary;
- full finding records;
- commands run and redacted results;
- discarded candidates with concise reasons;
- validation proposed for each correction.
