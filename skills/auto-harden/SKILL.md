---
name: auto-harden
description: Autonomously review, remediate, validate, and repeat on a feature-branch diff using independent correctness, security, architecture, test, documentation, and deployment lenses. Use only when the user or an outer workflow authorizes code edits and wants hardening to proceed without approval between rounds.
---

# Auto Harden

Harden a feature branch end to end. This is the editing counterpart to `harden-diffs`.

Read before starting:

- The sibling `harden-diffs` skill, including both of its references.
- [implementation-brief.md](references/implementation-brief.md).

## Non-negotiable boundaries

- Do not ask for confirmation between review, implementation, and validation rounds.
- Do not push, merge, open a pull request, deploy, or modify an external tracker unless the user separately authorizes that action.
- Do not work directly on the resolved base branch.
- Preserve pre-existing local changes. Never stage or commit unrelated work.
- Do not weaken tests, validation, authorization, or compiler settings to make a check pass.
- Halt on a required product or architecture decision, missing authority, possible secret exposure, or destructive data change.
- Make at most three hardening rounds unless the caller supplies a lower limit. Avoid unbounded loops.

Invoking this skill authorizes in-repository edits for the selected diff. It does not authorize external side effects.

## 1. Preflight

1. Confirm `pwd` and `git rev-parse --show-toplevel` agree with the intended project.
2. Capture the current branch, remote default branch, and `git status --porcelain=v1`.
3. Resolve the base branch using the `harden-diffs` precedence.
4. Halt if the current branch is the base branch.
5. Record the pre-existing dirty-file set. If it overlaps the target files, proceed only when the required edits can be isolated safely; otherwise halt with the overlap listed.
6. Read the repository's instructions and the work item's acceptance criteria and non-goals.

## 2. Review round

Run the complete `harden-diffs` workflow in read-only mode:

- build one evidence packet;
- run all three independent lenses;
- verify every finding against source;
- discard unverified, duplicate, and out-of-scope findings;
- order verified findings by severity and dependency.

If zero findings survive, finish successfully.

## 3. Implement

Give one implementer the consolidated findings and [implementation-brief.md](references/implementation-brief.md). Use a single writer so simultaneous edits cannot corrupt the working tree.

Implement all verified Must Fix and Should Fix findings that are inside the authorized scope. Implement Nice to Have findings only when they are local, low-risk, and do not broaden the change. Record the rest as follow-ups in the final report without writing them to an external system.

For each fix:

- make the smallest complete change;
- add or strengthen a test when behavior changes;
- update comments or docs that became inaccurate;
- preserve public interfaces unless the finding requires a deliberate change;
- cite the finding in the implementer's handoff, not in production comments.

## 4. Validate

Discover verification commands in this order:

1. explicit user or repository instructions;
2. CI workflow commands;
3. package scripts, task runners, build files, and test configuration;
4. targeted compiler, linter, and test commands for the changed surface.

Run targeted checks first, then the complete repository-native gate. For deployment or mobile changes, include the closest non-destructive release-build or configuration validation available. Record exact commands and outcomes.

If validation fails, make one focused repair attempt for that failure and rerun the failing command. Halt if the same failure remains after the repair or if the fix would exceed scope.

## 5. Commit the round

When the round passes:

1. Confirm the staged set contains only files changed by this run.
2. Create one local commit with a descriptive message, unless the caller disabled commits.
3. Never push.

If pre-existing changes make a safe commit impossible, leave this run's changes unstaged and report that clearly.

## 6. Repeat with diminishing-return checks

Run another complete review against the updated branch.

Stop when any condition is true:

- no verified findings remain;
- three rounds have completed;
- the same unresolved finding recurs after one focused repair;
- the next change requires a human decision or external authority;
- a round produces no meaningful reduction in verified risk.

## 7. Report

```markdown
## Auto-Harden Complete

**Rounds:** <count>
**Findings fixed:** <must>/<should>/<nice>
**Remaining:** <count and reason>
**Files changed:** <count>
**Local commits:** <SHAs or none>
**Validation:** <commands and pass/fail>
**External actions:** none
```

On a halt, replace the heading with `## Auto-Harden Halt` and include the reason, safe state, completed validation, and exact human decision required.
