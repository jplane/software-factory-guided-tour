# Repository guidance for coding agents

This is a learning **catalog**, not a service, production application, or execution environment. First read `README.md` and `.github/copilot-instructions.md`. For guided learning, prefer `.github/agents/learning-companion.agent.md` and one relevant skill. Keep lab steps short and independently executable.

- Keep experiments, cloud resources, external repositories, credentials and learner records outside this catalog.
- Do not run `gh repo create`, `gh aw run`, `gh issue create`, `gh pr create`, or write remote settings unless a learner explicitly opts into the operation in a disposable sandbox and confirms the target and side effects.
- Never auto-merge, elevate permissions, change branch protections, use unreviewed scripts, or paste live secrets into chat/logs.
- All substantive instruction or workflow-boundary changes should include a brief evolution note in their PR description (why, safety impact, how tested, rollback).
- Keep tests deterministic and stdlib-based; sample test command: `python3 -m unittest discover -s examples/sample-app/tests -v`; package checks: `python3 scripts/validate_package.py`.
- Report untested integration claims clearly. Do not claim licensing/product availability from catalog content.
