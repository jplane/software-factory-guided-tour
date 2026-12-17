# Local bug-loop sample

This stdlib-only Python sample is for an **independent learner-owned copy** of the catalog, not the upstream catalog. It has no credentials, cloud dependency or production deployment. `lab_server.py` binds only to localhost and intentionally returns 503 for `/lab-probe`; `probe.py` observes it and, only with `--report OWNER/REPO`, dispatches an approved GitHub workflow. `tasklabels.py` remains a small CLI for supporting exercises.

Follow the [bug-fix exercise](../../.github/skills/close-the-loop/exercise.md) for staging, approvals, issue intake, fix and cleanup. The inactive `lab-bug-intake.workflow.yml` must be reviewed and copied into the learner's `.github/workflows/` before dispatch. It uses `issues: write`, deduplicates by a fixed marker among open issues and comments on a match; duplicate checks are not a guarantee against external concurrent writers or replaced pending Actions runs.

From the copy:

```sh
python3 -m unittest discover -s examples/sample-app/tests -v
python3 examples/sample-app/tasklabels.py "My First Task" open
```

The server's supplied revision is an operator assertion: verify the staged worktree is clean and its HEAD matches it. The intake run records a synthetic signal, not independently verified production telemetry.
