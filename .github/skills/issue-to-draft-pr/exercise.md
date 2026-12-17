# Exercise — issue to draft PR

**Estimated:** 60 min. **Prerequisites:** disposable GitHub repo and collaborator rights to create issues, branches/PRs; test command; Copilot CLI/app or Copilot coding agent if enabled. Optional: reuse sample app from `examples/sample-app/`.

## 1. Write a narrow issue

- Ask the learner to author the issue: **"Normalize whitespace in task labels"**. Acceptance criteria: `normalize_label("My First Task") == "my-first-task"`; preserve 32-character cap, strip unsafe punctuation, and retain existing state validation. Exclusions: no auth, dependency, workflows, deployment or broad refactors.
- Have learner predict two tests and likely touched files. Require one human-scoped issue and explicit approval before `gh issue create`. Record its real number/link.

## 2. Choose delegation mode

- **Coding agent available:** Check policy, entitlement and repository agent setup. With learner approval, assign the narrow issue to the GitHub Copilot coding agent using the GitHub UI or current supported mechanism; tell it to produce a *draft* PR and cite the tests. Do not assume the assignment method or draft behavior without checking the UI and final PR state.
- **Copilot CLI available:** On a fresh `lab/normalize-label` branch, ask Copilot: "Propose minimal changes for issue #N, state a test plan first; edit only `examples/sample-app/tasklabels.py` and focused tests; do not commit/push without asking." Inspect the diff and locally verify. With approval, commit/push and create a draft PR using `gh pr create --draft --title "Normalize task label spaces" --body "Closes #N ..."`. Verify `isDraft` in the PR; never rely on wording alone.
- **No Copilot entitlement:** The learner may implement manually; label outcome **manual fallback** rather than agent delegation.

## 3. Verify and review

- Run `python3 -m unittest discover -s examples/sample-app/tests -v` in the learner-owned copy or the relevant project's test suite. Review `git diff --check`, `git diff --stat`, CI run and `gh pr view <number> --json isDraft,url,title`. Confirm changed files match exclusions and that no secrets or unrelated dependency churn appear.
- Ask learner to review for edge cases (multiple spaces, punctuation, length semantics) and compare tests before/after. If an automated code review feature is available, treat it as advisory, not an approval or replacement for required checks/CODEOWNERS.
- Keep the PR **draft** and human-owned. If code changes unexpectedly expanded scope, stop and re-scope; a failing test is not a reason to weaken requirements.

## Optional: compare an agentic report

- If the sandbox already has an approved GitHub Agentic Workflow, inspect its source, compiled lock, trigger and permissions. If it can safely read this PR's non-sensitive metadata, ask the learner to predict what a status report might miss; with approval, run it manually and compare its output with the actual diff and CI results. Do not have it modify the PR, approve, or merge.
- If no suitable workflow exists, discuss a read-only report or use the [first agentic automation exercise](../first-agentic-automation/exercise.md) separately. A report is advisory; it does not replace tests, required checks, or human review of generated changes.

**Verified done:** issue with criteria, actual draft PR linked to issue, visible relevant diff, tests/CI evidence and explicit human review next step. **Fallback:** local branch + test evidence with `partial`; no PR means not fully complete. Record chosen delegation path.
