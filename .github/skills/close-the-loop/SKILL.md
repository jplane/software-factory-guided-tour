---
name: close-the-loop
description: guide field engineers through an approved local sandbox bug signal, github issue intake, independently checked fix, human release decision and agentic automation.
---

# Close the bug-fix loop

1. Read [exercise.md](exercise.md). This is the recommended path and includes issue-to-PR and observability; no prior lab is required.
2. Confirm the independent learner-owned GitHub copy, local staging path, account, Actions and issue permissions, costs, cleanup and rollback. Never use the original catalog, production or customer data.
3. Coach one checkpoint at a time: local signal → approved deterministic GitHub issue intake → human triage → draft PR and independent failing check → worker correction and review → human-approved local release → repeat the same probe.
4. Before each material change, explain target, scope, permissions, costs, risks and rollback, and obtain explicit approval. The learner performs any merge; never auto-merge, deploy automatically, change branch rules or create cloud resources.
5. After the deterministic loop, guide one bounded [agentic extension](../../../references/agentic-extension.md). Record actual issue, run, review, revision and signal evidence; distinguish local staging from hosted deployment and simulated from observed results.
