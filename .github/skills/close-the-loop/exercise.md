# Exercise - close the bug-fix loop

**Prerequisites:** the private copy and local container tooling from [sandbox setup](../../agents/learning-companion-setup.md), host `gh`, GitHub Issues and Actions, and permissions to dispatch workflows and create issues/PRs. Check cost and policy first. Copilot coding agent and `gh-aw` are optional. No Azure or customer data is needed.

## 1. Prepare and observe

- Confirm the private remote, `gh auth status`, baseline SHA, human owner, cleanup and rollback. Create and push `lab/bug` from the recorded baseline as described in [sandbox setup](../../agents/learning-companion-setup.md). Review the [app](../../../examples/sample-app/README.md), CI and pre-registered manual `.github/workflows/lab-bug-intake.yml`: it grants `issues: write` and may create an issue or comment. Its workflow file must remain on the default branch for manual dispatch.
- Build and test using the [sample commands](../../../examples/sample-app/README.md). Inspect the actual CI run. CI is a check, not an app signal.
- With approval for a new disposable staging path on the **host**, create a separate local clone: `git clone --no-hardlinks --no-checkout . STAGING_PATH`, then `git -C STAGING_PATH checkout --detach BASELINE_SHA`, substituting the approved path and SHA. Verify `git -C STAGING_PATH rev-parse HEAD` and `git -C STAGING_PATH status --porcelain`. Never attribute uncommitted changes to a revision.
- From the staging clone, build `docker build -t factory-lab:staging .`. Start it as shown in the sample README, substituting `factory-lab:staging` and the verified baseline SHA. In another host terminal run `docker exec factory-lab-app python3 examples/sample-app/probe.py`. Expect HTTP 503, `unavailable`, timestamp and revision; the app logs the request. Exit 1 means the known defect, 2 means invalid signal or connection failure. This is local staging, not hosted monitoring.

## 2. Turn the signal into owned work

- A person verifies the probe's identity, 503, `unavailable` and full revision. Explain and obtain approval for the exact `OWNER/REPO` and issue/comment side effect. On the host, substitute that **observed** revision and run `gh workflow run lab-bug-intake.yml --repo OWNER/REPO --ref lab/bug -f revision=OBSERVED_FULL_SHA`. This explicit manual dispatch does not enforce the probe helper's 503 gate; do not dispatch for another response. If Python 3 is available on the host, `python3 examples/sample-app/probe.py --report OWNER/REPO --ref lab/bug` instead enforces that gate and dispatches automatically after the approved 503.
- A dispatch is not proof of success: inspect the actual Actions run and issue. Intake deduplicates open issues by a path-ref marker and serializes runs, but pending Actions runs can be replaced; it is not a durable queue.
- A person verifies the signal, checks for other duplicates, triages it, names an owner, and completes the [shared issue handoff](../../../references/issue-handoff.md). Stop if intake fails.

## 3. See the independent gate reject a first attempt

- From `lab/bug`, create a worker branch. Have the learner add a regression test to `LiveAppTests` in `examples/sample-app/tests/test_lab_loop.py`, independent of the worker implementation:

  ```python
  def test_probe_is_healthy(self):
      status, body = probe.probe(self.port)
      self.assertEqual(status, 200)
      self.assertEqual(body["status"], "ok")
      self.assertEqual(body["probe"], "factory-lab")
      self.assertEqual(body["revision"], REVISION)
  ```

- With approval, push this intentionally incomplete **test-only first draft** and create a draft PR **targeting `lab/bug`**, explicitly linked to the issue. Verify effective rules and reviews for that base. Observe the actual catalog CI reject the 503 for the intended reason; do not imply an agent independently made a mistake. Stop if the check does not fail as expected.
- Ask a worker to correct the app and its request log without weakening the regression. Run the build and tests and inspect the new CI and diff. A person reviews, checks acceptance criteria and decides whether to merge into `lab/bug`. Manual implementation is a labeled fallback if agent access is unavailable.

## 4. Re-probe after a human decision

- After the human-approved merge, stop the old container. With separate approval, fetch the reviewed `lab/bug` merge SHA into the staging clone from the approved sandbox remote, check it out, and verify clean state and SHA. Rebuild `factory-lab:staging` from that checkout and start it with the new SHA. Repeat `docker exec factory-lab-app python3 examples/sample-app/probe.py`; compare the HTTP 200, `ok`, log and revision with the original signal. A person decides whether to close the issue; a path-branch PR does not auto-close it.
- Optionally practice a separately approved rollback to the original SHA and observe the 503, then restore the fix only with another approval. Stop the server; remove only the explicitly approved staging clone after inspecting it. Rollback is a drill, not the fix.
- Follow [add agentic automation](../../../references/agentic-extension.md) on the same issue. A report cannot approve release.

**Verified:** actual signal and revision, intake issue, red then green independent check, reviewed fix, repeated successful probe and reviewed agentic run. **Partial:** list missing evidence. **Walkthrough-only:** no claimed issues, runs or results. Keep private notes outside the repository.
