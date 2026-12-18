# Exercise — issue to draft PR

**Prerequisites:** the private copy and local container tooling from [sandbox setup](../../agents/learning-companion-setup.md), collaborator rights to create issues and branches/PRs, and optional Copilot CLI/app or coding agent.

## 1. Write a narrow issue

- Start `lab/bug` from the recorded baseline as in [sandbox setup](../../agents/learning-companion-setup.md). Ask the learner to author the issue: **"Restore the local lab probe"**. Acceptance: `/lab-probe` returns HTTP 200 and status `ok`, retaining the probe identity and revision. Exclusions: no auth, dependency, workflows, deployment or broad refactors.
- Have learner predict two tests and likely touched files. Require one human-scoped issue and explicit approval before `gh issue create`. Record its real number/link.

## 2. Choose delegation mode

- **Coding agent available:** Check policy, entitlement and repository agent setup. With learner approval, assign the narrow issue to the GitHub Copilot coding agent using the GitHub UI or current supported mechanism; tell it to produce a *draft* PR and cite the tests. Do not assume the assignment method or draft behavior without checking the UI and final PR state.
- **Copilot CLI available:** On a worker branch from `lab/bug`, ask Copilot: "Propose minimal changes for issue #N, state a test plan first; edit only `examples/sample-app/Program.cs` and focused tests; do not commit/push without asking." Inspect the diff and verify locally. With approval, push and create a draft PR targeting `lab/bug`, explicitly linking the issue. Verify `isDraft` and `baseRefName`; path-branch PRs do not automatically close issues.
- **No Copilot entitlement:** The learner may implement manually; label outcome **manual fallback** rather than agent delegation.

## 3. Verify and review

- Rebuild and test with the [sample commands](../../../examples/sample-app/README.md). Review `git diff --check`, `git diff --stat`, CI run and `gh pr view <number> --json isDraft,url,title,baseRefName`. Confirm changes match exclusions.
- Ask the learner to review status, response identity and revision and compare tests before/after. If an automated code review feature is available, treat it as advisory, not a replacement for required checks/CODEOWNERS.
- Keep the PR **draft** and human-owned. If code changes unexpectedly expanded scope, stop and re-scope; a failing test is not a reason to weaken requirements.

## Optional: compare an agentic report

- If the sandbox already has an approved GitHub Agentic Workflow, inspect its source, compiled lock, trigger and permissions. If it can safely read this PR's non-sensitive metadata, ask the learner to predict what a status report might miss; with approval, run it manually and compare its output with the actual diff and CI results. Do not have it modify the PR, approve, or merge.
- If no suitable workflow exists, discuss a read-only report or use the [first agentic automation exercise](../first-agentic-automation/exercise.md) separately. A report is advisory; it does not replace tests, required checks, or human review of generated changes.

**Verified done:** issue with criteria, actual draft PR linked to issue, visible relevant diff, tests/CI evidence and explicit human review next step. **Fallback:** local branch + test evidence with `partial`; no PR means not fully complete. Record chosen delegation path.
