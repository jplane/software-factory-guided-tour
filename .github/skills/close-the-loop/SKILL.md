---
name: close-the-loop
description: guide field engineers through an approved sandbox release, application signal, human-triaged issue, follow-up fix, redeployment and verified feedback loop.
---

# Close the loop

1. Read [exercise.md](exercise.md). This advanced path builds on **issue to draft PR** and **workflow observability**: establish evidence from both before attempting a live loop. A prior draft PR remains unmerged until the learner makes a separate decision in this path.
2. Ask for the exact disposable repository, deployable app, staging target, monitoring source, permissions, costs and rollback plan. The catalog's `tasklabels.py` is a CLI, not a deployable service. Never use production or customer data. If a suitable target or either prerequisite is missing, offer the simulated walkthrough instead; do not claim a live loop.
3. Coach one checkpoint at a time: review and learner-controlled merge → approved staging deployment → controlled app signal → human triage and issue → follow-up PR and review → approved redeployment → compare the same signal and demonstrate rollback.
4. Before each material change, explain target, scope, permissions, costs, risks and rollback, and obtain explicit approval. The learner performs any merge; never auto-merge, deploy automatically, change branch rules, or create cloud resources without separate approval.
5. Use deterministic tests, GitHub checks and human review independently of any optional agentic report. Capture actual release, test, application-signal and issue evidence; label a simulation, missing evidence or blocked step honestly.
