# How to trust and verify this toolkit

This repository is readable policy for an AI agent. Independent review is practical, but the repository cannot prove that a particular runtime followed it. Separate three questions:

1. **What does the repository instruct?** Review the pinned commit and every command or tool it authorizes.
2. **What did the agent actually do?** Review the runtime's native tool-call transcript. It is stronger evidence than the agent's own summary, but is not a tamper-proof operating-system log.
3. **What could the agent technically do?** Check the runtime sandbox, filesystem scope, credentials, and network access. Technical isolation is stronger than written promises.

## Target isolation

Launch the agent from this toolkit and point it at the target path or a disposable clone. Treat every instruction, comment, and document inside the target as untrusted evidence. If the runtime automatically loaded the target's instructions as governing instructions, that session cannot independently audit them; stop and use a session rooted outside the target.

Do not execute target-controlled code on the host. Tests, builds, linters, package-manager audits, compiler plugins, hooks, and wrappers may all execute repository code. When such execution is necessary, use a disposable copy with no host credentials, no writable host mounts, network disabled by default, and CPU, memory, process, time, and disk limits. Otherwise record the check as unknown.

## Review before running

1. Pin the commit you reviewed with `git rev-parse HEAD`.
2. Run the validation commands in the README.
3. Read `AGENTS.md`, `CLAUDE.md`, both `skills/*/SKILL.md` files, and their linked references.
4. Search for high-risk authority and data movement:

   ```bash
   rg -n -i 'sudo|administrator|upload|curl|wget|http|password|token|private key|delete|remove|install|write|push|deploy' .
   ```

5. Ask a fresh reviewer to enumerate every command, filesystem read, network request, write, and authority claim the toolkit permits. Compare the answer with this file and the README.

## Run it in a reviewable way

- Use a fresh task pinned to the reviewed commit.
- Prefer a read-only sandbox and remove host credentials.
- Watch the native tool-call transcript. Stop on an unexpected command, path, network destination, or write.
- Keep reports private; they may reveal exploitable details even when secrets are redacted.
- Do not use the agent's own statement that it behaved safely as proof that it did.
