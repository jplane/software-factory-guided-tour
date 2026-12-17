# Security landscape — cooperating loops, not a single scanner

**Scenario:** An alert enters a governed loop: *detect → scope/policy → triage → remediate → test/scan/review → decide/merge → re-scan/measure*. At each junction ask whether evidence is complete and whether a person must approve.

| Capability | Good at | Caveat / integration boundary |
| --- | --- | --- |
| GitHub Code Security / CodeQL | SAST / code scanning, path and rule evidence, code fix verification | Language, repository and licensing coverage vary. Confirm available alerts and scan status. |
| GitHub Copilot Autofix | Suggesting remediations to code scanning alerts | Suggestions require review; availability, entitlements and alert support vary. Does not prove a fix without rescan and tests. |
| Dependabot alerts/updates | Dependency vulnerability advisories and upgrade PRs | Version bump may break behavior; validate and review. |
| GitHub Secret Protection / secret scanning and push protection | Detecting/preventing supported credential patterns | No real secrets should ever be introduced for a lab. Alerts require incident handling if genuine. |
| Repository policies: CODEOWNERS, protected branches and required checks | Enforcing human review / safety controls | Rulesets are admin-controlled; different from agents' written guidance. |
| Perception, M-DASH and other Microsoft security initiatives | Potential deeper system/security evaluation or coordinated risk work | Internal access, supported use cases and product maturity must be confirmed by product owners. Do not assume a ready-to-use public integration with GHAS. |
| Azure workload security and runtime monitoring | Post-deploy/runtime signals | Not the same as source scanning. Requires a deployment and suitable telemetry/policy. |

## Triage decisions

- **False positive:** document why with exact evidence and have an owner review; do not silently dismiss.
- **Uncertain:** request appropriate human investigation; no auto-remediation or merging.
- **Actionable:** scope fix, branch/PR, regression tests, independent code review, re-scan and continued monitoring. Enable auto-merge **only in a separate, policy-controlled advanced exercise** (not provided here).

Differentiate urgent security debt burndown from ongoing **stay green** posture. A one-time alert count reduction does not establish sustainable prevention; ongoing scan coverage, mean time to remediation and recurrence matter.

Docs: [CodeQL scanning](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning), [Setup types](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types), [Autofix](https://docs.github.com/en/code-security/concepts/code-scanning/autofix-for-code-scanning), [Dependabot](https://docs.github.com/en/code-security/dependabot), [Secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning). Verify live product docs before enabling billable features.
