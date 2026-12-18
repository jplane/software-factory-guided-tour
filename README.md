# GitHub Software Factories - A Guided Tour

Learn how people and agents hand work between security, modernization and operations through shared issues, independent checks and human decisions.

## Choose a path

All three paths use the same bundled ASP.NET Core app, with no Azure deployment required:

1. **[Close the bug-fix loop](.github/skills/close-the-loop/exercise.md)** (recommended): turn a local signal into an issue, fix it and verify the outcome.
2. **[Close the security-remediation loop](.github/skills/ghas-remediation/exercise.md)**: introduce an approved, controlled flaw, then find and remediate it.
3. **[Close the .NET modernization loop](.github/skills/dotnet-modernization/exercise.md)**: upgrade the app from .NET 8 to .NET 10 and compare its behavior.

Each path ends with an optional agentic-workflow extension.

## Prerequisites

- A GitHub Copilot app, CLI or editor, plus Git and an authenticated GitHub CLI.
- A Linux container engine such as Docker or Podman; examples use Docker-compatible commands.
- A GitHub account with permission to create a private sandbox and use Issues and Actions. Some paths require additional features or may incur costs.

Host .NET and Python installations are not required. Podman support has not yet been verified.

## Get started

Open a local checkout of this catalog in your preferred Copilot app, CLI or editor. Select **learning-companion** if your surface supports custom agents, or ask Copilot to follow [.github/agents/learning-companion.agent.md](.github/agents/learning-companion.agent.md). For [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/get-started/using-github-copilot-cli), start `copilot` and select the agent with `/agent`.

Try: **“Help me set up the bug-fix loop in a private sandbox.”**

The Companion will guide you through creating an independent private copy, building the app container locally and choosing a path. You make the decisions and approve changes. Use synthetic data only. The .NET 8 baseline is unsupported and for disposable learning, not production.

If agent discovery is unavailable, follow the [sandbox setup guide](.github/agents/learning-companion-setup.md) and chosen exercise manually. See [validation and limitations](VALIDATION.md) for what has been verified.
