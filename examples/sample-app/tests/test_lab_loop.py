"""Focused tests for the loopback probe and GitHub intake."""
import contextlib
from http.server import HTTPServer
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import threading
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


server_module = load("lab_server")
probe = load("probe")
intake = load("bug_intake")
REVISION = "a" * 40


class ProbeTests(unittest.TestCase):
    def test_local_probe_reports_status_and_revision(self):
        server = HTTPServer(("127.0.0.1", 0), server_module.LabHandler)
        server.revision = REVISION
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                result = subprocess.run([sys.executable, str(ROOT / "probe.py"), "--port",
                                         str(server.server_port)], capture_output=True, text=True)
            body = json.loads(result.stdout)
            self.assertIn((result.returncode, body["http_status"], body["app_status"]),
                          {(1, 503, "unavailable"), (0, 200, "ok")})
            self.assertEqual(body["revision"], REVISION)
        finally:
            server.shutdown()
            thread.join()
            server.server_close()

    def test_report_only_dispatches_for_confirmed_failure(self):
        payload = {"probe": "tasklabels-lab", "status": "unavailable", "revision": REVISION}
        with patch.object(probe, "probe", return_value=(503, payload)), \
                patch.object(probe.subprocess, "run") as run, \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox"]), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(probe.main(), 1)
        self.assertEqual(run.call_args.args[0],
                         ["gh", "workflow", "run", "lab-bug-intake.yml", "--repo",
                          "learner/sandbox", "-f", f"revision={REVISION}"])

    def test_unexpected_failure_does_not_dispatch(self):
        with patch.object(probe, "probe", return_value=(500, {"probe": "other"})), \
                patch.object(probe.subprocess, "run") as run, \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox"]), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            probe.main()
        run.assert_not_called()

    def test_fixed_response_does_not_dispatch(self):
        payload = {"probe": "tasklabels-lab", "status": "ok", "revision": REVISION}
        with patch.object(probe, "probe", return_value=(200, payload)), \
                patch.object(probe.subprocess, "run") as run, \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox"]), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(probe.main(), 0)
        run.assert_not_called()

    def test_dispatch_failure_is_not_reported_as_success(self):
        payload = {"probe": "tasklabels-lab", "status": "unavailable", "revision": REVISION}
        with patch.object(probe, "probe", return_value=(503, payload)), \
                patch.object(probe.subprocess, "run", side_effect=OSError("gh unavailable")), \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox"]), \
                contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as result:
            probe.main()
        self.assertEqual(result.exception.code, 2)


class IntakeTests(unittest.TestCase):
    def test_creates_issue_when_no_match(self):
        with patch.object(intake, "request", side_effect=[[], {"html_url": "issue"}]) as req:
            self.assertEqual(intake.intake("learner/sandbox", REVISION, "run", "token"), "issue")
        self.assertEqual(req.call_args_list[1].args[0], "POST")
        self.assertIn(intake.MARKER, req.call_args_list[1].args[3]["body"])

    def test_updates_existing_issue_on_later_page(self):
        unrelated = [{"body": "other"}] * 100
        found = {"body": intake.MARKER, "number": 7, "html_url": "existing"}
        with patch.object(intake, "request", side_effect=[unrelated, [found], {}]) as req:
            self.assertEqual(intake.intake("learner/sandbox", REVISION, "run", "token"),
                             "existing")
        self.assertIn("/issues/7/comments", req.call_args_list[2].args[1])

    def test_rejects_bad_revision_before_api_call(self):
        with patch.object(intake, "request") as req, self.assertRaises(ValueError):
            intake.intake("learner/sandbox", "not-a-sha", "run", "token")
        req.assert_not_called()


if __name__ == "__main__":
    unittest.main()
