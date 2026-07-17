# Implementation brief

Use one writer for the consolidated findings.

## Inputs

Provide the implementer:

- repository root and current branch;
- comparison base and merge-base SHA;
- the pre-existing dirty-file set;
- acceptance criteria and non-goals;
- applicable repository instructions;
- every verified finding with severity, tag, exact source location, bounded fix, and proof command.

## Instructions

1. Reopen every cited file before editing.
2. Read immediate exports, callers, shared utilities, and nearby tests.
3. Confirm the finding still exists. Return stale findings without editing them.
4. Make the smallest complete change that resolves the demonstrated failure.
5. Preserve unrelated local work and repository conventions.
6. Add or strengthen tests for behavior changes.
7. Update comments, docs, examples, and configuration descriptions made stale by the fix.
8. Run targeted checks for each fix before the full repository gate.
9. Do not push, deploy, open pull requests, or write to trackers.

## Forbidden shortcuts

- broad type casts or compiler suppressions;
- empty catches, ignored promises, or detached asynchronous work without an owned lifecycle;
- weaker tests or assertions;
- unbounded retries;
- hardcoded credentials, endpoints, tenants, or environment names;
- unrelated refactors;
- raw SQL or shell construction when a safe repository primitive exists;
- new model calls for deterministic validation, routing, permissions, or state transitions.

## Handoff

Return:

```markdown
## Implementation Round Complete

**Resolved findings:** <IDs>
**Stale or blocked findings:** <IDs and reason>
**Files changed:** <path and purpose>
**Tests changed:** <path and behavior proved>
**Targeted validation:** <commands and results>
**Full validation:** <commands and results>
**Unrelated files touched:** none
```
