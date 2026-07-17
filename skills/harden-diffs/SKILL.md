---
name: harden-diffs
description: Run a skeptical, source-verified hardening review of a branch or pull-request diff without modifying code. Use after implementation when a user wants security review, edge-case analysis, architecture checks, test-gap discovery, deployment hardening, or a concrete remediation plan.
---

# Harden Diffs

Produce a verified remediation plan. Do not edit source, commit, push, open pull requests, or write to an external tracker.

Read both reference files before starting:

- [review-lenses.md](references/review-lenses.md) for the three reviewer briefs.
- [review-rubric.md](references/review-rubric.md) for evidence, taxonomy, and severity rules.

## 1. Establish scope

1. Confirm the repository root with `git rev-parse --show-toplevel`.
2. Capture `git status --short --branch`. Treat existing changes as user-owned.
3. Resolve the comparison base in this order:
   - an explicit user argument;
   - the pull request base branch, when available;
   - the remote default branch from `refs/remotes/origin/HEAD`;
   - an existing `main`, `master`, or `develop` branch.
4. State the selected base. Do not silently invent one.
5. If a work item or specification is supplied, extract its acceptance criteria, non-goals, and security constraints. Use a connected tracker only when it is available and authorized.
6. Read the nearest applicable repository instructions, including `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `SECURITY.md`, architecture docs, and domain rule files.

Find the merge base and changed files:

```bash
MERGE_BASE="$(git merge-base "$BASE_BRANCH" HEAD)"
git diff --name-status --find-renames "$MERGE_BASE"...HEAD
```

Exclude generated build output only when repository instructions establish that it is generated. Do not automatically exclude lockfiles, deployment configuration, migrations, or generated security policy.

If there is no committed diff, report that clearly. Review an uncommitted diff only when the user explicitly asks.

## 2. Build the evidence packet

Read:

- every changed file in full;
- the immediate exports and callers affected by each change;
- shared utilities or policy seams the change bypasses or extends;
- nearby tests and fixtures;
- CI, release, mobile, infrastructure, or permission files touched by the diff.

Create one compact packet containing the base branch, changed-file list, work-item scope, repository rules, and relevant source paths. Give the same packet to every reviewer.

## 3. Run three independent lenses

Run all three briefs from [review-lenses.md](references/review-lenses.md):

1. Correctness and security
2. Architecture and project policy
3. Coverage, documentation, and operations

Use parallel reviewers when the active environment supports them. Otherwise perform the lenses sequentially and keep their findings separate until synthesis. Never collapse the three lenses into one generic pass.

Every finding must include:

- an exact `file:line` reference;
- severity;
- one taxonomy tag;
- the failure or risk;
- a concrete, bounded fix;
- the validation that would prove the fix.

## 4. Verify and synthesize

For every proposed finding:

1. Reopen the cited source and confirm the claim.
2. Discard anything without a real code reference or reproducible configuration reference.
3. Enumerate class findings using the named method and list every instance in the reviewed scope.
4. Merge duplicates within the same code path and retain the higher severity.
5. Check the work item's non-goals. Do not disguise scope expansion as hardening.
6. Classify the remediation as `code-fix`, `test-gap`, `doc-fix`, `config-fix`, or `follow-up`.

## 5. Return the plan

Use this structure:

```markdown
## Hardening Plan: <branch or work item>

**Base:** <base branch and merge-base SHA>
**Review lenses:** 3 completed
**Verified findings:** <count>
**Discarded:** <unverified count> unverified; <duplicate count> duplicate; <out-of-scope count> out of scope
**Must Fix:** <count> | **Should Fix:** <count> | **Nice to Have:** <count>

| # | Finding | Lens | File:Line | Severity | Tag | Kind | Recommended fix | Proof |
|---|---|---|---|---|---|---|---|---|

### Implementation order
1. Exploitable or data-integrity failures
2. Other Must Fix items
3. Should Fix code and configuration
4. Tests and documentation
5. Nice to Have items that remain inside scope
6. Repository-native verification gate

### Constraints and follow-ups
- <non-goals, external dependencies, or decisions requiring a human>
```

If no findings survive verification, say so and list the evidence reviewed. Do not manufacture work to fill the table.
