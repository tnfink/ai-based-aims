"""Tests of the initialization script setup/scripts/init_aims.py.

Every test runs the script in a temporary copy of this repository, never in the repository
itself. The initialization removes this file, so scripts/check.sh can run in the new AIMS
without calling these tests again.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import init_aims
from tests.aims_documents import REPO_DIR

SCRIPT = "setup/scripts/init_aims.py"
CHECK_TOOLS = ("bash", "python3", "ruff")


class InitAimsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name).resolve() / "aims"
        # A Git configuration independent of the developer's.
        self.config = Path(tmp.name) / "gitconfig"
        self.config.write_text("[user]\n\tname = Test\n\temail = test@example.com\n", "utf-8")
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env |= {"HOME": tmp.name, "XDG_CONFIG_HOME": tmp.name, "GIT_CONFIG_NOSYSTEM": "1"}
        self.env["GIT_CONFIG_GLOBAL"] = str(self.config)

        # The files of the working tree, so that uncommitted changes are tested too.
        files = self.run_command(
            "git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", cwd=REPO_DIR
        ).stdout
        for name in filter(None, files.split("\0")):
            source, target = REPO_DIR / name, self.aims / name
            if source.is_symlink() or source.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target, follow_symlinks=False)
        self.git("init", "-q")
        self.git("remote", "add", "origin", "https://example.com/template.git")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "First")
        self.git("commit", "-q", "--allow-empty", "-m", "Second")

    def run_command(self, *args, cwd=None, stdin=""):
        # S603: the tests run git and the scripts with fixed arguments and without a shell.
        return subprocess.run(  # noqa: S603
            args,
            cwd=cwd or self.aims,
            env=self.env,
            input=stdin,
            capture_output=True,
            encoding="utf-8",
        )

    def git(self, *args):
        result = self.run_command("git", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def init(self, answer, *args):
        return self.run_command(sys.executable, SCRIPT, *args, stdin=answer)

    def assertRefused(self, message, answer="yes\n"):
        """Check that the script fails with MESSAGE and changes nothing."""

        def snapshot():
            return (
                self.git("rev-parse", "HEAD"),
                self.git("status", "--porcelain"),
                self.git("remote"),
                (self.aims / "AGENTS.md").read_text(encoding="utf-8"),
            )

        before = snapshot()
        result = self.init(answer)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(message, result.stdout + result.stderr)
        self.assertEqual(snapshot(), before)

    def test_every_template_only_entry_matches_a_path(self):
        for pattern in init_aims.TEMPLATE_ONLY_FILES:
            with self.subTest(pattern=pattern):
                self.assertTrue(list(REPO_DIR.glob(pattern)))

    def test_starter_architecture_keeps_the_topic_numbers(self):
        def numbers(path):
            lines = path.read_text(encoding="utf-8").splitlines()
            return [line.split()[1] for line in lines if line[:4].strip("# ").isdigit()]

        expected = numbers(REPO_DIR / "doc" / "architecture.md")
        self.assertIn("12.", expected)
        self.assertEqual(numbers(REPO_DIR / "setup/starter/doc/architecture.md"), expected)

    def test_refuses_another_state(self):
        path = self.aims / "AGENTS.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("aims_state: template-development", "aims_state: in-setup"))
        self.git("commit", "-q", "-a", "-m", "State")
        self.assertRefused("the state is 'in-setup'")

    def test_refuses_uncommitted_changes(self):
        (self.aims / "new.txt").touch()
        self.assertRefused("uncommitted changes")

    def test_refuses_a_missing_git_identity(self):
        # An identity in the repository's own configuration is deleted with the history.
        self.git("config", "user.name", "Local")
        self.git("config", "user.email", "local@example.com")
        self.config.write_text("[user]\n\tname = Test\n", encoding="utf-8")
        self.assertRefused("no Git email is set")
        self.config.write_text("[user]\n\temail = test@example.com\n", encoding="utf-8")
        self.assertRefused("no Git name is set")

    def test_aborts_without_the_confirmation(self):
        for answer in ("", "\n", "no\n", "y\n", "YES\n"):
            with self.subTest(answer=answer):
                self.assertRefused("Aborted, nothing was changed.", answer)

    def test_has_no_options(self):
        self.assertEqual(self.init("yes\n", "--yes").returncode, 1)
        self.assertEqual(self.git("rev-list", "--count", "HEAD"), "2")

    @unittest.skipIf(os.name == "nt", "file permissions differ on Windows")
    def test_keeps_the_history_if_the_commit_fails(self):
        hook = self.aims / ".githooks" / "pre-commit"
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        self.git("commit", "-q", "-a", "-m", "Failing hook")
        head = self.git("rev-parse", "HEAD")
        result = self.init("yes\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("git reset --hard", result.stderr)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.git("remote"), "origin")
        self.git("reset", "-q", "--hard")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_initializes_the_aims(self):
        result = self.init("yes\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("(2 commits)", result.stdout)
        self.assertIn("git remote add origin <URL>", result.stdout)

        self.assertEqual(self.git("rev-list", "--all", "--count"), "1")
        self.assertEqual(self.git("remote"), "")
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("config", "core.hooksPath"), ".githooks")
        self.assertFalse((self.aims / init_aims.OLD_GIT_DIR).exists())

        agents = (self.aims / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("\naims_state: initialized\n", agents)
        self.assertIn(init_aims.ABOUT, agents)
        self.assertNotIn("This is the project **aica-ai-ms**", agents)
        self.assertIn("\n## Operating the AIMS\n", agents)

        left = {
            path.relative_to(self.aims).as_posix()
            for pattern in init_aims.TEMPLATE_ONLY_FILES
            for path in self.aims.glob(pattern)
        }
        self.assertEqual(left, set(init_aims.STARTER_FILES) - {"README.md"})
        for name in init_aims.STARTER_FILES:
            starter = (REPO_DIR / init_aims.STARTER_DIR / name).read_bytes()
            self.assertEqual((self.aims / name).read_bytes(), starter, name)

        if all(shutil.which(tool) for tool in CHECK_TOOLS):
            check = self.run_command("bash", "scripts/check.sh")
            self.assertEqual(check.returncode, 0, check.stdout + check.stderr)
            self.assertIn("OK    State of the AIMS", check.stdout)


if __name__ == "__main__":
    unittest.main()
