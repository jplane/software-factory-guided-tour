# Contributing to the learning catalog

For a lab fix or new scenario, propose one focused PR. Include: what the learner tried, prerequisites/entitlements, steps and expected evidence, observed versus simulated results, environment and known limitations, cost/permission impact, and rollback. Keep each exercise short; move extended product details to `references/`.

Before submitting run `python3 scripts/validate_package.py`, run the sample test suite if touched, and manually check links and UI/CLI wording in your environment. Note what could not be tested. For changes that alter agent actions, scopes, merge/review policy, permissions or workflow triggers, append an **evolution note** (before → after, justification, verification, rollback) to the PR description.

No personal progress files, transcripts, internal customer links, credentials, private repository URLs, or unredacted security findings in PRs. Use `learning/findings.template.md` to share only sanitized learnings. No learner scores or centralized tracker.
