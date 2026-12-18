"""Tests for the setup commands of the generator (python3 -m generator init-input / generate)."""

import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from frontmatter import read

from generator import __version__
from generator.__main__ import main

GIT_ENV = {
    "GIT_AUTHOR_NAME": "Test",
    "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "Test",
    "GIT_COMMITTER_EMAIL": "test@example.com",
}
PROJECT = "Demo AIMS"


def git(directory, *args):
    # S603, S607: the tests call git with fixed arguments and without a shell; git is found
    # via PATH on purpose.
    return subprocess.run(  # noqa: S603
        ["git", *args],  # noqa: S607
        cwd=directory,
        check=True,
        capture_output=True,
        text=True,
    ).stdout


class SetupTest(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.dict(os.environ, GIT_ENV)
        patcher.start()
        self.addCleanup(patcher.stop)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        # The default locations are next to the generator; the tests use a temporary
        # directory instead, so that nothing is written next to the real generator.
        patcher = mock.patch("generator.__main__.DEFAULT_PARENT_DIR", self.tmp)
        patcher.start()
        self.addCleanup(patcher.stop)

    def run_main(self, *args):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main(list(args))
        return code, stdout.getvalue(), stderr.getvalue()

    def init(self, name, *options, project=PROJECT):
        return self.run_main("init-input", "--name", name, "--project", project, *options)

    def assertInputRepository(self, directory, name, project=PROJECT):
        data, body = read(directory / "organization.md")
        self.assertEqual(data["name"], name)
        self.assertEqual(data["project"], project)
        self.assertEqual(data["id"], "ORG")
        self.assertIn(f"# {name}", body)
        self.assertEqual(git(directory, "rev-list", "--count", "HEAD").strip(), "1")
        self.assertEqual(git(directory, "status", "--porcelain"), "")
        self.assertIn(__version__, git(directory, "log", "-1", "--format=%s"))

    def test_creates_the_input_repository_at_the_default_location(self):
        code, stdout, stderr = self.init("Demo GmbH")
        self.assertEqual(code, 0, stderr)
        directory = self.tmp / "demo-gmbh-aims-input"
        self.assertInputRepository(directory, "Demo GmbH")
        self.assertIn(
            f"Created the input repository of Demo GmbH, project {PROJECT}, in {directory}",
            stdout,
        )
        self.assertIn("Next steps", stdout)
        self.assertIn(f"generate --input {directory}", stdout)

    def test_creates_the_input_repository_at_an_explicit_location(self):
        directory = self.tmp / "somewhere" / "input"
        code, _, stderr = self.init(
            "  Müller & Söhne AG  ", "--dir", str(directory), project="  AIMS: Werk 2  "
        )
        self.assertEqual(code, 0, stderr)
        self.assertInputRepository(directory, "Müller & Söhne AG", project="AIMS: Werk 2")
        self.assertFalse((self.tmp / "muller-sohne-ag-aims-input").exists())

    def test_accepts_an_empty_directory(self):
        directory = self.tmp / "input"
        directory.mkdir()
        code, _, stderr = self.init("Demo", "--dir", str(directory))
        self.assertEqual(code, 0, stderr)
        self.assertInputRepository(directory, "Demo")

    def test_fails_on_an_existing_non_empty_directory(self):
        directory = self.tmp / "demo-aims-input"
        directory.mkdir()
        (directory / "existing.md").write_text("x", encoding="utf-8")
        code, _, stderr = self.init("Demo")
        self.assertEqual(code, 1)
        self.assertIn("error: directory exists and is not empty", stderr)
        self.assertEqual(os.listdir(directory), ["existing.md"])

    def test_fails_on_invalid_names(self):
        for name, message in (
            ("", "single, non-empty line"),
            ("   ", "single, non-empty line"),
            ("Demo\nkey: x", "single, non-empty line"),
            ("Demo\rGmbH", "single, non-empty line"),
            ("{Demo}", "cannot be stored in the front matter"),
            ("[Demo]", "cannot be stored in the front matter"),
            ("???", "cannot derive a directory name"),
        ):
            with self.subTest(name=name):
                code, _, stderr = self.init(name)
                self.assertEqual(code, 1)
                self.assertIn(message, stderr)
                self.assertTrue(stderr.startswith("error: "), stderr)
                self.assertEqual(os.listdir(self.tmp), [])

    def test_fails_on_invalid_project_names(self):
        for project, message in (
            ("", "project name must be a single, non-empty line"),
            ("AIMS\nkey: x", "project name must be a single, non-empty line"),
            ("{AIMS}", "project name '{AIMS}' cannot be stored in the front matter"),
            ("[AIMS]", "project name '[AIMS]' cannot be stored in the front matter"),
        ):
            with self.subTest(project=project):
                code, _, stderr = self.init("Demo", project=project)
                self.assertEqual(code, 1)
                self.assertTrue(stderr.startswith("error: "), stderr)
                self.assertIn(message, stderr)
                self.assertEqual(os.listdir(self.tmp), [])

    def test_requires_the_project_name(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exit:
            main(["init-input", "--name", "Demo"])
        self.assertEqual(exit.exception.code, 2)

    def test_generates_the_aims_at_the_default_location(self):
        code, _, stderr = self.init("Demo GmbH")
        self.assertEqual(code, 0, stderr)
        input_dir = self.tmp / "demo-gmbh-aims-input"
        code, stdout, stderr = self.run_main("generate", "--input", str(input_dir))
        self.assertEqual(code, 0, stderr)

        output_dir = self.tmp / "demo-gmbh-aims"
        data, _ = read(output_dir / "AGENTS.md")
        self.assertEqual(data["organization"], "Demo GmbH")
        self.assertEqual(git(output_dir, "rev-list", "--count", "HEAD").strip(), "1")
        self.assertIn(f"Generated the AIMS in {output_dir}", stdout)
        self.assertIn(f"git -C {input_dir} push", stdout)
        self.assertIn(f"git -C {output_dir} push", stdout)

    def test_generates_the_aims_at_explicit_locations(self):
        input_dir = self.tmp / "in"
        output_dir = self.tmp / "out"
        source = self.tmp / "iso"
        source.mkdir()
        code, _, stderr = self.init("Demo", "--dir", str(input_dir))
        self.assertEqual(code, 0, stderr)
        code, stdout, stderr = self.run_main(
            "generate",
            "--input",
            str(input_dir),
            "--output",
            str(output_dir),
            "--iso-source",
            str(source),
        )
        self.assertEqual(code, 0, stderr)
        data, _ = read(output_dir / "AGENTS.md")
        self.assertEqual(data["organization"], "Demo")
        self.assertEqual(data["iso_source"], str(source))
        self.assertFalse((self.tmp / "demo-aims").exists())
        self.assertIn(f"Generated the AIMS in {output_dir}", stdout)

    def test_generate_fails_on_an_existing_default_output(self):
        self.init("Demo")
        (self.tmp / "demo-aims").mkdir()
        (self.tmp / "demo-aims" / "x").write_text("x", encoding="utf-8")
        code, _, stderr = self.run_main("generate", "--input", str(self.tmp / "demo-aims-input"))
        self.assertEqual(code, 1)
        self.assertIn("error: directory exists and is not empty", stderr)

    def test_requires_a_command(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exit:
            main([])
        self.assertEqual(exit.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
