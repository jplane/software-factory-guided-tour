"""Create or update one synthetic lab issue from an approved workflow dispatch."""
import json
import os
import re
from urllib.request import Request, urlopen

MARKER = "<!-- factory-lab-probe-v1:{ref} -->"


def request(method, url, token, body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}",
               "X-GitHub-Api-Version": "2022-11-28"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    with urlopen(Request(url, data=data, headers=headers, method=method), timeout=30) as response:
        return json.load(response)


def intake(repository, revision, ref, run_url, token):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError("Invalid repository")
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", revision):
        raise ValueError("Invalid full revision")
    if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", ref)
            or ".." in ref or "//" in ref or ref.endswith("/")):
        raise ValueError("Invalid path branch")
    base = f"https://api.github.com/repos/{repository}"
    marker = MARKER.format(ref=ref)
    page = 1
    while True:
        issues = request("GET", f"{base}/issues?state=open&per_page=100&page={page}", token)
        for issue in issues:
            if "pull_request" not in issue and marker in (issue.get("body") or ""):
                request("POST", f"{base}/issues/{issue['number']}/comments", token,
                        {"body": f"Another approved probe reported the lab failure at `{revision}`. "
                                 f"Intake run: {run_url}"})
                return issue["html_url"]
        if len(issues) < 100:
            break
        page += 1
    result = request("POST", f"{base}/issues", token, {
        "title": "Lab probe reports service unavailable",
        "body": (f"{marker}\nA local synthetic probe reported HTTP 503 at revision `{revision}` "
                 f"on path branch `{ref}`.\n\n"
                 f"Intake run: {run_url}\n\n"
                 "Owner: unassigned; human triage required.\n\n"
                 "Expected: `/lab-probe` returns HTTP 200 and status `ok`. "
                 "Add an independent regression test, fix the defect, review the PR, "
                 "and repeat the same probe against the reviewed revision.")
    })
    return result["html_url"]


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    run_url = f"https://github.com/{repo}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
    print(intake(repo, os.environ["INPUT_REVISION"], os.environ["GITHUB_REF_NAME"],
                 run_url, os.environ["GH_TOKEN"]))


if __name__ == "__main__":
    main()
