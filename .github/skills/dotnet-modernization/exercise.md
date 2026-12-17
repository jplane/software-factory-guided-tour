# Exercise - close the .NET modernization loop

**Prerequisites:** the private copy and dev container from the [README](../../../README.md), Issues and PR access. The shared sample is a small cross-platform ASP.NET Core app, not .NET Framework. No Azure or separate deployment is required. Optional Copilot modernization tools vary by policy.

## 1. Observe and assess

- Confirm the private remote and create `lab/modernization` from the recorded baseline SHA; push only with approval. Check `dotnet --list-sdks`, `dotnet --list-runtimes`, and `dotnet --version` from the repository root. Both 8 and 10 SDKs and ASP.NET Core runtimes should be available; `global.json` selects 8. The .NET 8 baseline is out of support and only for this disposable exercise.
- Read `global.json`, `examples/sample-app/FactoryLab.csproj` and `Program.cs`. Run `dotnet build examples/sample-app/FactoryLab.csproj` then `python3 -m unittest discover -s examples/sample-app/tests -v`. Start the clean committed baseline as in the [sample README](../../../examples/sample-app/README.md); record the runtime in its startup log, greeting response and synthetic 503 probe with revision. Stop the app. The 503 is an existing lab defect, not an upgrade regression.
- Inventory the target framework, dependencies, APIs, hosting, compatibility unknowns and rollback. Upgrading .NET is not the same as migrating hosting, identity or data to Azure. If an applicable Copilot Upgrade or Modernization tool is available, review its current setup and assessment before using it; otherwise assess manually.
- A person checks duplicates, names an owner and records the baseline, scope, acceptance criteria, independent behavior checks and feedback destination in the [shared issue handoff](../../../references/issue-handoff.md). Create the issue only with explicit approval.

## 2. Upgrade and compare

- Create a worker branch from `lab/modernization`. With explicit approval, change `global.json`'s SDK version to `10.0.100` (keeping the feature-band roll-forward), and change the project's `TargetFramework` from `net8.0` to `net10.0`. Review any tool-proposed changes rather than blanket retargeting.
- From the repository root, confirm `dotnet --version` now selects SDK 10. Build and run the same Python tests; run the app again and compare the startup runtime, greeting and probe with baseline. Record the actual target and behavior; a successful build alone is insufficient. Report changed dependencies, unsupported APIs and remaining risks.
- With approval, push the worker branch and open a PR targeting `lab/modernization`, explicitly linked to the issue. Inspect effective base-branch checks/review rules, actual CI and diff. A person decides whether to merge and close the issue; do not deploy automatically. Restore the original two files to roll back after approval.

## 3. Feed back and extend

- The human owner reports the observed comparison and remaining risk to the assessment. Follow [add agentic automation](../../../references/agentic-extension.md) with the synthetic issue; compare its report with actual evidence.

**Verified:** observed .NET 8 baseline and .NET 10 runtime, assessment, owned issue, reviewed change, passing tests and behavioral comparison, feedback and an agentic run. **Partial:** specify missing evidence. **Walkthrough-only:** no claim of an executed upgrade.
