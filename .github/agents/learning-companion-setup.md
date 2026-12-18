# Learning Companion - sandbox setup

Use this guide when coaching any of the three paths. The original catalog is read-only learning material, not the execution target. Work one checkpoint at a time: explain the target, permissions, risks, cost and rollback; obtain explicit learner approval before each material change or external action. A CLI permission prompt is not a substitute. Never use customer data or secrets, and do not write learner progress into the catalog or sandbox.

## Discover and prepare

- Ask for the learner's goal, Copilot surface, host OS, proposed local sandbox path, GitHub account and repository. Check Git, `gh auth status`, `docker version`, Copilot access, repository-creation policy, Issues, Actions, permissions and potential billing. Check path-specific entitlements separately; do not assume them.
- Use an **independent disposable private repository**, not a fork. Confirm the exact target and visibility; if private creation or required access is unavailable, stop and offer a labeled walkthrough. Private visibility and containers are not security boundaries.
- Windows x64 requires Linux containers; Apple Silicon uses the arm64 image. Docker, Podman or another compatible engine is needed. Commands use the `docker` CLI; for Podman, check command compatibility or its Docker-compatible CLI before proceeding. Podman and native Windows and Mac execution remain unverified; see [validation](../../VALIDATION.md). Git, `gh` and the container engine run in the host or agent environment; a cloud agent needs its own access. Host .NET and Python are not required.

## Create the copy

1. After approval of the source and a new empty sandbox path, export the catalog's committed `HEAD` without Git history or remotes. For example, with paths adapted and quoted for the learner's shell: `mkdir /path/to/empty-sandbox`, then `git -C /path/to/catalog archive HEAD | tar -x -C /path/to/empty-sandbox`. The export excludes uncommitted changes. Inspect the files and workflow triggers.
2. In the new directory, after approval, run `git init -b main`, `git add .`, and `git commit -m "Initialize learning sandbox"`. Check `gh repo create --help`. With separate explicit approval for the exact target, private visibility and external side effects, create and push the independent repository, for example `gh repo create OWNER/REPO --private --source=. --remote=origin --push`. CI runs on push and may consume Actions minutes.
3. Verify `gh repo view --json nameWithOwner,url,isPrivate`, `git remote -v`, and Issues/Actions settings. Never target the original catalog. Inspect the pre-registered manual workflows: bug intake can create issues or comments; the agentic report uses inference and OIDC. Neither is automatically dispatched. Authenticate `gh` on the host using an approved method; never place credentials in the image.
4. Open the **copy** in the learner's chosen Copilot surface. If it cannot access the repository, shell or Docker engine, use a supported environment or a manual walkthrough. Continue coaching without claiming an unobserved action occurred.

## Build the local image

- Review `Dockerfile` and `.dockerignore` with the learner. After approval, build from the copy root with `docker build -t factory-lab:work .`. Each host builds its own native Linux image; do not publish it. Base-image and package downloads need network and disk. The restricted build context excludes Git metadata and unrelated files; update `.dockerignore` deliberately if extending the sample.
- The image snapshots the sample source. Rebuild after relevant edits or branch switches; use separate tags for work and staging. Its pinned base images require deliberate security updates. The app runs in an ordinary container, not a dev container or self-contained publish. Follow the [sample commands](../../examples/sample-app/README.md), including the loopback-port and container-network cautions.
- Check both SDKs and ASP.NET Core runtimes with `docker run --rm factory-lab:work dotnet --list-sdks` and `docker run --rm factory-lab:work dotnet --list-runtimes`. `global.json` selects .NET 8 for the baseline; modernization changes SDK selection and target to 10 and rebuilds. .NET 8 is unsupported and for disposable learning only.

## Isolate each path

- Record the copied default branch's full `git rev-parse HEAD` as the **baseline SHA**; keep that branch unchanged. With approval, create the selected integration branch from it, for example `git switch -c lab/bug BASELINE_SHA`, substituting the recorded SHA, and push with approval: `git push -u origin lab/bug`. Create `lab/security` and `lab/modernization` separately from the same baseline, never from another path. Worker branches and PRs target their own integration branch.
- Before a PR, inspect its base, effective rulesets, required checks and reviewers. CI runs on pull requests regardless of base, but existing rules may not apply to path branches. Never change protections or permissions without separate approval and a rollback plan.
- GitHub closing keywords automatically close issues only for PRs targeting the default branch. Explicitly link path PRs and let the human owner decide issue closure. Preserve the baseline; reset a path only after separately approving the exact affected branch and recovery.
