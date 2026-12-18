# Shared issue handoff

GitHub Issues are the work queue. Use this compact template in the learner's approved sandbox; do not copy private alerts, customer code or secrets.

```markdown
## Finding or assessment
Synthetic or sanitized finding, expected behavior, and observed behavior:

## Evidence and owner
Evidence link or exact source and revision:
Human owner:
Duplicate check and result:

## Scope and acceptance
In scope / out of scope:
Acceptance criteria:
Independent check and expected result:

## Decision and feedback
Human who approves progression:
Where the result is reported back:
Remaining risk / unknowns:
```

The originating scanner, assessment tool or app remains the source of evidence. A worker proposes changes; independent checks verify them; a person triages, reviews and decides on release. Do not assign an issue or create a PR without the learner's explicit approval.

## Synthetic security example

- Finding: a paper case reports an unsafe input path; no real alert or vulnerability is claimed. Owner: sandbox security reviewer. Duplicate check: search open sandbox issues for the same rule and location.
- Scope: validate the input at one boundary; acceptance: valid cases still work and the unsafe case is rejected. Independent checks: focused tests and a completed code rescan for the applicable ref, **if** scanning is available.
- The security owner decides progression and reports the result to the original finding. A rescan alone is not proof of reduced runtime risk; exposure and deployment evidence remain separate.

## Synthetic modernization example

- Assessment: a paper case identifies a project on an older target framework. Owner: sandbox application maintainer. Duplicate check: search open issues for the project and target.
- Scope: upgrade one project only; acceptance: build and the agreed behavioral cases match the baseline. Independent checks: build, tests and a behavior comparison on the target runtime.
- The maintainer reviews progression and reports results to the assessment. An assessment or successful build alone does not prove preserved behavior.
