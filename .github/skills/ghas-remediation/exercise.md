# Exercise - close the security-remediation loop

**Estimated:** 60-120 min. **Prerequisites:** the approved learner-owned copy from the [README](../../../README.md), GitHub Issues, security settings access and (where applicable) code scanning/CodeQL entitlement; optional Copilot Autofix and agentic-workflow availability. See [official CodeQL setup](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types) and [Autofix](https://docs.github.com/en/code-security/concepts/code-scanning/autofix-for-code-scanning).

## 1. Map surface and access

- Ask: Is repository private/public? Which security products and licenses are enabled? Which policy restricts scanning and billing? Show in GitHub **Security → Code scanning / Dependabot / Secret scanning** where present. Differentiate source SAST (CodeQL), dependency alerts and push protection; no single service covers all categories.
- Discuss the attached security flow conceptually: alerts → scope/policy → triage (false positive / uncertain / actionable) → remediation PR → checks/review → re-scan → measure. **Do not** enable automated merge; always require human approval.

## 2. Choose a real alert or a paper case

- If an already permitted, non-sensitive code scanning alert exists in **this sandbox**, select one with a reproducible code location and severity, then record rule ID, code location, evidence and why actionable. For uncertainty, ask for human/security-owner review. Do not expose proprietary code in the learning record.
- If none exists, with approval and entitlements, enable CodeQL **default setup** for an appropriate supported language and wait for a completed initial analysis. If there are still zero alerts, record a healthy-scan observation; do **not** fabricate a vulnerability or deliberately check in credentials. Use the optional public/documented vulnerability scenario only as *paper triage*.
- If default setup is unavailable or unsupported, explain the advanced setup choice; do not deploy advanced workflows or incur costs without approval.

## 3. Propose a bounded fix

- A human checks for duplicate issues and records the finding, evidence, owner, scope, acceptance criteria, independent check, decision maker and feedback destination using the [shared handoff](../../../references/issue-handoff.md). With explicit approval, create the issue in the learner-owned copy. For a paper case, mark the issue and all later results synthetic; do not imply a real alert exists.
- For an actual alert, inspect code path and tests. If the alert exposes **Autofix**, request its suggested fix only with explicit approval, check all changes and policy. Otherwise write a minimal human/Copilot-assisted remediation on a branch; compare blast radius, alternatives and possible regression.
- Ask: "What functional test would fail if this fix altered valid behavior?" Add targeted tests. Prefer draft PR with a review summary. Never accept generated security code without inspection; Autofix is a suggestion, not proof.

## 4. Verify closure and feedback

- Record baseline alert ID and scan state, relevant unit tests and diff; rerun scanning (or wait for PR/branch scan) and confirm the original alert is resolved in the applicable ref while no new alerts appeared. A passing build alone does not prove remediation; a dismissed alert alone does not prove a fix.
- Obtain human/security owner review, classify remaining risk, document if false positive or blocked with rationale and evidence. No auto-merge, no actual dismissal without separately approved policy action.
- Report the reviewed outcome and remaining risk back to the original finding or its owner. A code rescan is not evidence that deployed runtime exposure has decreased; observe deployment and runtime risk separately if applicable.

## 5. Add agentic automation

- Follow [add agentic automation](../../../references/agentic-extension.md), using synthetic, non-sensitive security triage notes as the input. Review a manually triggered report against the original notes. Do not expose real alert details or grant security-event access by default.
- A report cannot confirm remediation, dismiss alerts, replace a re-scan, or approve a PR. If an actual run is blocked, record the deterministic result separately from the agentic walkthrough.

**Verified:** actual alert, owned issue, tested remedial PR, completed re-scan, human review and feedback, plus a reviewed agentic run. **Partial:** missing scan, fix, feedback or agentic execution. **Walkthrough-only:** paper case with no assertion of executed scanning or Autofix; a zero-alert scan is a healthy observation, not a remediation.
