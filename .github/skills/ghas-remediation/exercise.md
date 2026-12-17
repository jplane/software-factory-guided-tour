# Exercise — GHAS remediation

**Estimated:** 60 min. **Prerequisites:** approved sandbox with GitHub repository security settings access and (where applicable) code scanning/CodeQL entitlement; optional Copilot Autofix availability. See [official CodeQL setup](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types) and [Autofix](https://docs.github.com/en/code-security/concepts/code-scanning/autofix-for-code-scanning).

## 1. Map surface and access

- Ask: Is repository private/public? Which security products and licenses are enabled? Which policy restricts scanning and billing? Show in GitHub **Security → Code scanning / Dependabot / Secret scanning** where present. Differentiate source SAST (CodeQL), dependency alerts and push protection; no single service covers all categories.
- Discuss the attached security flow conceptually: alerts → scope/policy → triage (false positive / uncertain / actionable) → remediation PR → checks/review → re-scan → measure. **Do not** enable automated merge; always require human approval.

## 2. Choose a real alert or a paper case

- If an already permitted, non-sensitive code scanning alert exists in **this sandbox**, select one with a reproducible code location and severity, then record rule ID, code location, evidence and why actionable. For uncertainty, ask for human/security-owner review. Do not expose proprietary code in the learning record.
- If none exists, with approval and entitlements, enable CodeQL **default setup** for an appropriate supported language and wait for a completed initial analysis. If there are still zero alerts, record a healthy-scan observation; do **not** fabricate a vulnerability or deliberately check in credentials. Use the optional public/documented vulnerability scenario only as *paper triage*.
- If default setup is unavailable or unsupported, explain the advanced setup choice; do not deploy advanced workflows or incur costs without approval.

## 3. Propose a bounded fix

- For an actual alert, inspect code path and tests. If the alert exposes **Autofix**, request its suggested fix only with explicit approval, check all changes and policy. Otherwise write a minimal human/Copilot-assisted remediation on a branch; compare blast radius, alternatives and possible regression.
- Ask: "What functional test would fail if this fix altered valid behavior?" Add targeted tests. Prefer draft PR with a review summary. Never accept generated security code without inspection; Autofix is a suggestion, not proof.

## 4. Verify closure and feedback

- Record baseline alert ID and scan state, relevant unit tests and diff; rerun scanning (or wait for PR/branch scan) and confirm the original alert is resolved in the applicable ref while no new alerts appeared. A passing build alone does not prove remediation; a dismissed alert alone does not prove a fix.
- Obtain human/security owner review, classify remaining risk, document if false positive or blocked with rationale and evidence. No auto-merge, no actual dismissal without separately approved policy action.

## Optional: agentic reporting boundary

- Discuss how a GitHub Agentic Workflow could summarize **synthetic, non-sensitive** triage notes for human review, alongside CodeQL, Dependabot, or secret scanning. Specify its input, manual trigger, permissions and report-only output; do not expose real alert details or grant security-event access for this exercise.
- If an existing sandbox workflow is approved and limited to those inputs, run it manually only with learner approval, then compare its report to the synthetic notes. Otherwise this is a design-only discussion. It cannot confirm remediation, dismiss alerts, replace a re-scan, or approve a PR. See the [first agentic automation exercise](../first-agentic-automation/exercise.md) for workflow setup.

**Verified done:** an actual alert (or zero-alert initial scan, labeled accordingly), documented triage, tested remedial PR where applicable, completed re-scan and human review decision. **Fallback:** `walkthrough-only` paper case with no assertion of executed scanning/Autofix.
