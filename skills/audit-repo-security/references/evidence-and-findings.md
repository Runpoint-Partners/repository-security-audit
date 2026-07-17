# Evidence and findings

## Evidence states

- `confirmed`: source-to-sink trace, safe reproduction, deterministic proof, or authoritative runtime evidence confirms the issue.
- `needs-verification`: evidence is credible but one precondition, runtime control, or external state remains unverified.
- `unknown`: the surface could not be inspected or the control could not be established.
- `not-applicable`: the control does not apply, with a recorded reason.

Mental analysis generates candidates. It does not by itself make a confirmed finding.

## Security severity

- `critical`: practical compromise with catastrophic scope, such as unauthenticated broad data access, remote code execution, signing-key compromise, or systemic credential exposure.
- `high`: practical privilege escalation, sensitive data exposure, account takeover, durable supply-chain compromise, or major integrity/availability failure.
- `medium`: meaningful exploit requiring stronger preconditions or affecting a narrower scope.
- `low`: limited security weakness with a concrete path and modest impact.

Keep severity separate from confidence and remediation urgency.

## Required finding fields

Assign stable IDs such as `REPO-001`.

```markdown
### REPO-001 — <plain-English title>

- Audit ID: <durable audit ID>
- Target manifest: <redacted manifest digest>
- Status: confirmed | needs-verification | unknown
- Severity: critical | high | medium | low
- Confidence: high | medium | low
- Disposition: block | fix-now | fix-soon | follow-up | accepted
- Domain: <domain matrix section>
- Weakness: <CWE, ASVS reference, or plain category when applicable>
- Occurrence: instance | class:<enumeration method>
- Affected surface: <users, data, component, environment>
- Plain-English impact: <what an attacker or failure could accomplish>
- Preconditions: <access and state required>
- Attack or failure path: <source → controls → sink/outcome>
- Evidence: <file:line, symbol, command, tool version, or redacted runtime proof>
- Counterevidence considered: <existing controls checked>
- Recommended correction: <smallest complete fix>
- Automatable: yes | partial | no
- Approval required: none | code-owner | security-owner | infrastructure-owner | user
- Rollback: <how to undo safely>
- Verification: <observed proof to run after correction>
```

Never include passwords, tokens, private keys, recovery codes, full personal data, or exploitable proof beyond what the authorized owner needs to remediate.

## Correction queue rules

- Include only `confirmed` findings in the deployable queue.
- Keep `needs-verification` and `unknown` items visible but non-deployable until resolved.
- Do not cap findings; summarize them for executives without dropping the technical list.
- Group class findings only after running and recording the enumeration method.
- Preserve dependencies between fixes so agents do not repair symptoms before shared root causes.
