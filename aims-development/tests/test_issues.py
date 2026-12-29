"""Tests of the script of the issue tracker (scripts/issues.py) in a temporary AIMS."""

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import issues
import reports
import review
from frontmatter import read
from tests.aims_documents import REPO_DIR

TITLE = 'Bewerber über KI informieren: \\1 "neu"'
BODY = """\

## Description

The entry says: übersetzen.

```markdown
## History
```

## Acceptance criteria

- [ ] Applicants are told.
"""


class IssuesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        self.body = self.aims / "body.txt"

    def run_script(self, *argv, script=issues):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = script.main(list(argv), aims_dir=self.aims)
            except SystemExit as error:
                code = error.code
        return code, out.getvalue(), err.getvalue()

    def new(self, title=TITLE, *options, body=BODY):
        self.body.write_text(body, encoding="utf-8")
        return self.run_script("new", title, "--body", str(self.body), *options)

    def create(self, *args):
        code, out, err = self.new(*args)
        self.assertEqual((code, err), (0, ""))
        return self.aims / out.strip()

    def texts(self):
        return {p.name: p.read_text(encoding="utf-8") for p in self.aims.glob("issues/*")}

    def assertRefused(self, message, result, before):
        code, out, err = result
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertIn(message, err)
        self.assertEqual(self.texts(), before)

    def test_creates_a_complete_issue(self):
        first = self.create()
        self.assertEqual(first.name, "ISSUE-0001-bewerber-ueber-ki-informieren-1-neu.md")
        data, body = read(first)
        self.assertEqual(
            data,
            {
                "id": "ISSUE-0001",
                "type": "issue",
                "title": TITLE,
                "state": "open",
                "responsible": "",
                "link": "",
                "dependencies": [],
                "due": "",
            },
        )
        self.assertTrue(body.startswith(f"# ISSUE-0001: {TITLE}\n\n## Description\n"))
        self.assertIn(BODY.strip(), body)
        self.assertRegex(
            body,
            r"\n## History\n\n.*\n.*\n\| \d{4}-\d\d-\d\dT\d\d:\d\d[+-]\d{4} \| open  \| .*\|\n$",
        )
        self.assertNotRegex(first.read_text(encoding="utf-8"), r"(?m) $")

        options = ("--responsible", "Head of HR", "--link", "https://example.com/1", "--deps", "1")
        data, _ = read(self.create("???", *options))
        self.assertEqual(data["id"], "ISSUE-0002")
        self.assertEqual(data["responsible"], "Head of HR")
        self.assertEqual(data["link"], "https://example.com/1")
        self.assertEqual(data["dependencies"], ["ISSUE-0001"])
        self.assertIn("ISSUE-0002.md", self.texts())
        self.assertEqual(self.run_script("check"), (0, "", ""))

        first.unlink()
        self.assertEqual(read(self.create("Third"))[0]["id"], "ISSUE-0003")

    def test_the_file_name_contains_a_readable_short_name(self):
        path = self.create("Prüfung der Größe")
        self.assertEqual(path.name, "ISSUE-0001-pruefung-der-groesse.md")
        old = path.rename(path.with_name("ISSUE-0001-pr-fung-der-gr-e.md"))
        self.assertTrue(old.is_file())
        self.assertEqual(self.run_script("check"), (0, "", ""))

    def test_the_due_date_is_optional(self):
        path = self.create("Dated", "--due", "2027-02-28")
        self.assertEqual(read(path)[0]["due"], "2027-02-28")
        self.assertEqual(self.run_script("check"), (0, "", ""))
        # Issues created before the due date was introduced do not have the key.
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("due: 2027-02-28\n", ""), encoding="utf-8")
        self.assertEqual(self.run_script("check"), (0, "", ""))

    def test_reads_the_body_from_the_standard_input(self):
        with mock.patch("sys.stdin", io.StringIO(BODY)):
            code, out, _ = self.run_script("new", "From stdin", "--body", "-")
        self.assertEqual((code, out), (0, "issues/ISSUE-0001-from-stdin.md\n"))

    def test_refuses_invalid_input(self):
        self.create()
        before = self.texts()
        criteria = "## Acceptance criteria\n\n- [ ] Done.\n"
        for message, args, body in (
            ("the title is missing", (" ",), BODY),
            ("the title must not contain line breaks", ("a\nb",), BODY),
            ("invalid value", ("[a",), BODY),
            ("cannot be stored", ("[a]",), BODY),
            ("issue ISSUE-0009 not found", ("T", "--deps", "1,ISSUE-0009"), BODY),
            ("invalid issue ID 'x'", ("T", "--deps", "x"), BODY),
            ("--due is not a valid date", ("T", "--due", "2027-02-30"), BODY),
            ("--due is not a valid date", ("T", "--due", "20270228"), BODY),
            ('"## Description" is missing', ("T",), criteria),
            ('"## Acceptance criteria" is missing', ("T",), "## Description\n\nText\n"),
            ('"Description" is empty', ("T",), f"## Description\n\n{criteria}"),
            ("more than once", ("T",), f"{BODY}\n{criteria}"),
            ("no acceptance criterion", ("T",), BODY.replace("- [ ]", "-")),
            ("before the first section", ("T",), f"Text\n{BODY}"),
            ("before the first section", ("T",), "Text\n"),
            ('"History" is added by the script', ("T",), f"{BODY}\n## History\n\nx\n"),
            ("code block is not closed", ("T",), f"{BODY}\n```\n"),
        ):
            with self.subTest(message=message):
                self.assertRefused(message, self.new(*args, body=body), before)
        self.assertRefused("no.txt", self.run_script("new", "T", "--body", "no.txt"), before)
        self.assertRefused("--body", self.run_script("new", "T"), before)

    def test_changes_the_state_and_records_it(self):
        path = self.create()
        text = path.read_text(encoding="utf-8")
        for args, change in (
            (("ISSUE-0001", "waiting", "Für später"), "ISSUE-0001: open -> waiting\n"),
            (("1", "done"), "ISSUE-0001: waiting -> done\n"),
        ):
            self.assertEqual(self.run_script("status", *args), (0, change, ""))
        lines = path.read_text(encoding="utf-8").splitlines()
        self.assertRegex(lines[-2], r"^\| \S+ \| waiting \| Für später \|$")
        self.assertRegex(lines[-1], r"^\| \S+ \| done \|  \|$")
        # Nothing else has changed.
        self.assertEqual(
            "\n".join(lines[:-2]) + "\n", text.replace("\nstate: open\n", "\nstate: done\n")
        )
        self.assertEqual(self.run_script("check"), (0, "", ""))

        before = self.texts()
        for message, args in (
            ("reason is required for 'waiting'", ("1", "waiting")),
            ("reason is required for 'aborted'", ("1", "aborted", " ")),
            ("invalid choice: 'closed'", ("1", "closed")),
            ("already has the state 'done'", ("1", "done")),
            ("must not contain '|'", ("1", "open", "a | b")),
            ("line breaks", ("1", "open", "a\nb")),
            ("ISSUE-0002 not found", ("2", "done")),
        ):
            with self.subTest(message=message):
                self.assertRefused(message, self.run_script("status", *args), before)

    def test_refuses_to_change_a_damaged_issue(self):
        path = self.create()
        text = path.read_text(encoding="utf-8")
        for message, old in (("no table", "\n|"), ("'state' is missing", "state: open\n")):
            with self.subTest(message=message):
                path.write_text(text.replace(old, "\n"), encoding="utf-8")
                before = self.texts()
                self.assertRefused(message, self.run_script("status", "1", "done"), before)

    def test_lists_the_issues(self):
        self.assertEqual(self.run_script("list"), (0, "There are no issues.\n", ""))
        self.create("First", "--responsible", "Head of HR")
        self.create("Second")
        self.run_script("status", "2", "in-work")
        header = "ID           STATE     RESPONSIBLE   SHORT DESCRIPTION"
        first = "ISSUE-0001   open      Head of HR    First"
        second = "ISSUE-0002   in-work   -             Second"
        self.assertEqual(self.run_script("list")[1].splitlines(), [header, first, second])
        self.assertIn("Second", self.run_script("list", "in-work")[1])
        self.assertNotIn("First", self.run_script("list", "in-work")[1])
        self.assertIn("No issue has the state 'done'", self.run_script("list", "done")[1])
        self.assertEqual(self.run_script("list", "closed")[0], 2)

    def test_check_finds_all_errors(self):
        path = self.create()
        text = path.read_text(encoding="utf-8")
        for message, old, new in (
            ("the ID 'ISSUE-0002' does not match", "\nid: ISSUE-0001", "\nid: ISSUE-0002"),
            ("the heading is not", "# ISSUE-0001:", "# ISSUE-0002:"),
            ("the key 'link' is missing", "\nlink:", ""),
            ("'closed' is not one of", "state: open", "state: closed"),
            ("'type' is not 'issue'", "type: issue", "type: task"),
            ("'ISSUE-0009' does not exist", "dependencies: []", "dependencies: [ISSUE-0009]"),
            ("'due' is not a valid date", "\ndue:", "\ndue: soon"),
            ("must be a list", "dependencies: []", "dependencies: none"),
            ('"Description" is missing', "## Description", "## Text"),
            ('"Acceptance criteria" is missing', "## Acceptance criteria", "## Text"),
            ('"History" is missing', "\n## History\n\n|", "\n## Text\n\n|"),
            ("cannot be read", "---\nid", "id"),
            ("code block is not closed", "```\n\n", "\n"),
        ):
            with self.subTest(message=message):
                self.assertEqual(text.count(old), 1, old)
                path.write_text(text.replace(old, new), encoding="utf-8")
                code, _, err = self.run_script("check")
                self.assertEqual(code, 1)
                self.assertIn(f"issues/{path.name}: ", err)
                self.assertIn(message, err)

        path.write_text(text, encoding="utf-8")
        path.with_name("ISSUE-0001-copy.md").write_text(text, encoding="utf-8")
        path.with_name("other.md").write_text(text, encoding="utf-8")
        code, _, err = self.run_script("check")
        self.assertEqual(code, 1)
        self.assertIn("the ID 'ISSUE-0001' is used 2 times", err)
        self.assertIn("issues/other.md: the file name is not", err)

    def test_issues_are_not_reviewed(self):
        path = self.create()
        text = path.read_text(encoding="utf-8")
        # Even with the key of a reviewed document.
        path.write_text(text.replace("\nlink:", "\nlink:\nnext_review:"), encoding="utf-8")
        self.assertEqual(self.run_script(script=reports)[0], 0)
        report = (self.aims / "reports/reviews.md").read_text(encoding="utf-8")
        self.assertNotIn("ISSUE-", report)
        due = self.run_script("due", script=review)
        self.assertEqual(due, (0, "No document is due for review.\n", ""))

    def test_help_explains_all_commands_with_an_example(self):
        code, out, _ = self.run_script("--help")
        self.assertEqual(code, 0)
        for text in ("list", "new", "status", "check", "Example:", *issues.STATES):
            self.assertIn(text, out)

    def test_uses_utf8_on_every_system(self):
        # S603: the test runs the script with fixed arguments.
        result = subprocess.run(  # noqa: S603
            [sys.executable, "scripts/issues.py", "status", "Größe", "done"],
            cwd=REPO_DIR,
            capture_output=True,
        )
        self.assertIn("Größe", result.stderr.decode("utf-8"))


class IssuesOfTheAimsTest(unittest.TestCase):
    def test_the_issues_of_the_aims_are_well_formed(self):
        self.assertEqual(issues.check_issues(REPO_DIR), [])


if __name__ == "__main__":
    unittest.main()
