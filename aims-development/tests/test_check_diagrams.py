"""Tests of the check of the Mermaid diagrams (aims-development/scripts/check_diagrams.py).

A small script replaces mermaidx, so that the tests run without it, also on Windows.
"""

import contextlib
import io
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

import check_diagrams

# Behaves like mermaidx 0.11.4: a picture, or a traceback if the diagram contains "broken".
STUB = """\
import sys
if sys.argv[1:] != ["-i", "-", "-f", "svg"]:
    sys.exit("unexpected arguments")
source = sys.stdin.buffer.read().decode("utf-8")
if "strange" in source:
    sys.exit("another message")
if "broken" in source:
    raise RuntimeError("Mermaid rendering failed: Error: Parse error on line 2:\\n" + source)
print("<svg/>")
"""
VALID = "```mermaid\nflowchart TD\n  A --> B\n```\n"
BROKEN = "```mermaid\nflowchart TD\n  broken\n```\n"


class CheckDiagramsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "repo"
        self.repo.mkdir()
        self.stub = Path(tmp.name) / "stub.py"
        self.stub.write_text(STUB, encoding="utf-8")
        # S603, S607: a fixed command without a shell; git is found via PATH on purpose.
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)  # noqa: S603, S607

    def write(self, name, text):
        (self.repo / name).write_text(text, encoding="utf-8")

    def run_check(self, command=None):
        """Return the exit code, the standard output and the standard error output."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = check_diagrams.main(self.repo, command or (sys.executable, str(self.stub)))
        return code, out.getvalue(), err.getvalue()

    def test_accepts_valid_diagrams(self):
        self.write("a.md", f"# Title\n\n{VALID}")
        self.write("b.md", VALID.replace("A", "Prüfung"))
        self.assertEqual(self.run_check(), (0, "2 diagrams checked, 0 with errors.\n", ""))

    def test_reports_file_line_and_message_of_every_error(self):
        indented = textwrap.indent(BROKEN, "   ")
        self.write("a.md", f"# Title\n\n{BROKEN}\n{VALID}\n1. Step\n\n{indented}")
        self.write("b.md", BROKEN)
        code, out, err = self.run_check()
        self.assertEqual((code, err), (1, ""))
        for place in ("a.md:3", "a.md:15", "b.md:1"):
            with self.subTest(place=place):
                self.assertIn(
                    f"{place}: error in the diagram:\n    Error: Parse error on line 2:\n"
                    "    flowchart TD\n      broken\n",
                    out,
                )
        self.assertTrue(out.endswith("\n4 diagrams checked, 3 with errors.\n"))
        self.assertNotIn("Traceback", out)

    def test_shows_an_unknown_error_completely(self):
        self.write("a.md", VALID.replace("A", "strange"))
        code, out, _ = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("    another message\n", out)

    def test_ignores_blocks_that_are_no_diagrams(self):
        self.write("a.md", f"````markdown\n{BROKEN}````\n\n~~~text\n{BROKEN}~~~\n")
        self.write("b.md", "```bash\nbroken\n```\n\nThe text ```mermaid broken``` is inline.\n")
        self.write("c.txt", BROKEN)
        self.write(".gitignore", "ignored.md\n")
        self.write("ignored.md", BROKEN)
        self.assertEqual(self.run_check(), (0, "0 diagrams checked, 0 with errors.\n", ""))

    def test_finds_all_kinds_of_fences(self):
        text = "~~~ mermaid\nA\n```\n~~~~\n\n````mermaid title\nB\n````\n\n```mermaid\nC\n"
        found = [(d.line, d.source) for d in check_diagrams.diagrams_in("a.md", text)]
        self.assertEqual(found, [(1, "A\n```\n"), (6, "B\n"), (10, "C\n")])

    def test_needs_mermaidx_only_for_diagrams(self):
        missing = ("a-command-that-does-not-exist",)
        self.write("a.md", "# Title\n")
        self.assertEqual(self.run_check(missing)[0], 0)
        self.write("a.md", VALID)
        code, out, err = self.run_check(missing)
        self.assertEqual((code, out), (2, ""))
        self.assertIn("mermaidx is missing. Install it, e.g. with `pipx install mermaidx==", err)


if __name__ == "__main__":
    unittest.main()
