# Exercise — .NET modernization

**Estimated:** 90 min. **Prerequisites:** compatible .NET SDK and build machine, disposable app, regression tests. Optional GitHub Copilot Upgrade/Modernization agent (availability and policy vary); Azure resources not needed for this lab.

## 1. Select target and baseline

- Ask: Windows/.NET Framework or cross-platform .NET? What framework version, package dependencies, build commands and tests? Run `dotnet --info`, `dotnet --list-sdks`, `dotnet --list-runtimes`. Do not edit project settings yet.
- **Preferred**: a small, intentionally older but supported-for-your-tools app under learner control, e.g. a safe public sample from [Microsoft .NET migration samples](https://github.com/Azure-Samples/dotnet-migration-copilot-samples). Verify its project requirements before choosing; do not claim this package includes a legacy .NET binary.
- If no suitable older sample, with approval create a fresh throwaway unit-testable console app using the local SDK: `dotnet new console -n MigrationLab` and `dotnet new xunit -n MigrationLab.Tests` only if templates and package restore are available. This is a **modernization planning practice**, not a legacy upgrade; avoid faking migration work.
- Capture `dotnet build` and `dotnet test` outputs, current target frameworks and behavioral cases. Agree on a supported target (prefer a currently supported LTS for real upgrades, after checking compatibility).

## 2. Assess before editing

- If supported, launch [GitHub Copilot Upgrade](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/overview) or [GitHub Copilot modernization for .NET](https://learn.microsoft.com/en-us/dotnet/azure/migration/appmod/overview) in available IDE/CLI; follow current setup and open its generated assessment/plan rather than inventing commands. For Azure migration cases, assess hosting, configuration and services separately.
- Otherwise manually inventory TFMs, NuGet libraries, obsolete APIs, data/identity flows, platform-specific dependencies, test coverage and rollback. Record **compatibility blockers and unknowns** before changes.
- Ask learner to choose one limited modification and predict which regression might surface. Require a branch and explicit approval before changing dependencies/TFMs.

## 3. Perform one bounded upgrade

- Work on a dedicated sandbox branch; use modernization agent's assessment/planning/execution stages only with learner approval. If using manual/Copilot-assisted coding, change one project, library or test seam at a time. Do not indiscriminately replace frameworks, credentials or deployment pipelines.
- Run `dotnet restore`, `dotnet build`, `dotnet test` in the chosen project/solution, and any relevant behavioral smoke test. Compare app behavior to baseline. When tests aren't present, write a minimal reproducible behavioral check and label residual risk.
- Review `git diff --check`, package dependency changes, generated plans and any security issues. Propose a PR for human review; **do not merge or deploy**.

## 4. Record the comparison

- Capture old→proposed target, actual changed files, pass/fail tests, unsupported APIs, data/identity risks, whether CI passed and what remains for ongoing stay-green updates. Sketch which tool assessed, which changed, which verified, and what would require Azure-specific work.

**Verified done:** recorded baseline + assessment + one real code/config change, passing build/test and behavior evidence on target (or a precise failure with `partial`). **Fallback:** read-only assessment only; mark `walkthrough-only / blocked` if no .NET SDK or usable project.
