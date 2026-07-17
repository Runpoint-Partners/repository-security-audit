# Auto Harden

Portable agent skills for skeptical code hardening after implementation.

The repository contains two complementary workflows:

- `harden-diffs` performs a read-only, three-lens review and returns a source-verified remediation plan.
- `auto-harden` applies the verified findings, runs repository-native validation, and repeats with bounded stopping conditions.

The review lenses are intentionally independent:

1. correctness and security;
2. architecture and project policy;
3. coverage, documentation, and operations.

Each finding must cite an exact source location, survive a verification pass, and include proof of remediation. The workflows preserve local changes, honor repository-specific instructions, avoid speculative scope expansion, and never push or deploy without separate authorization.

## Bundle map

The bundle is self-contained:

- `skills/auto-harden/SKILL.md` is the autonomous orchestrator.
- `skills/harden-diffs/SKILL.md` is the human-supervised, read-only counterpart.
- `skills/harden-diffs/references/review-lenses.md` contains the correctness/security, architecture/policy, and coverage/operations reviewer roles.
- `skills/harden-diffs/references/review-rubric.md` defines evidence, taxonomy, severity, and scope discipline.
- `skills/auto-harden/references/implementation-brief.md` defines the single-writer remediation role.

The reviewer and implementer roles are references rather than runtime-specific agent configuration, so the workflow can use native subagents when available and still operate sequentially when they are not.

## Install

Install both skill directories into the skill location used by your agent runtime. For Codex:

```bash
cp -R skills/harden-diffs "${CODEX_HOME:-$HOME/.codex}/skills/"
cp -R skills/auto-harden "${CODEX_HOME:-$HOME/.codex}/skills/"
```

For a project-local installation, copy the same directories into the runtime's repository-local skills directory. Keep the two skills together because `auto-harden` uses the review workflow and rubric from `harden-diffs`.

## Use

Read-only review:

```text
Use $harden-diffs to review the current feature branch against the remote default branch.
```

Autonomous remediation without pushing:

```text
Use $auto-harden to review, fix, validate, and repeat on the current feature branch. Do not push.
```

An explicit base branch or work-item identifier can be included in either request.

## Design goals

- Exhaustive enough to catch edge cases that normal implementation review misses.
- Concrete enough that every finding is independently verifiable.
- Portable across languages, frameworks, CI providers, and deployment targets.
- Particularly attentive to mobile release configuration, authorization boundaries, supply-chain changes, and secrets.
- Safe for unattended execution because external side effects are excluded and loops are bounded.

## Validate

```bash
python3 scripts/validate.py
```

No license has been selected while the repository remains private.
