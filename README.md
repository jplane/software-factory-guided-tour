# GitHub Software Factories - A Guided Tour

Learn agentic software-factory patterns by closing a real feedback loop with GitHub Issues, pull requests, checks and a Learning Companion. The companion coaches one step at a time; it does not make release decisions for you.

## Choose a path

1. **[Close the bug-fix loop](.github/skills/close-the-loop/exercise.md)** (recommended): run a local app, automatically report a synthetic defect to GitHub Issues, fix it, repeat the probe, then add agentic automation to a handoff.
2. **[Close the security-remediation loop](.github/skills/ghas-remediation/exercise.md)**: triage a security finding, verify a fix and rescan, then add agentic automation to a handoff.
3. **[Close the .NET modernization loop](.github/skills/dotnet-modernization/exercise.md)**: assess and baseline an app, verify a bounded upgrade, then add agentic automation to a handoff.

Each path uses a [shared issue handoff](references/issue-handoff.md). Deterministic checks and human decisions remain independent of agent output. Agentic workflows are introduced *within* the chosen path; their CLI, inference access and costs are checked before use.

## Create your sandbox copy

The published catalog is the guide, not the execution target. Create an **independent disposable copy** in your own GitHub account, not a fork. The Companion can guide each step after you explicitly choose and approve the local path, account, repository name, visibility and side effects:

1. Check `git --version`, `gh auth status`, your account's repository-creation policy, Actions and Copilot access, and potential billing. Choose private visibility if available. Use only synthetic data; private visibility does not eliminate exposure risk.
2. Export a clean copy of this catalog's tracked files into a new empty directory, without its `.git` history or remotes. For example, after approving both paths, run `mkdir /path/to/empty-sandbox`, then `git -C /path/to/catalog archive HEAD | tar -x -C /path/to/empty-sandbox`. Inspect the files and workflow triggers. In the new directory run `git init -b main`, `git add .` and `git commit -m "Initialize learning sandbox"`. The export is the committed `HEAD`, not uncommitted changes.
3. With explicit approval for the exact target and visibility, create the independent GitHub repository and push the copy. For example, from that directory, after checking `gh repo create --help`, use `gh repo create OWNER/REPO --private --source=. --remote=origin --push` if supported. The existing catalog CI runs on push and may consume Actions minutes.
4. Verify `gh repo view --json nameWithOwner,url,isPrivate`, `git remote -v` and the Actions settings in the copy before continuing. Never target the original catalog. If repository creation or Actions is unavailable, use a clearly labeled walkthrough instead.

Use the copy itself for sandbox issues, PRs and workflows. Keep credentials, customer data and learner journals outside it. Review workflow permissions and costs; every material change, issue write, agent run, merge and deployment has an explicit approval checkpoint. No auto-merge or automatic deployment.

## Start the companion

Open the **copy** in a supported Copilot app or editor. With [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/get-started/using-github-copilot-cli), run `copilot` there, select `learning-companion` using `/agent`, and ask for a path. If your client cannot select it, read `.github/agents/learning-companion.agent.md` and the selected skill as a manual checklist.

Supporting skills for issue-to-PR, workflow observability and agentic-workflow authoring remain available as deeper references, not separate required paths. See [validation and limitations](VALIDATION.md) for what has and has not been exercised.
