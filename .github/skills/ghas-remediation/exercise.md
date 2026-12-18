# Exercise - close the security-remediation loop

**Prerequisites:** the private copy and locally built container from [sandbox setup](../../agents/learning-companion-setup.md), Issues, applicable CodeQL/code scanning entitlement and permissions, and an approved synthetic-only sandbox. Check policies and costs; Autofix is optional. See [CodeQL setup](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types) and [Autofix](https://docs.github.com/en/code-security/concepts/code-scanning/autofix-for-code-scanning). Never disable existing scanning or branch protections.

## 1. Establish the clean baseline

- Confirm the private remote, permissions, policy and current scanning configuration. Follow [sandbox setup](../../agents/learning-companion-setup.md) to create `lab/security` from the recorded baseline SHA, push it with approval, and verify CI and effective branch rules. Baseline `/greet` in `examples/sample-app/Program.cs` HTML-encodes input; the focused test in `test_lab_loop.py` checks this. Build and run the test suite as in the [sample README](../../../examples/sample-app/README.md).
- If already enabled, let the approved scanning configuration run. If not, enable a supported C# CodeQL configuration **only with separate approval** for the setting, permissions and costs; otherwise use paper triage and do not claim a scan. If the intended finding is already present before injection, stop and explain; do not suppress it.

## 2. Inject one controlled flaw

- Explain the exact risk: removing output encoding can allow reflected HTML injection; it will be committed and visible to permitted repo users and scanners. Use only a private disposable copy, synthetic data and a path branch; the container is not a security boundary. Do not expose the app publicly or add exploit payloads or real secrets. Obtain explicit approval, including rollback by restoring the original line.
- On a new worker branch from `lab/security`, replace only `WebUtility.HtmlEncode(name)` with `name` in the `/greet` response. Rebuild the work image and run its tests: the HTML-encoding test should fail; this is intentional evidence, not proof of a scanner alert. With separate approval, commit and push the controlled change, and open a PR targeting `lab/security`. Automatic scans after injection are acceptable; never turn them off to delay discovery.
- Obtain a real CodeQL result using the repository's permitted configuration. Confirm the scan actually analyzed the injected commit and inspect the alert's rule, location and **branch/ref**. A default-branch view may not show branch-only findings. The precise query, setup and branch coverage vary; if the intended finding does not appear, record the missing evidence and stop or do paper triage. Do not claim a live alert.

## 3. Triage and fix

- A human decides actionable / false positive / uncertain using the actual evidence, checks duplicates, names an owner and fills in the [shared issue handoff](../../../references/issue-handoff.md). Create a synthetic issue only with approval. Do not dismiss an alert merely to pass.
- Restore the encoded output on the same worker branch; leave the regression test intact, rebuild the image and rerun tests. With approval, push and inspect the new PR checks. If available, requesting Copilot Autofix is a separate approved action; review its output, not just its claim.
- Verify tests and a completed scan of the **fixed branch/commit**. Confirm the applicable finding is no longer present in that scan and inspect other results; do not claim default-branch closure for a branch-only alert. A human security owner reviews the fix, residual risk and PR, decides whether to merge into `lab/security`, and decides issue closure. Remove the injected flaw even if scanning is unavailable, or discard the worker branch with explicit approval.

## 4. Report and extend

- Feed actual evidence and uncertainty back to the finding or owner. A rescan does not prove reduced deployed exposure. Follow [add agentic automation](../../../references/agentic-extension.md) using only a synthetic issue; the report cannot dismiss alerts or replace scanning.

**Verified:** approved injection, actual branch-specific finding, owned issue, tested fix, completed applicable rescan, human review and feedback, plus a reviewed agentic run. **Partial:** identify missing evidence. **Walkthrough-only:** no assertion of scanning or a real finding.
