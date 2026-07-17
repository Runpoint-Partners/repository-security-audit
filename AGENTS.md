# Repository instructions

This repository contains reusable agent skills. Keep every artifact portable and safe to share.

- Do not add client names, product names, private URLs, organization-specific ticket prefixes, internal paths, credentials, or proprietary architecture details.
- Keep repository-specific policy discovery dynamic; never assume one branch name, package manager, tracker, cloud, framework, or programming language.
- Preserve the separation between read-only review (`harden-diffs`) and authorized remediation (`auto-harden`).
- Require exact source evidence for findings and bounded stopping conditions for autonomous work.
- Never grant push, merge, deployment, tracker-write, or other external authority merely because a hardening skill was invoked.
- Run `python3 scripts/validate.py` before committing changes.
