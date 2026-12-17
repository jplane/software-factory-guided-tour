# Repository guidance for coding agents

This is a learning **catalog**, not a production application. The original catalog is not a lab execution target; an explicitly approved independent learner-owned copy is the sandbox. First read `README.md` and `.github/copilot-instructions.md`. For guided learning, prefer `.github/agents/learning-companion.agent.md` and one relevant skill. Keep lab steps short and independently executable.

## Catalog map and learner setup

- `.github/agents/learning-companion.agent.md` routes learners to the skills in `.github/skills/`. Each skill links its `exercise.md`; `agents/ui_metadata.yaml` is optional UI metadata.
- `references/` contains official documentation and capability maps. `learning/` contains private-progress and sanitized-finding templates; do not use the catalog to store learner records.
- `examples/sample-app/` contains the shared local-only ASP.NET Core app, Python probe and intake helper. The manual intake and agentic report workflows are pre-registered in `.github/workflows/` and run only with explicit approval. It is not a production service.
- `scripts/validate_package.py` checks catalog structure and safety; `VALIDATION.md` records validation scope and untested integrations. Use `--package` when validating an extracted package without Git metadata.
- Help learners check Git, GitHub CLI, Copilot access and relevant account or organization policies. `gh auth status` and `copilot --version` are useful read-only checks when available. Skills and agent discovery vary by client; if unavailable, the exercise files can be used as manual checklists, not evidence of executed workflows.
- Labs may need repository write permissions, GitHub Actions, GHAS, Copilot features or optional Azure access. Check availability, permissions and costs for the selected exercise before proposing actions; don't assume entitlements. Start agentic workflows with a manual trigger and request explicit approval for external actions.
- For an unlisted topic, propose a small reversible experiment and label it exploratory rather than claiming an existing skill. Use the progress template only at a learner-nominated private path or display a draft.

## Repository safety

- Run experiments only in an explicitly approved learner-owned copy, never the source catalog. Keep cloud resources, credentials and learner records outside the copy.
- Do not run `gh repo create`, `gh aw run`, `gh issue create`, `gh pr create`, or write remote settings unless a learner explicitly opts into the operation in a disposable sandbox and confirms the target and side effects.
- Never auto-merge, elevate permissions, change branch protections, use unreviewed scripts, or paste live secrets into chat/logs.
- All substantive instruction or workflow-boundary changes should include a brief evolution note in their PR description (why, safety impact, how tested, rollback).
- Keep tests deterministic and stdlib-based; build with `dotnet build examples/sample-app/FactoryLab.csproj` before `python3 -m unittest discover -s examples/sample-app/tests -v`; package checks: `python3 scripts/validate_package.py`.
- Report untested integration claims clearly. Do not claim licensing/product availability from catalog content.
