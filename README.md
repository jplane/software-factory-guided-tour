# GitHub Software Factories - A Guided Tour

This is an **AI-assisted guided tour** for field engineers exploring how GitHub and AI can help teams build and maintain software. Choose a topic and work through it with a Learning Companion that coaches you, rather than doing everything for you. There's no fixed curriculum.

## How it works

- Clone this repository and open it in a Copilot-enabled app or editor. To use [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/get-started/using-github-copilot-cli), run `copilot` from the repository root, then `/agent` and select **learning-companion**.
- Ask **"Show me the labs"** or describe what you want to learn. The companion will explain each step, help you try it, and check what actually happened.
- Work in a **separate disposable sandbox**, not this guide. The companion will help you check access and ask before making changes. Keep personal notes and sensitive information outside this repository.
- With your permission, the companion can keep a private journal of your progress in a location you choose outside this repository. Point your AI to it anytime to revisit what you've learned or decide what to explore next.

If your client can't select the agent, ask Copilot to read `.github/agents/learning-companion.agent.md` and the relevant skill in `.github/skills/`. You can also use the linked exercises as manual checklists.

The repository includes an [Agentic Workflows skill](.github/skills/agentic-workflows/SKILL.md) for clone-and-go design and review guidance; no local `gh-aw` CLI is needed to use it. The CLI is needed only for CLI operations such as initializing, compiling, or running workflows. See the [optional setup guidance](references/github-capabilities.md#optional-skills) for CLI, MCP, and CodeQL details.

## What you'll learn

- [Your first agentic automation](.github/skills/first-agentic-automation/exercise.md): use GitHub Agentic Workflows to build a bounded repository-status report alongside conventional CI.
- [Authoring Agentic Workflows](.github/skills/agentic-workflows/exercise.md): use the bundled skill immediately, then decide whether a sandbox and optional CLI are needed.
- [From issue to draft PR](.github/skills/issue-to-draft-pr/exercise.md): delegate a small change, test it, and review the result.
- [Security remediation](.github/skills/ghas-remediation/exercise.md): investigate a sandbox alert, make a fix, and verify it.
- [.NET modernization](.github/skills/dotnet-modernization/exercise.md): assess a disposable app, plan an upgrade, and check for regressions.
- [Workflow observability](.github/skills/workflow-observability/exercise.md): understand workflow runs, failures, and optional telemetry.
- [Close the loop](.github/skills/close-the-loop/exercise.md): build on the draft-PR and workflow-observability paths to connect a sandbox release, application signal, follow-up issue, and verified fix.

Pick any topic or ask about something else. Some exercises require specific permissions, product access, or optional cloud services; the companion will help you check before you begin. See [validation and limitations](VALIDATION.md) for what has and hasn't been tested.
