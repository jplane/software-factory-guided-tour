# Software-factory principles — a pocket card

**Working model:** A software factory is a controlled feedback system around existing engineering practices, not simply an AI that writes code. Start with small reversible loops; expand autonomy only after measuring outcomes and explicitly approving safety gates.

| Component | Ask / demonstrate | Failure mode to notice |
| --- | --- | --- |
| Intent / work intake | Can an Issue express acceptance tests, boundaries and owner? | Ambiguous instructions lead to uncontrolled scope. |
| Context | Can an agent explain repo conventions and commands from AGENTS.md? | Prompt-only context drifts from executable checks. |
| Orchestration | Can a workflow show trigger, run state, retry budget and outputs? | Duplicate work, stuck jobs or unbounded loops. |
| Deterministic verification | Do tests, build, scan and quality thresholds block bad work? | An agent's verbal claim replaces evidence. |
| Control | Who can write issues, branches, approvals, merges and deployments? | Privilege creep; unchecked or hidden side effects. |
| Observability | Can you trace queue → execution → verification → human wait? | Throughput/cost optimized without quality or safety. |
| Learning | Can the next engineer reproduce success and see limitations? | Retrospective hand-waving and unrecorded regressions. |

## Progressive experiments (not a required maturity path)

1. **Guardrails first:** establish CI, owners and explicit constraints. Exit evidence: passing PR checks and no auto-merge.
2. **Observe/report:** read repo state, publish a bounded report. Exit evidence: one observed agent run with reviewed output.
3. **Propose:** issue → draft PR, bounded retry. Exit evidence: scoped diff, tests and human review.
4. **Bounded low-risk automation:** *only after separate policy approval*, try allowlists, independent review and rollback. Not included in these beginner labs.
5. **Broader delivery:** feature specs, staged verification and operational gates. Not a default privilege.

Prefer GitHub Actions for deterministic gates; GitHub Agentic Workflows for agent-driven orchestration where appropriate. Keep scopes narrow and safe outputs separated from agent text. Maintain an **evolution diary** in a private learning note or PR whenever agent scope, instruction, trust or policy changes: what changed, why, expected outcome, observed outcome, review and rollback.

## What to measure

Record lead time from issue to reviewed PR, verified success rate, rework after review, escaped defects, security debt exposure, stuck/retried work, agent inference cost if actually available, and human wait. Avoid calling all reductions in engineering effort "productivity" without measurements and quality outcomes.

Primary references: [GitHub Actions](https://docs.github.com/en/actions), [GitHub Agentic Workflows](https://github.github.com/gh-aw/), [GitHub PR review](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests), [AGENTS.md format](https://agents.md/).
