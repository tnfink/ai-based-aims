"""Base class of the tests that run the setup scripts in a temporary copy of this repository."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.aims_documents import REPO_DIR

INIT_SCRIPT = "setup/scripts/init_aims.py"
CHECK_TOOLS = ("bash", "python3", "ruff", "mermaidx")
HAS_CHECK_TOOLS = all(shutil.which(tool) for tool in CHECK_TOOLS)


class TemplateCopyTest(unittest.TestCase):
    """Gives every test its own committed copy of the working tree in self.aims.

    The copy is created once per class (see prepare) and duplicated for every test.
    """

    # These tests are slow: aims-development/scripts/run_tests.py runs each in its own process.
    run_alone = True

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.source = Path(tmp.name).resolve()
        cls.use(cls, cls.source)
        # A Git configuration independent of the developer's, without the automatic maintenance: it
        # runs in the background after a commit and deletes files while a test copies them.
        cls.config.write_text(
            "[user]\n\tname = Test\n\temail = test@example.com\n"
            "[maintenance]\n\tauto = false\n[gc]\n\tauto = 0\n",
            "utf-8",
        )
        cls.prepare()

    @classmethod
    def prepare(cls):
        """Create the repository in cls.aims from the files of the working tree."""
        # Including uncommitted files, so that they are tested too.
        files = run(
            cls, "git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", cwd=REPO_DIR
        ).stdout
        for name in filter(None, files.split("\0")):
            source, target = REPO_DIR / name, cls.aims / name
            if source.is_symlink() or source.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target, follow_symlinks=False)
        for args in (
            ("init", "-q"),
            ("remote", "add", "origin", "https://example.com/template.git"),
            ("add", "-A"),
            ("commit", "-q", "-m", "First"),
            ("commit", "-q", "--allow-empty", "-m", "Second"),
        ):
            run(cls, "git", *args).check_returncode()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        directory = Path(tmp.name).resolve()
        shutil.copytree(self.source, directory, symlinks=True, dirs_exist_ok=True)
        self.use(directory)

    def use(self, directory):
        """Use the repository and the Git configuration in DIRECTORY."""
        self.aims = directory / "aims"
        self.config = directory / "gitconfig"
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env |= {"HOME": str(directory), "XDG_CONFIG_HOME": str(directory)}
        self.env |= {"GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": str(self.config)}

    def run_command(self, *args, cwd=None, stdin=""):
        return run(self, *args, cwd=cwd, stdin=stdin)

    def git(self, *args):
        result = self.run_command("git", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def init(self, answer, *args):
        return self.run_command(sys.executable, INIT_SCRIPT, *args, stdin=answer)


def run(test, *args, cwd=None, stdin=""):
    """Run a command in the repository and environment of TEST (a test or its class)."""
    # S603: the tests run git and the scripts with fixed arguments and without a shell.
    return subprocess.run(  # noqa: S603
        args,
        cwd=cwd or test.aims,
        env=test.env,
        input=stdin,
        capture_output=True,
        encoding="utf-8",
    )
