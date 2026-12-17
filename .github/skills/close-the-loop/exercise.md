# Exercise — close the loop

**Estimated:** 120–180 min, excluding environment setup. **Prerequisites:** completed [issue to draft PR](../issue-to-draft-pr/exercise.md) and [workflow observability](../workflow-observability/exercise.md), with a reviewed draft PR and actual run evidence. Also needed: a learner-controlled disposable GitHub repository, a deployable sandbox app, an isolated staging target, an application signal source, and permissions for review, deployment and observation. No production service or customer data.

The early lab's `tasklabels.py` is a CLI, not a deployable web service. Bring a suitable sandbox app or, with separate approval, adapt a disposable copy. Check target-specific build, deployment, monitoring and rollback instructions before proceeding; this catalog does not provision infrastructure. If prerequisites or access are missing, use the simulated walkthrough below.

## 1. Agree on the loop

- Identify the draft PR, its base and reviewed commit, passing checks, staging environment and owner. Confirm the app and artifact to deploy, monitoring location, access, cost, data handling, cleanup and rollback. Use [GitHub environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) and deployment records where available; do not change protection rules as a shortcut.
- Pick a **sandbox-only** endpoint and an expected response. Agree on a safe synthetic probe, an observable application signal, its source, time window and success criterion. Example: one request to a non-sensitive `/lab-probe` should return HTTP 200; an observed HTTP 500 and its timestamp indicate a defect. Do not use real user traffic or sensitive request contents.
- Identify the prior observability run and how workflow telemetry differs from the app's own response and logs or metrics. Predict which evidence will show the fix worked.

## 2. Release the reviewed change

- Review the PR diff, checks, approvals and rollback path with the learner. The learner decides whether to mark it ready and merge it manually; a draft or an agent's report is not approval. If checks or approvals are missing, stop.
- With separate explicit approval for the exact staging target and side effects, have the learner deploy the reviewed commit using the target's documented procedure. Verify the deployed revision, deployment result and a basic health check. Record actual links or identifiers only when observed. No production deployment, auto-merge or automatic deployment by the companion.

## 3. Observe and triage

- Run the approved synthetic probe once and inspect the app response plus the corresponding staging log or metric. Record the timestamp, expected and actual response, signal source and deployed revision; do not record request bodies, secrets or customer data.
- If no suitable defect exists, the learner may separately approve a small, reversible, non-security defect in a **sandbox-only test endpoint**, then review and deploy it using the same gates. Never introduce a defect into production. If a defect cannot be observed, stop and mark the loop partial rather than inventing a signal.
- Have the learner decide if the signal is actionable and check for duplicates. With explicit approval, create one sandbox issue linking the observed evidence, expected behavior, acceptance test and owning human. An optional approved, manually triggered GitHub Agentic Workflow may propose a **report** from sanitized evidence; it does not create the issue without separate approval or decide the fix. See [first agentic automation](../first-agentic-automation/exercise.md).

## 4. Fix and verify the outcome

- On a new sandbox branch, add a focused regression test that fails for the observed defect; make a bounded fix, rerun tests and open a draft PR with explicit approval. A human reviews the diff, tests and checks. The learner decides whether to mark it ready and merge it manually.
- With separate approval, redeploy the reviewed fix to the same staging target. Repeat the **same** probe and compare the response and corresponding app signal over the agreed window. Record old and new revisions and actual results; a green build or deployment alone is not evidence that the operational signal improved.
- Separately approve and perform a safe rollback drill using the target's documented mechanism, then verify the expected revision and health. If the learner wants to restore the fix afterward, obtain separate approval, redeploy it and repeat the probe. Clean up only the identified sandbox resources with approval. Record whether the issue is ready for human closure; never close it merely because an agent says it is fixed.

## Simulated walkthrough

If live prerequisites are missing, discuss this **invented** sequence without creating resources: revision A passes CI and deploys to staging; `/lab-probe` is expected to return 200 but returns 500; a human accepts a proposed issue; revision B passes the regression test and the same probe returns 200. Ask what release IDs, log evidence, review decision and rollback check would be needed to verify each claim. Mark every result `simulated`, not deployed or observed.

**Verified done:** evidence links the reviewed first change and staging revision to the observed app signal, a human-triaged issue, reviewed follow-up change, redeployed revision, repeated successful probe and verified rollback drill. Missing evidence is `partial`; the simulated walkthrough is `walkthrough-only`. Store any journal only in the learner's approved private location outside this catalog.
