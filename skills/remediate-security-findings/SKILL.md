---
name: remediate-security-findings
description: Safely correct selected, confirmed findings from a repository or computer security audit. Use when a user wants agents to implement specific correction-queue IDs with explicit write scope, approval boundaries, rollback steps, validation, and no unauthorized pushes, deployments, account changes, secret access, or destructive system actions.
---

# Remediate Security Findings

Consume an audit's confirmed correction queue. Do not reinterpret unknowns as failures or launch a fresh broad audit.

Read:

- [remediation-contract.md](references/remediation-contract.md) for authorization and command classes.
- [repo-remediation.md](references/repo-remediation.md) for code and configuration changes.
- [computer-remediation.md](references/computer-remediation.md) for personal-device changes.

## 1. Select work explicitly

Require the audit report plus finding IDs or an unambiguous user-approved batch such as “all safe repository fixes.” Never infer a source from “the latest audit.” For each selected item confirm:

- status is `confirmed` for a repository finding, or `verified-fail` / `user-confirmed-fail` for a computer correction;
- audit ID and target-manifest digest are present, and the current target still matches the recorded repository or machine state;
- current evidence still reproduces;
- correction, actor, approval, rollback, and verification are present;
- the requested action fits the user's authority.

If any field is missing, return the item for clarification or re-verification rather than improvising.

## 2. Build the execution plan

For every selected finding classify each command and state change using [remediation-contract.md](references/remediation-contract.md). Produce a short plan with:

- finding IDs and target;
- files or settings allowed to change;
- expected impact and downtime;
- command/state class;
- secrets or recovery boundaries;
- rollback checkpoint;
- validation;
- actions reserved for the user or IT.

Repository fixes may proceed within the authorized file scope. Computer fixes require approval for each batch; high-risk system, encryption, credential, recovery, remote-access, and account changes require approval per item.

## 3. Deploy correction work

For repository targets, follow [repo-remediation.md](references/repo-remediation.md). Independent read-only analysis may run in parallel. Writers may run in parallel only when their file ownership cannot overlap; otherwise use one writer.

For computer targets, follow [computer-remediation.md](references/computer-remediation.md). Serialize all mutations. Do not let multiple agents change the same machine concurrently.

Never give an agent broader authority than the selected finding requires.

## 4. Validate and recheck

Run each finding's recorded verification, then a focused regression check of the affected boundary. Do not claim a finding fixed from a command exit code alone when effective state can be checked directly.

If validation fails:

1. stop further dependent changes;
2. use the recorded rollback when safe;
3. report current state and exact evidence;
4. request the missing decision or authority.

## 5. Report

```markdown
## Security Remediation Report

**Selected findings:** <IDs>
**Fixed and verified:** <IDs>
**User action required:** <IDs and exact action>
**IT or owner action required:** <IDs and exact action>
**Blocked or rolled back:** <IDs and reason>
**Changes made:** <files or settings>
**Validation:** <evidence>
**External actions:** <none or explicit list>
**Remaining audit unknowns:** <count>
```

Never call the target secure. State only which selected findings were corrected and verified.
