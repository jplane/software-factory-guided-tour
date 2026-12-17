# Exercise - close the bug-fix loop

**Prerequisites:** the private copy and dev container from the [README](../../../README.md), GitHub Issues and Actions, and permissions to dispatch workflows and create issues/PRs. Check cost and policy first. Copilot coding agent and `gh-aw` are optional. No Azure or customer data is needed.

## 1. Prepare and observe

- Confirm the private remote, `gh auth status`, baseline SHA, human owner, cleanup and rollback. Create and push `lab/bug` from the recorded baseline as described in the README. Review the [app](../../../examples/sample-app/README.md), CI and pre-registered manual `.github/workflows/lab-bug-intake.yml`: it grants `issues: write` and may create an issue or comment. Its workflow file must remain on the default branch for manual dispatch.
- In the container, build and test: `dotnet build examples/sample-app/FactoryLab.csproj` then `python3 -m unittest discover -s examples/sample-app/tests -v`. Inspect the actual CI run. CI is a check, not an app signal.
- With approval for a disposable staging path **inside the container**, create a separate local clone of the copy, e.g. `git clone --no-hardlinks --no-checkout . /tmp/factory-lab-staging`, then `git -C /tmp/factory-lab-staging checkout --detach <baseline-sha>`. The path must not already exist. Verify `git -C /tmp/factory-lab-staging rev-parse HEAD` and `git -C /tmp/factory-lab-staging status --porcelain`. Never attribute uncommitted changes to a revision.
- In a terminal, `cd /tmp/factory-lab-staging`, build, then run `LAB_REVISION="$(git rev-parse HEAD)" dotnet run --no-build --project examples/sample-app/FactoryLab.csproj`. In another terminal in the same directory run `python3 examples/sample-app/probe.py`. Expect HTTP 503, `unavailable`, timestamp and revision; the app logs the request. Exit 1 means the known defect, 2 means invalid signal or connection failure. This is local staging, not hosted monitoring.

## 2. Turn the signal into owned work

- Explain and obtain approval for the exact `OWNER/REPO` and issue/comment side effect. Run `python3 examples/sample-app/probe.py --report OWNER/REPO --ref lab/bug`. Only the known 503 dispatches intake, sending the reported revision. A dispatch is not proof of success: inspect the actual Actions run and issue. Intake deduplicates open issues by a path-ref marker and serializes runs, but pending Actions runs can be replaced; it is not a durable queue.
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

- After the human-approved merge, stop the old server. With separate approval, check out the reviewed `lab/bug` merge SHA in the staging clone, verify clean state, build and start it using the same command. Repeat the probe **without** `--report`; compare the HTTP 200, `ok`, log and actual revision with the original signal. A person decides whether to close the issue; a path-branch PR does not auto-close it.
- Optionally practice a separately approved rollback to the original SHA and observe the 503, then restore the fix only with another approval. Stop the server; remove only the explicitly approved staging clone after inspecting it. Rollback is a drill, not the fix.
- Follow [add agentic automation](../../../references/agentic-extension.md) on the same issue. A report cannot approve release.

**Verified:** actual signal and revision, intake issue, red then green independent check, reviewed fix, repeated successful probe and reviewed agentic run. **Partial:** list missing evidence. **Walkthrough-only:** no claimed issues, runs or results. Keep private notes outside the repository.
