# Exercise — zero to first agentic automation

**Estimated:** 90–120 min. **Prerequisites:** Git, disposable GitHub sandbox under learner control, `gh`, GitHub Actions, and suitable Copilot inference account/policy. The repo-bundled `agentic-workflows` skill is available after clone; the `gh-aw` CLI extension is needed only for CLI steps such as compiling or running a workflow. Copilot CLI/app is optional as coach. Never use a customer or production repo.

## 0. Discover and decide

- Ask: Which sandbox remote, which shell, what GitHub account, Actions/Copilot permissions and billing? Confirm repo has no secrets. Use `gh auth status`, `gh repo view --json nameWithOwner,isPrivate,url` inside the sandbox (read-only).
- Ask learner to predict: "What could a manually dispatched repo-status agent read? What should it write?" Prefer a single report; if writing an Issue, ask permission for exactly one issue.

## 1. Make a conventional baseline

- In a **new disposable** repository, copy `examples/sample-app/tasklabels.py`, `examples/sample-app/tests/` and its README content. Keep a `README.md` with this command: `python3 -m unittest discover -s tests -v` (adjust if using a subdirectory).
- Run the test suite locally; commit. Add `AGENTS.md` that states scope, build/test command, verification, no secrets, no merges/deployments and developer review requirements. Explain what is instruction versus executable policy.
- Add `.github/workflows/ci.yml` on PR and manual dispatch with `permissions: contents: read`, `actions/checkout` and Python setup, running `python3 -m unittest discover -s tests -v`; use a supported runner. Confirm the YAML/paths before committing. Use a PR (not a main-branch edit) to demonstrate a deliberately failing new test: expect spaces in labels to become hyphens, which the starter does not yet do. Observe red CI; implement the behavior, rerun and observe green. Restore a clean state. No automatic branch-rule edits; discuss what it takes to require checks.

## 2. Select the first agent

- The repo-bundled `agentic-workflows` skill can help design the workflow without a CLI install. Before a CLI step, check `gh --version`, `gh extension list` and the current [gh-aw quickstart](https://github.github.com/gh-aw/setup/quick-start/). If the extension is missing, explain the [official setup guide](https://github.com/github/gh-aw/blob/main/install.md) and ask before installing it in the chosen environment. For a cloud-agent run, install it in that runtime instead of requiring it on every learner machine.
- In the **sandbox repo only**, use the current official interactive starter: `gh aw add-wizard githubnext/agentics/repo-status`. Choose an available inference provider/auth route and a **manual first trigger**, not unreviewed broad schedules. If it proposes issue creation, verify it uses a dedicated safe-output path and explicitly approve the issue side effect. Compare generated markdown and `.lock.yml` before commit.
- The wizard may offer an upstream **agentic-workflows** skill. This catalog already includes repo-local authoring guidance; the upstream skill is optional and separate from the `gh-aw` extension. Review its [skills support reference](https://github.github.com/gh-aw/reference/custom-agent-for-aw/), referenced instructions, and proposed file changes before choosing to add it. See [optional setup guidance](../../../references/github-capabilities.md#optional-skills).
- Check minimum scoped permissions, which files and issue/PR metadata can be read, safe output/action writes, escalation requirements, cost/rate caps and who sees the generated report. Do not paste or log tokens. Ask: "What will happen if the agent produces an incorrect assertion?"
- If editing workflow frontmatter, run `gh aw compile` and inspect the diff. Generated lock files are not handwritten lab artifacts and should not be guessed.

## 3. Run and verify

- After explicit approval for this sandbox, trigger `gh aw run repo-status` (confirm the generated workflow name first). Inspect with `gh aw status`, `gh run list --limit 5`, `gh run view <run-id> --log` (avoid displaying secrets). Review Actions run/job conclusions, output artifact or issue and links. **Record observed identifiers**, do not invent them.
- If the workflow fails: capture the error category (permissions / inference / policy / runner / compiled workflow) and try at most one scoped correction before pausing.

## 4. Change one thing and reflect

- Modify one benign agent reporting instruction, predict the difference, recompile if needed, approve and run a second time. Compare exact outputs; note idempotency and duplicate issue behavior. Add an *evolution note* to the sandbox's PR/learning note: instruction before → after, intent, observed behavior, governance effect and rollback.

**Verified done:** learner can show CI failing then passing, a genuine agentic run and its bounded report/issue, and explain trigger → instructions → model/inference → permissions → safe output → verification → human decision. **Fallback:** present design + local CI evidence and status `walkthrough-only / blocked: missing gh-aw/inference`. Do not call this a successful agent run.
