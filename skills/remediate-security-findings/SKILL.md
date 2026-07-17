---
name: remediate-security-findings
description: Safely correct selected, confirmed findings from a repository security audit. Use when a user wants an agent to implement specific repository correction-queue IDs with explicit file scope, approval boundaries, rollback, validation, and no unauthorized pushes, deployments, account changes, secret access, or destructive actions.
---

# Remediate Repository Security Findings

Consume an audit's confirmed correction queue. Do not reinterpret unknowns as failures or launch a fresh broad audit.

Read:

- [remediation-contract.md](references/remediation-contract.md) for authorization and command classes.
- [repo-remediation.md](references/repo-remediation.md) for implementation and validation boundaries.

## 1. Select work explicitly

Require the audit report plus finding IDs or an unambiguous user-approved batch such as “all safe repository fixes.” Never infer a source from “the latest audit.” For each selected item confirm:

- status is `confirmed`;
- audit ID and manifest digest are present, and the current target still matches the recorded repository state;
- current evidence still reproduces;
- correction, actor, approval, rollback, and verification are present;
- the requested action fits the user's authority.

If a field is missing, return the item for clarification or re-verification instead of improvising.

## 2. Build the execution plan

For every selected finding classify commands and state changes with [remediation-contract.md](references/remediation-contract.md). State:

- finding IDs and target;
- files allowed to change and maximum change size;
- expected impact;
- command or state class;
- rollback checkpoint;
- validation;
- actions reserved for the user or an owner.

## 3. Implement narrowly

Follow [repo-remediation.md](references/repo-remediation.md). Independent read-only analysis may run in parallel. Writers may run in parallel only when their file ownership cannot overlap; otherwise use one writer.

Never give an agent broader authority than the selected finding requires.

## 4. Validate and recheck

Run each finding's recorded verification, then a focused regression check of the affected boundary. Do not claim a finding fixed from a command exit code alone when effective state can be checked directly.

If validation fails, stop dependent changes, use the recorded rollback when safe, report the exact current state, and request any missing decision or authority.

## 5. Report

```markdown
## Repository Security Remediation Report

**Selected findings:** <IDs>
**Fixed and verified:** <IDs>
**User or owner action required:** <IDs and exact action>
**Blocked or rolled back:** <IDs and reason>
**Files changed:** <paths>
**Validation:** <evidence>
**External actions:** <none or explicit list>
**Remaining audit unknowns:** <count>
```

Never call the repository secure. State only which selected findings were corrected and verified.
