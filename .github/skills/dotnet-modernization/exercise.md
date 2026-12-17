# Exercise - close the .NET modernization loop

**Estimated:** 90-150 min. **Prerequisites:** the approved learner-owned GitHub copy from the [README](../../../README.md), GitHub Issues, compatible .NET SDK and build machine, disposable app and regression tests. Optional GitHub Copilot Upgrade/Modernization agent and agentic workflow access vary by policy; Azure is not needed.

## 1. Select target and baseline

- Ask: Windows/.NET Framework or cross-platform .NET? What framework version, package dependencies, build commands and tests? Run `dotnet --info`, `dotnet --list-sdks`, `dotnet --list-runtimes`. Do not edit project settings yet.
- Choose a small, intentionally older app supported by your tools. Use a disposable copy under learner control; verify the sample's license and project requirements before choosing. This catalog does not include a legacy .NET binary.
- **Suggested open-source targets:**
  - [BookCatalog](https://github.com/microsoft/dotnet-modernization-for-beginners/tree/main/shared-legacy-app) (MIT): .NET Framework 4.8, ASP.NET MVC 5 and EF6; a focused starting point with a companion course. Requires Windows, Visual Studio web tools, IIS Express and SQL Server LocalDB. Its sample database can be replaced after model changes; use disposable data only.
  - [eShopModernizing](https://github.com/dotnet-architecture/eShopModernizing) (MIT, archived): choose a legacy MVC, Web Forms, or WinForms/WCF application for a broader compatibility assessment. Windows and legacy .NET Framework tooling are needed; some documented container tooling and SDKs are outdated. Review requirements before using them.
  - [Modernize monolith workshop](https://github.com/Azure-Samples/modernize-monolith-workshop) (MIT, archived): choose the [legacy web app](https://github.com/Azure-Samples/modernize-monolith-workshop/tree/main/2-upgrade-dotnet/2-upgrade-with-ghcp-modernization-app/StartSample) or [WinForms sample](https://github.com/Azure-Samples/modernize-monolith-workshop/tree/main/9-migrate-winforms/StartSample). Windows tooling is needed for the legacy projects. The full workshop includes Azure deployment; this lab does not require it.
  - [Unicorn Shop](https://github.com/aws-samples/net-modernization/tree/master/MonolithicApplication) (MIT-0): a legacy monolith for assessing a strangler-fig migration. The surrounding workshop uses AWS resources; review its dependencies and do not provision resources without separate approval.
- These are starting points, not verified runs: check the chosen app's current build and test prerequisites and establish a baseline before changing it. Review external scripts before running them; cloud deployment and associated costs require separate approval.
- If no suitable older sample, with approval create a fresh throwaway unit-testable console app using the local SDK: `dotnet new console -n MigrationLab` and `dotnet new xunit -n MigrationLab.Tests` only if templates and package restore are available. This is a **modernization planning practice**, not a legacy upgrade; avoid faking migration work.
- Capture `dotnet build` and `dotnet test` outputs, current target frameworks and behavioral cases. Agree on a supported target (prefer a currently supported LTS for real upgrades, after checking compatibility).

## 2. Assess before editing

- If supported, launch [GitHub Copilot Upgrade](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/overview) or [GitHub Copilot modernization for .NET](https://learn.microsoft.com/en-us/dotnet/azure/migration/appmod/overview) in available IDE/CLI; follow current setup and open its generated assessment/plan rather than inventing commands. For Azure migration cases, assess hosting, configuration and services separately.
- Otherwise manually inventory TFMs, NuGet libraries, obsolete APIs, data/identity flows, platform-specific dependencies, test coverage and rollback. Record **compatibility blockers and unknowns** before changes.
- Ask learner to choose one limited modification and predict which regression might surface. Require a branch and explicit approval before changing dependencies/TFMs.
- A human checks for duplicate issues and records the assessment, evidence, owner, scope, acceptance criteria, independent check, decision maker and feedback destination using the [shared handoff](../../../references/issue-handoff.md). With explicit approval, create the issue in the learner-owned copy. Ensure the chosen sample and license permit copying it into that repository; otherwise stop or keep the exercise a walkthrough.

## 3. Perform one bounded upgrade

- Work on a dedicated sandbox branch; use modernization agent's assessment/planning/execution stages only with learner approval. If using manual/Copilot-assisted coding, change one project, library or test seam at a time. Do not indiscriminately replace frameworks, credentials or deployment pipelines.
- Run `dotnet restore`, `dotnet build`, `dotnet test` in the chosen project/solution, and any relevant behavioral smoke test. Compare app behavior to baseline. When tests aren't present, write a minimal reproducible behavioral check and label residual risk.
- Review `git diff --check`, package dependency changes, generated plans and any security issues. Propose a PR for human review; **do not merge or deploy**.

## 4. Record the comparison

- Capture old→proposed target, actual changed files, pass/fail tests, unsupported APIs, data/identity risks, whether CI passed and what remains for ongoing stay-green updates. Sketch which tool assessed, which changed, which verified, and what would require Azure-specific work.
- Have the human owner review the change and report results and remaining risks back to the original assessment. An assessment or successful build alone does not establish preserved behavior.

## 5. Add agentic automation

- Follow [add agentic automation](../../../references/agentic-extension.md), using a sanitized modernization issue and baseline as input. Run a manually triggered report with approval and compare its claims to actual build, test and assessment evidence. If access is missing, record the deterministic result separately from the agentic walkthrough.
- A report is not an upgrade, compatibility assessment, passing test, or deployment approval. Copilot modernization tools, deterministic tests and human review remain distinct parts of the exercise.

**Verified:** baseline, assessment, owned issue, reviewed real change, passing build/test and behavioral comparison, feedback to the assessment, and an observed agentic run. **Partial:** a precise missing or failed step. **Walkthrough-only:** no .NET SDK or usable project; do not imply an upgrade ran.
