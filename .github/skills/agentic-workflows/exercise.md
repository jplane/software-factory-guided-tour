# Exercise — use the bundled Agentic Workflows skill

**Outcome:** Get workflow-authoring guidance immediately after cloning, without installing `gh-aw`. CLI operations and workflow runs are optional and require a sandbox.

## 1. Try the skill without the CLI

- Ask a supported Copilot client to use the `agentic-workflows` skill to design a manually triggered, read-only repository-status report.
- Have it identify the data read, permissions, output, verification, human review point, and rollback. Keep this as a design exercise; do not edit or trigger a workflow.
- If the skill is unavailable in the client, open `.github/skills/agentic-workflows/SKILL.md` and use it as a manual checklist. Client skill discovery varies.

## 2. Choose whether to use the CLI

- To create or compile a real workflow, first select a disposable repository under learner control and confirm GitHub Actions, Copilot inference, permissions, and any costs.
- Check `gh aw version` in the environment where the command will run. If it is missing, explain the [official setup guide](https://github.com/github/gh-aw/blob/main/install.md) and ask before installing. The extension can be installed in a cloud-agent runtime; it need not be installed on every machine that clones this catalog.
- Do not run `gh aw init` just to obtain this skill; it is already in the repository. Review any initialization changes before applying them.

## 3. If an approved implementation proceeds

- Use the CLI to compile the workflow source and inspect generated files; never handwrite `.lock.yml`.
- Keep the first trigger manual and output read-only. Require separate approval before dispatching or enabling any external write.
- If CLI access, entitlement, or a suitable sandbox is unavailable, stop at the design and report it as **walkthrough-only**.

**Success evidence:** open the skill from the clone in a supported client, or use it as a manual checklist. A real compiled or executed workflow requires separate evidence; this exercise does not claim one.
