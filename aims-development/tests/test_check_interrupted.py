"""Tests that an interrupted aims-development/scripts/check.sh leaves nothing behind."""

import os
import shutil
import signal
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

from tests.aims_documents import REPO_DIR

SCRIPTS = Path("aims-development/scripts")
LIMIT = 5  # seconds
# A unit test with a temporary directory and a process of its own; it reports both process IDs.
SLOW_TEST = """
import os, pathlib, subprocess, tempfile, unittest

class SlowTest(unittest.TestCase):
    def test_slow(self):
        with tempfile.TemporaryDirectory():
            process = subprocess.Popen(["sleep", "60"])
            pathlib.Path(os.environ["PID_DIR"], "unit").write_text(f"{os.getpid()} {process.pid} ")
            process.wait()
"""
# A step that ignores Ctrl-C and has to be ended by force.
STUBBORN_STEP = """#!/usr/bin/env bash
trap '' INT
mktemp -d "$TMPDIR/step.XXXXXX"
sleep 60 &
echo "$$ $! " > "$PID_DIR/step"
wait
"""


def exists(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


@unittest.skipIf(os.name == "nt" or not shutil.which("bash"), "needs Bash and process groups")
class CheckInterruptedTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo, self.pids, self.tmp = (self.root / name for name in ("repo", "pids", "tmp"))
        for directory in (self.repo / SCRIPTS, self.pids, self.tmp):
            directory.mkdir(parents=True)
        for name in ("check.sh", "run_tests.py"):
            shutil.copy2(REPO_DIR / SCRIPTS / name, self.repo / SCRIPTS / name)
        step = self.repo / SCRIPTS / "test.sh"
        step.write_text(STUBBORN_STEP, encoding="utf-8")
        step.chmod(0o755)
        tests = self.repo / "aims-development" / "tests"
        tests.mkdir()
        (tests / "__init__.py").touch()
        (tests / "test_slow.py").write_text(SLOW_TEST, encoding="utf-8")
        # On a computer with one core, check.sh would run the steps one after another.
        getconf = self.root / "bin" / "getconf"
        getconf.parent.mkdir()
        getconf.write_text("#!/bin/sh\necho 4\n", encoding="utf-8")
        getconf.chmod(0o755)

    def started(self):
        """Return the process IDs of both steps, or None until both have started."""
        texts = [path.read_text(encoding="utf-8") for path in self.pids.iterdir()]
        if len(texts) < 2 or not all(text.rstrip("\n").endswith(" ") for text in texts):
            return None
        return [int(pid) for text in texts for pid in text.split()]

    def wait_for(self, condition, seconds):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if result := condition():
                return result
            time.sleep(0.05)
        return condition()

    def test_leaves_no_processes_and_no_files(self):
        env = os.environ | {"PID_DIR": str(self.pids), "TMPDIR": str(self.tmp)}
        env["PATH"] = f"{self.root / 'bin'}{os.pathsep}{env['PATH']}"
        env.pop("AIMS_CHECK_SERIAL", None)
        # If a script runs the tests in the background, all new processes ignore Ctrl-C.
        # A handler in this process ends that: new processes then start with the default.
        old_handler = signal.signal(signal.SIGINT, signal.default_int_handler)
        self.addCleanup(signal.signal, signal.SIGINT, old_handler)
        # S603, S607: runs the copy of check.sh without a shell.
        check = subprocess.Popen(  # noqa: S603
            ["bash", str(SCRIPTS / "check.sh")],  # noqa: S607
            cwd=self.repo,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        self.addCleanup(check.wait)
        try:
            pids = self.wait_for(self.started, 30)
            self.assertTrue(pids, "the steps did not start")
            self.assertTrue(list(self.tmp.iterdir()))
            start = time.monotonic()
            os.killpg(check.pid, signal.SIGINT)  # like Ctrl-C
            self.assertEqual(check.wait(LIMIT), 130)
            left = LIMIT - (time.monotonic() - start)
            gone = self.wait_for(lambda: not any(map(exists, pids)), left)
            self.assertTrue(gone, "processes are left")
            self.assertEqual(list(self.tmp.iterdir()), [])
        finally:
            if check.poll() is None:
                os.killpg(check.pid, signal.SIGTERM)


if __name__ == "__main__":
    unittest.main()
