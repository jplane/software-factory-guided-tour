# Validation and readiness

## Evidence levels

| Area | Evidence | What it does not establish |
| --- | --- | --- |
| Catalog CI | [Run 50147175904](https://github.com/jplane/software-factory-guided-tour/actions/runs/50147175904) passed on `main` at `96e7685e7589c70278c6d421e4223a5ab3e300eb` on 2026-12-17. | It predates the three-path and local-intake changes; it does not verify the current revision or any hosted lab. |
| Supported-client routing | Seven internal skill routes are structurally checked; the learner-facing menu has three paths. | Actual discovery and coaching in a supported client remain unverified. |
| Local bug loop | The starter, probe, issue-intake example and stdlib tests are included. | A complete learner-operated GitHub intake, reviewed PR, local release, repeated probe and rollback have not yet been recorded. |
| Security / modernization | Exercises and synthetic handoffs are documented. | No live security remediation, rescan, .NET upgrade or runtime-risk reduction is claimed. |
| Agentic extension | Each path links to bounded authoring and review guidance. | No compiled workflow, inference run or safe output is claimed without an observed run. |

## Local checks

```sh
python3 scripts/validate_package.py
python3 -m unittest discover -s examples/sample-app/tests -v
```

The package checker validates skill metadata, agent routes, required files and local Markdown links and rejects `.env` files. In `--package` mode it also rejects Git metadata and packaged compiled agentic locks. Source-mode validation permits compiled locks so a learner's approved agentic workflow does not break their own CI. These checks do not validate GitHub permissions, Actions semantics, live integrations or product entitlements.

## Evidence still needed

In an explicitly approved independent learner-owned copy, capture a **sanitized** record of the actual issue, intake run, red and green independent checks, reviewed PR commit, local staging revisions, before-and-after probe and, if performed, rollback. Identify human actions and simulated or blocked steps. Do not publish private URLs, customer data or learner records; publish a sanitized record only with permission.

Separately verify supported-client routing, approved `gh-aw` authoring and execution, any GHAS scan/Autofix entitlement, any .NET upgrade and behavior comparison, and optional telemetry export where those are available. Missing evidence is `partial` or `walkthrough-only`, not a pass.
