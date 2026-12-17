"""Probe the local lab service, optionally dispatching an approved GitHub intake."""
import argparse
from datetime import datetime, timezone
from http.client import HTTPException
import json
import re
import subprocess
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


def probe(port):
    try:
        response = urlopen(f"http://127.0.0.1:{port}/lab-probe", timeout=5)
    except HTTPError as error:
        response = error
    with response:
        return response.status, json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--report", metavar="OWNER/REPO",
                        help="Dispatch the sandbox workflow for a confirmed lab failure")
    parser.add_argument("--ref", help="Path branch containing the intake workflow")
    args = parser.parse_args()
    if args.report and not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.report):
        parser.error("--report must be OWNER/REPO")
    if args.report and (not args.ref or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", args.ref)
                        or ".." in args.ref or "//" in args.ref or args.ref.endswith("/")):
        parser.error("--report requires a valid --ref path branch")
    try:
        status, payload = probe(args.port)
    except (OSError, URLError, HTTPException, ValueError) as error:
        parser.exit(2, f"Probe failed without a valid application signal: {error}\n")
    if not isinstance(payload, dict):
        parser.exit(2, "Probe returned an unexpected response body\n")
    revision = payload.get("revision")
    if (payload.get("probe") != "factory-lab" or not isinstance(revision, str)
            or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", revision)):
        parser.exit(2, "Probe returned an unexpected identity or revision\n")
    print(json.dumps({"timestamp": datetime.now(timezone.utc).isoformat(), "http_status": status,
                      "app_status": payload.get("status"), "revision": revision}), flush=True)
    if status == 200 and payload.get("status") == "ok":
        return 0
    if status == 503 and payload.get("status") == "unavailable":
        if args.report:
            try:
                subprocess.run(["gh", "workflow", "run", "lab-bug-intake.yml",
                                "--repo", args.report, "--ref", args.ref,
                                "-f", f"revision={revision}"], check=True)
            except (OSError, subprocess.CalledProcessError) as error:
                parser.exit(2, f"Signal observed, but GitHub intake failed: {error}\n")
            print("Intake dispatched; inspect the GitHub Actions run to confirm its outcome.")
        return 1
    parser.exit(2, "Probe returned an unexpected status; intake was not dispatched\n")


if __name__ == "__main__":
    raise SystemExit(main())
