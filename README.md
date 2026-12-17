# GitHub Software Factories - A Guided Tour

An interactive, GitHub-first learning menu for field engineers exploring **agentic software delivery / software factories**. Open this repository with GitHub Copilot CLI or a Copilot-enabled editor/app, choose a lab (or describe your question), and let the Learning Companion guide—not silently complete—the work. **No fixed curriculum.**

> **Review package, v0.1 (2026-12-17).** This repository is designed for a new dedicated GitHub repository, but has not been published, provisioned, connected to a GitHub account, or run through hosted GitHub/Azure integration tests.

## Quick start (5 minutes)

- Clone this repository. Install Git, [GitHub CLI](https://cli.github.com/) and [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/get-started/using-github-copilot-cli), or open it in a Copilot-enabled app. Check access with `gh auth status` and `copilot --version` where available.
- From this repository's root, run `copilot`, then `/agent` and select **learning-companion**. In an app, select the repository agent or ask Copilot to read `.github/agents/learning-companion.agent.md` and the relevant `.github/skills/<lab>/SKILL.md`.
- Choose a lab: say **"Show me the labs"** or name a topic. Let the companion check your environment before setup.
- Do exercises in a **separate disposable sandbox repository**, not this catalog. Copy the `examples/sample-app/` starter when useful; see [sample README](examples/sample-app/README.md).
- Keep personal progress outside this shared catalog. Use the [progress template](learning/progress.template.md) and tell Copilot the private path you choose; don't commit progress, transcripts, secrets, customer data, or customer repository URLs here.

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
