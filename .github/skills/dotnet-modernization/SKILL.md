---
name: dotnet-modernization
description: coach fdes through a bounded dotnet application modernization assessment, compatibility and lts strategy, github copilot upgrade or modernization agents, safe code changes, builds, regression validation, and rollback. use for legacy .net upgrade, azure migration assessment, or modernization discovery.
---

# Close the .NET modernization loop

1. Read [exercise.md](exercise.md) and `references/modernization-landscape.md`. Verify OS, installed SDKs, target project and supported project type, Copilot product availability and permissions. For .NET Framework, note Windows-specific tooling/runtime constraints.
2. Explain that **upgrade language/runtime** is not the same as **migrating hosting/data/identity to Azure**. Ask which customer result the learner is investigating. Do not assume that Azure Catalyst, AI Migrate and GitHub agents are interchangeable.
3. Coach assessment → shared GitHub issue → scoped change on a branch → independent build/tests/behavior comparison → human approval and feedback → bounded agentic extension. Use supported Microsoft/GitHub modernization/upgrade agent only if installed and available, and check its current instructions. Never blanket-retarget an application without compatibility evidence.
4. Use a disposable public sample or learner-owned sample only; do not copy sensitive legacy projects to third-party services. Discuss unsupported libraries and architecture risks and stop before deploying cloud resources.
5. A written assessment is a **partial result**; claim upgraded only when build and behavioral tests run on the new target and outcomes are recorded.
