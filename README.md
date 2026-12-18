# GitHub Software Factories - A Guided Tour

Learn how security, modernization and operations hand work to each other through a shared issue, a human owner and independently verifiable evidence. The Learning Companion coaches; it does not make release decisions.

## Choose a path

All three paths use the **same bundled ASP.NET Core app**, starting independently from the same recorded baseline. No Azure deployment is required.

1. **[Close the bug-fix loop](.github/skills/close-the-loop/exercise.md)** (recommended): observe a local signal, create and triage an issue, see an independent check reject a first attempt, fix it, and repeat the signal after a human release decision.
2. **[Close the security-remediation loop](.github/skills/ghas-remediation/exercise.md)**: with explicit approval, introduce a small controlled flaw on the security branch, seek a real scanner finding, triage, fix and rescan.
3. **[Close the .NET modernization loop](.github/skills/dotnet-modernization/exercise.md)**: assess and upgrade the same app from .NET 8 to .NET 10, and compare its observed behavior.

Each path uses a [shared issue handoff](references/issue-handoff.md) and ends with an optional bounded agentic report. GitHub Issues are the work queue; an agent's report is not a test, scan or approval.

## Create your sandbox copy

The published catalog is the guide, not the execution target. Use an **independent, disposable private repository**, not a fork. The Companion helps after you explicitly choose and approve the local path, account, repository, visibility and side effects.

1. Check `git --version`, `gh auth status`, repository-creation policy, Actions and Copilot access, and potential billing. Use synthetic data only. Private visibility does not eliminate exposure risk. If private creation or required permissions are unavailable, stop and use a walkthrough.
2. Export the catalog's committed `HEAD` to a new empty directory without its Git history or remotes. After approving both paths, for example: `mkdir /path/to/empty-sandbox`, then `git -C /path/to/catalog archive HEAD | tar -x -C /path/to/empty-sandbox`. Inspect the files and workflow triggers. In the new directory, run `git init -b main`, `git add .`, and `git commit -m "Initialize learning sandbox"`. The export excludes uncommitted changes.
3. After explicit approval for the exact target and visibility, check `gh repo create --help`, then create and push the private independent repository, for example `gh repo create OWNER/REPO --private --source=. --remote=origin --push`. CI runs on push and may consume Actions minutes.
4. Verify `gh repo view --json nameWithOwner,url,isPrivate`, `git remote -v`, and Issues/Actions settings. Never target the original catalog. Inspect the pre-registered manual workflows: bug intake can create issues or comments; the agentic report uses inference and OIDC. Neither is automatically dispatched.

## Build the local container

Use Docker Desktop (or a compatible Docker engine) on Windows x64 with Linux containers or an Apple Silicon Mac. Open the **copy** in your preferred Copilot surface; run Git, `gh` and Docker in its host environment. Check `docker version` and `gh auth status`; a cloud agent needs its own Docker access and authentication. No dev-container integration or host .NET/Python installation is required.

After approving local image creation, review `Dockerfile` and `.dockerignore`, then from the copy root run `docker build -t factory-lab:work .`. Each host builds its own native Linux image from the same Dockerfile; **do not publish it**. Base-image and package downloads need network and disk. The image snapshots the sample source: rebuild after every relevant edit or branch switch. The restricted build context excludes Git metadata and unrelated files; update `.dockerignore` deliberately if extending the sample.

The image contains .NET 8 and 10 SDKs **and both ASP.NET Core runtimes**. Run `docker run --rm factory-lab:work dotnet --list-sdks` and `docker run --rm factory-lab:work dotnet --list-runtimes`; root `global.json` selects SDK 8 for the baseline. The modernization path changes SDK selection and app target to 10, then rebuilds. The app runs inside an ordinary container, without self-contained publish. .NET 8 is out of support and for disposable learning only. Base images are pinned and need deliberate security updates. Platform coverage is in [validation](VALIDATION.md).

Authenticate `gh` on the host using your organization's approved method, never by placing credentials in the image. Containers are **not a security boundary**; use only synthetic data. The [sample README](examples/sample-app/README.md) shows the build, test, localhost-only port publishing, probe and cleanup commands. If a Copilot surface cannot access the host repository, shell, or Docker engine, use an appropriate supported environment or a manual walkthrough.

## Isolate each path

Record the copied default branch's full `git rev-parse HEAD` as the **baseline SHA**. Keep the default branch unchanged. After approving branch creation, start the chosen integration branch from that SHA, for example `git switch -c lab/bug <baseline-sha>`, then push it with approval: `git push -u origin lab/bug`. Use `lab/security` and `lab/modernization` for the other paths, each created from the **same baseline SHA**, not from another path. A path's worker branches and PRs target its own integration branch.

Before a PR, inspect the target base, effective rulesets, required checks and reviewers in the sandbox. CI runs on pull requests regardless of base, but existing rules may not apply to path branches. Never change protections or permissions without separate approval and a rollback plan. GitHub closing keywords automatically close issues only for PRs targeting the default branch: explicitly link path PRs and let the human owner decide issue closure. Preserve the baseline; reset a path only after separately approving the exact affected branch and its recovery.

## Start the companion

Open the copy in a supported Copilot app or editor. With [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/get-started/using-github-copilot-cli), run `copilot` there, select `learning-companion` using `/agent`, and request a path. Supporting skills remain available as deeper references.

Use explicit approval before material changes, GitHub writes, agent runs, merges and deployments. Keep credentials and learner journals outside the repository. No auto-merge or automatic deployment.
