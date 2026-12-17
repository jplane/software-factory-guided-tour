"""Loopback-only staging app with an intentional, non-security lab defect."""
import argparse
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import re


class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/lab-probe":
            status = 503
            payload = {"probe": "tasklabels-lab", "status": "unavailable",
                       "revision": self.server.revision}
        else:
            status = 404
            payload = {"error": "not found"}
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(json.dumps({"timestamp": datetime.now(timezone.utc).isoformat(),
                          "request": args[0], "status": args[1]}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True, help="Full deployed Git commit SHA")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", args.revision):
        parser.error("--revision must be a full lowercase Git commit SHA")
    server = HTTPServer(("127.0.0.1", args.port), LabHandler)
    server.revision = args.revision
    print(f"Listening on 127.0.0.1:{server.server_port}, revision {server.revision}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
