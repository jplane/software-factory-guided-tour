# Package validation and readiness

**Snapshot:** v0.1, 2026-12-17 — local review package intended for a *new dedicated* GitHub repository, not yet published.

## What can be checked without GitHub/Azure access

From repo root:

```sh
python3 scripts/validate_package.py
python3 -m unittest discover -s examples/sample-app/tests -v
```

The first command checks 7 exact skill names/frontmatters, exercise files, metadata, routing from the custom agent, expected references/templates, local Markdown links, no packaged compiled agentic workflow or `.env` file, and the sample's presence. Use `python3 scripts/validate_package.py --package` for an extracted package, where `.git` metadata must be absent. The second runs Python stdlib app unit tests. The workflow `.github/workflows/catalog-ci.yml` runs the same source-checking command upon publication; **it has not been run on GitHub** at review time.

## Manual content review targets

| Target | Expected evidence | Verification scope |
| --- | --- | --- |
| Repository agent | `.github/agents/learning-companion.agent.md` routes all 7 skills and an unlisted-topic fallback | Structural only; interactive agent routing requires a supported Copilot client |
| Seven skills | YAML `name`, lowercase `description`; each `SKILL.md` links concrete `exercise.md` | Local frontmatter/link checks; actual auto-selection requires a supported Copilot client |
| Onboarding | First lab: sandbox, tests, `AGENTS.md`, CI, optional gh-aw CLI setup, wizard, inspect execution, change one instruction | Written command paths reviewed against official gh-aw quickstart; **no local CLI install or live gh-aw execution** |
| Review/permissions | No live write workflow, merge, deployment, default automation tokens or credential samples in package | Static review; GitHub rules/entitlements not inspected |
| Licensing/availability | GHAS/Autofix, modernization and OTLP include access checks and walkthrough fallbacks | Product docs consulted; no live entitlement checks |
| Learning record | Local/private progress and sanitized shareable findings templates | Files included; no automatic remote upload or user telemetry |
| Sample app | Python stdlib unit test suite and deliberately bounded non-security feature issue | Local runnable tests; live branch/PR checks require GitHub |

## Still requiring an FDE-operated sandbox test

1. In an authenticated supported Copilot CLI/app, confirm `learning-companion` appears and routes each request to one matching skill.
2. In a disposable GitHub sandbox, run `gh aw add-wizard ...`, inspect generated source and compiled lock, trigger and verify the repo-status workflow and output.
3. Confirm coding-agent delegation/draft PR behavior for the learner's tenant and org policy.
4. Enable/test actual GHAS scanning/Autofix only where licensed and approved. Confirm alerts, tests and re-scan independently.
5. Run .NET assessment and upgrade in a supported SDK/client and validate runtime behavior.
6. Query live GitHub Actions run logs and, if approved, prove OTLP ingestion into a supported backend.
7. In an approved disposable staging environment, exercise the close-the-loop path through deployment, app signal, follow-up fix and rollback; no hosted integration is claimed here.

A local PASS does **not** mean GitHub-hosted integration passed, that a security vulnerability was fixed, or that a modernized app was successfully upgraded.

## Provenance / design choices

The design distills shared December software-factory conversations into practical controls: deterministic CI before autonomy, safe agent output, explicit human approval, evidence over self-reporting, and a short change/evolution diary. The attached security flow is represented conceptually in `references/security-landscape.md` and the GHAS exercise. The repository does not embed internal chat transcripts, private names or source-repository links.

Documentation anchors: [GitHub custom agent configuration](https://docs.github.com/copilot/reference/custom-agents-configuration), [Copilot CLI skills](https://docs.github.com/copilot/how-tos/copilot-cli/customize-copilot/create-skills), [gh-aw quickstart](https://github.github.com/gh-aw/setup/quick-start/), [GitHub code scanning Autofix](https://docs.github.com/en/code-security/concepts/code-scanning/autofix-for-code-scanning), [GitHub Copilot Upgrade](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/overview), [gh-aw OTLP](https://github.github.com/gh-aw/reference/open-telemetry/).
