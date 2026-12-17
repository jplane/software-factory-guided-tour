---
name: issue-to-draft-pr
description: coach a field engineer through delegated github issue implementation into a draft pull request with acceptance tests, scoped branching, agent review, and human approval. use for issue to pr workflows, github copilot coding delegation, or testing safe software factory changes.
---

# Issue to draft PR

1. Open [exercise.md](exercise.md); ask for disposable sandbox target, a bounded, non-security code issue, and existing CI. If the learner lacks the first lab, help establish just enough tests to proceed; do not require the prior lab.
2. Separate roles: learner defines acceptance criteria and exclusions; Copilot drafts a change on a branch; deterministic CI and human review decide whether it is acceptable. **Never merge** in this lab.
3. Guide one checkpoint at a time: formulate issue → predict tests and scope → choose delegation mode → produce branch and draft PR → verify tests, review, and rollback. GitHub Copilot coding agent assignment and Copilot CLI branch development are *alternative* paths, with permissions and product availability checked live.
4. Record issue and PR links only when observed, review findings, precise test results, any out-of-scope edits and the human decision. Keep the PR in draft; note tool access if agent assignment is unavailable.
5. Distinguish successful manual/Copilot-assisted draft PR from fully asynchronous agent delegation; do not claim a coding agent handled an issue when the learner did local coding.
