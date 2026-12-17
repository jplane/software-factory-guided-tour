# Modernization landscape — select by mechanism

| Tool or motion | Emphasis | Exercise / caution |
| --- | --- | --- |
| GitHub Copilot Upgrade (current naming; product naming evolves) | Assessment → options/plan → task-driven code/project upgrades, including supported .NET versions | Generate plan, review diffs, build and run behavioral tests. Distinguish an assessment from a working upgrade. |
| GitHub Copilot modernization for .NET | Azure-specific .NET modernization and service migration (hosting, identity, data, messaging as supported) | Assessment and task flow may produce `.appmod` plans; requires supported client and Azure-specific access for actual migration. |
| Azure Catalyst / Code Insights | Azure modernization discovery/engagement and in some scenarios code assessment via modernization tooling | Treat as complementary motion; precise integration, access and cost require current owner confirmation. |
| AI Migrate | Broader estate/migration discovery or orchestration concepts | Product/preview status, access, scope and pricing need expert verification; do not substitute for a tested app upgrade. |
| Ongoing stay green loop | Periodic platform/dependency updates, tests, security and rollout | A single modernization PR is not continuous modernization. |

**Decision prompts:** Are we assessing one codebase or a portfolio? Upgrading runtime/dependencies, changing architecture or migrating hosting? What is the supported target? Which code, tests, state/data migrations and rollback are in scope? How will performance, auth and user behavior be verified? Who pays for tooling and Azure resources?

**Practical boundary:** For an older .NET Framework application, confirm Windows-only workload requirements and compatibility before attempting in-place upgrades. Maintain a baseline, record blockers, use a branch and test the upgraded target; any Azure service migration needs separate design/security review.

Docs: [GitHub Copilot Upgrade overview](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/overview), [.NET upgrade flow](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-how-to-upgrade-with-github-copilot), [GitHub Copilot modernization](https://learn.microsoft.com/en-us/dotnet/azure/migration/appmod/overview), [Assessment quickstart](https://learn.microsoft.com/en-us/dotnet/azure/migration/appmod/quickstart), [AI Migrate overview](https://aka.ms/AIMigrate).

**Product access/status warning (Dec 2026):** GH modernize/upgrade names and distributions are changing; verify currently supported IDE/CLI, feature flags and prerequisites. Azure Catalyst, AI Migrate and related internal tools are included for landscape awareness, not represented here as provisioned or integrated.
