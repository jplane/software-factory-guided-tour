# FDE Learning Companion

An interactive, GitHub-first learning menu for field engineers exploring **agentic software delivery / software factories**. Open this repository with GitHub Copilot CLI or a Copilot-enabled editor/app, choose a lab (or describe your question), and let the Learning Companion guide—not silently complete—the work. **No fixed curriculum.**

> **Review package, v0.1 (2026-12-17).** This repository is designed for a new dedicated GitHub repository, but has not been published, provisioned, connected to a GitHub account, or run through hosted GitHub/Azure integration tests.

## Quick start (5 minutes)

1. Extract or clone this repository. Install Git, [GitHub CLI](https://cli.github.com/), and [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/get-started/using-github-copilot-cli), or open the folder in a supported Copilot-enabled app/editor. Ensure your account and organization allow these features. Run `gh auth status` and `copilot --version` where available.
2. From the **root of this repository**, run `copilot`, then `/agent` and select **learning-companion**. Alternatively try `copilot --agent=learning-companion --prompt "Help me choose an FDE lab"`. In a Copilot app/editor, open this folder and select the repository custom agent if your client supports it; if not, ask Copilot to read `.github/agents/learning-companion.agent.md` and the desired `.github/skills/<lab>/SKILL.md` explicitly. App support varies by client/version/policy; check your client's agent picker.
3. Say: **"Help me get from zero to my first agentic automation"**, **"Show me the labs"**, or **"I want to explore detection-to-remediation for security alerts"**. Let the companion check your environment before running any setup command.
4. Use a **separate disposable sandbox repository** for exercises. Keep this learning catalog clean. The `examples/sample-app/` directory is a small Python starter that you can copy into the sandbox; see [sample README](examples/sample-app/README.md).
5. Store your personal progress **outside this shared catalog**, e.g. `../fde-learning-private/progress.md` using [progress template](learning/progress.template.md). Use a private path and explicitly tell Copilot where to write. Don't commit progress, transcripts, secrets, customer data, or customer repository URLs to the shared catalog.

If you do not have Copilot CLI/app access, the lab `exercise.md` files are usable as manual checklists. A manual walkthrough is **not** an executed agentic workflow.

## Choose an exercise

| Lab | Do a thing → learn a thing | Time (estimate) | Output |
| --- | --- | --- | --- |
| [Zero to first automation](.github/skills/first-agentic-automation/exercise.md) | Run a bounded repo status agent through gh-aw → triggers, permissions, safe output | 90–120 min | Verified run + report/issue |
| [Issue to draft PR](.github/skills/issue-to-draft-pr/exercise.md) | Delegate one bounded issue → acceptance criteria, scope, review gates | 60 min | Draft PR + tests + human review |
| [GHAS remediation](.github/skills/ghas-remediation/exercise.md) | Triage and repair a sandbox alert → scanning, Autofix, re-scan | 60 min | Alert → change → verification evidence |
| [.NET modernization](.github/skills/dotnet-modernization/exercise.md) | Assess and upgrade a disposable .NET app → assessment, change, regression | 90 min | Assessment + branch diff + tests |
| [Workflow observability](.github/skills/workflow-observability/exercise.md) | Analyze an Actions run, optionally emit OTLP → signals, latency, cost, failure | 60 min | Timeline + failure/metric note |

Every skill includes a `SKILL.md` for routing/coaching and `exercise.md` for concrete steps. Ask the companion an unlisted topic: it will propose a small, safe experiment, label it *unlisted*, and capture learning without pretending a new skill exists.

## Repo map

- `.github/agents/learning-companion.agent.md` — conversational instructor and exercise router.
- `.github/skills/<topic>/SKILL.md` and `exercise.md` — guided experiences; skill metadata in `agents/ui_metadata.yaml` is optional UI metadata, not a runtime dependency.
- `.github/copilot-instructions.md` and `AGENTS.md` — shared behavior and repository handling rules.
- `references/` — concise software factory, GitHub, security, modernization, and observability maps with official links.
- `learning/` — personal progress and sanitized finding templates (templates only; no shared learner tracking).
- `examples/sample-app/` — Python stdlib application + tests, deliberately **not** a GitHub workflow or production service.
- `scripts/validate_package.py` — offline structural and safety checks; `VALIDATION.md` — review evidence and limitations.

## What happens in a lab

**Discover → Explain → Do → Verify → Reflect → Remember → Extend.** The guide should pause for a prediction or decision, propose one step at a time, ask before material writes, and distinguish observed evidence from planned steps. A lab is complete only after the learner supplies or the guide observes the specific verification criteria. Learning notes are local unless the learner explicitly chooses to contribute a sanitized finding by PR.

## GitHub / Azure access

Some tasks require repository write access, Actions availability, Copilot agent access, security licensing or Azure resources. Check before enabling services or spending usage. Do not create cloud resources, deploy, publish, approve, merge or enable auto-merge as part of this catalog. The beginner automation creates a **sandbox-only** report or issue via the official gh-aw wizard; this package includes no live scheduled agent or secrets.

**Boundary:** code/test validation in this package is local. Hosted Actions, gh-aw, Copilot agent discovery, GHAS licensing, Autofix, modernization agents, and Azure telemetry must be tried interactively in the learner's environment. Refer to [VALIDATION.md](VALIDATION.md).

## Contribution model

Learning is private by default. For improvements, open a PR with sanitized reproduction, tested commands, evidence and environment/entitlement notes following [CONTRIBUTING.md](CONTRIBUTING.md). Version the guide, not personal activity.
