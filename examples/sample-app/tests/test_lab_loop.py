"""Focused tests for the loopback probe and GitHub intake."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import unittest
from unittest.mock import patch
from urllib.error import URLError
from urllib.request import urlopen
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


probe = load("probe")
intake = load("bug_intake")
REVISION = "a" * 40
REF = "lab/bug"


class LiveAppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            cls.port = sock.getsockname()[1]
        env = os.environ.copy()
        env.update(LAB_REVISION=REVISION, LAB_PORT=str(cls.port))
        target = ET.parse(ROOT / "FactoryLab.csproj").findtext("./PropertyGroup/TargetFramework")
        if not target:
            raise RuntimeError("Sample project has no target framework")
        cls.process = subprocess.Popen(
            ["dotnet", str(ROOT / "bin" / "Debug" / target / "FactoryLab.dll")],
            cwd=ROOT.parents[1], env=env, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True)
        for _ in range(100):
            if cls.process.poll() is not None:
                raise RuntimeError(f"App stopped during startup: {cls.process.stdout.read()}")
            try:
                probe.probe(cls.port)
                return
            except URLError:
                time.sleep(0.1)
        cls.process.terminate()
        cls.process.wait(timeout=10)
        raise RuntimeError(f"App did not start: {cls.process.stdout.read()}")

    @classmethod
    def tearDownClass(cls):
        cls.process.terminate()
        cls.process.wait(timeout=10)
        cls.process.stdout.close()

    def test_local_probe_reports_status_and_revision(self):
        result = subprocess.run([sys.executable, str(ROOT / "probe.py"), "--port",
                                 str(self.port)], capture_output=True, text=True)
        body = json.loads(result.stdout)
        self.assertIn((result.returncode, body["http_status"], body["app_status"]),
                      {(1, 503, "unavailable"), (0, 200, "ok")})
        self.assertEqual(body["revision"], REVISION)

    def test_greeting(self):
        with urlopen(f"http://127.0.0.1:{self.port}/greet?name=World", timeout=5) as response:
            self.assertEqual(response.read().decode(), "Hello, World")

    def test_greeting_encodes_html(self):
        with urlopen(f"http://127.0.0.1:{self.port}/greet?name=%3Cb%3ELab%3C%2Fb%3E",
                     timeout=5) as response:
            self.assertEqual(response.read().decode(), "Hello, &lt;b&gt;Lab&lt;/b&gt;")

    def test_invalid_bind_address_is_rejected(self):
        env = os.environ.copy()
        env.update(LAB_REVISION=REVISION, LAB_BIND="example.com")
        target = ET.parse(ROOT / "FactoryLab.csproj").findtext("./PropertyGroup/TargetFramework")
        result = subprocess.run(["dotnet", str(ROOT / "bin" / "Debug" / target / "FactoryLab.dll")],
                                cwd=ROOT.parents[1], env=env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("LAB_BIND must be 127.0.0.1 or 0.0.0.0", result.stderr)


class ProbeTests(unittest.TestCase):

    def test_report_only_dispatches_for_confirmed_failure(self):
        payload = {"probe": "factory-lab", "status": "unavailable", "revision": REVISION}
        with patch.object(probe, "probe", return_value=(503, payload)), \
                patch.object(probe.subprocess, "run") as run, \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox", "--ref", REF]), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(probe.main(), 1)
        self.assertEqual(run.call_args.args[0],
                         ["gh", "workflow", "run", "lab-bug-intake.yml", "--repo",
                          "learner/sandbox", "--ref", REF, "-f", f"revision={REVISION}"])

    def test_unexpected_failure_does_not_dispatch(self):
        with patch.object(probe, "probe", return_value=(500, {"probe": "other"})), \
                patch.object(probe.subprocess, "run") as run, \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox", "--ref", REF]), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            probe.main()
        run.assert_not_called()

    def test_fixed_response_does_not_dispatch(self):
        payload = {"probe": "factory-lab", "status": "ok", "revision": REVISION}
        with patch.object(probe, "probe", return_value=(200, payload)), \
                patch.object(probe.subprocess, "run") as run, \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox", "--ref", REF]), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(probe.main(), 0)
        run.assert_not_called()

    def test_dispatch_failure_is_not_reported_as_success(self):
        payload = {"probe": "factory-lab", "status": "unavailable", "revision": REVISION}
        with patch.object(probe, "probe", return_value=(503, payload)), \
                patch.object(probe.subprocess, "run", side_effect=OSError("gh unavailable")), \
                patch("sys.argv", ["probe.py", "--report", "learner/sandbox", "--ref", REF]), \
                contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as result:
            probe.main()
        self.assertEqual(result.exception.code, 2)


class IntakeTests(unittest.TestCase):
    def test_creates_issue_when_no_match(self):
        with patch.object(intake, "request", side_effect=[[], {"html_url": "issue"}]) as req:
            self.assertEqual(intake.intake("learner/sandbox", REVISION, REF, "run", "token"), "issue")
        self.assertEqual(req.call_args_list[1].args[0], "POST")
        self.assertIn(intake.MARKER.format(ref=REF), req.call_args_list[1].args[3]["body"])

    def test_updates_existing_issue_on_later_page(self):
        unrelated = [{"body": "other"}] * 100
        found = {"body": intake.MARKER.format(ref=REF), "number": 7, "html_url": "existing"}
        with patch.object(intake, "request", side_effect=[unrelated, [found], {}]) as req:
            self.assertEqual(intake.intake("learner/sandbox", REVISION, REF, "run", "token"),
                             "existing")
        self.assertIn("/issues/7/comments", req.call_args_list[2].args[1])

    def test_rejects_bad_revision_before_api_call(self):
        with patch.object(intake, "request") as req, self.assertRaises(ValueError):
            intake.intake("learner/sandbox", "not-a-sha", REF, "run", "token")
        req.assert_not_called()


if __name__ == "__main__":
    unittest.main()
