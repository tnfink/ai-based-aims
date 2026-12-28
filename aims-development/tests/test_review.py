"""Tests of the script that records reviews (scripts/review.py) in a temporary AIMS."""

import contextlib
import io
import tempfile
import unittest
from datetime import date
from pathlib import Path

import review
from frontmatter import read

TODAY = date(2027, 1, 31)
DOCUMENT = """---
id: {id}
title: {id}
owner: AI Officer
status: {status}
approval: yes
approvers: [AI Officer, Top management]
reviewed: {reviewed}
next_review: {next_review}
{more}---
# Title

status: draft
"""


class ReviewTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        self.policy = self.add(review.POLICY, more="review_interval_months: 1\n")
        self.active = self.add(
            "policy/active.md", status="active", reviewed="2026-02-01", next_review="2027-01-31"
        )

    def add(self, name, status="draft", reviewed="", next_review="", more=""):
        path = self.aims / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            DOCUMENT.format(
                id=path.stem, status=status, reviewed=reviewed, next_review=next_review, more=more
            ),
            encoding="utf-8",
        )
        return path

    def run_script(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = review.main([str(a) for a in argv], aims_dir=self.aims, today=TODAY)
        return code, out.getvalue(), err.getvalue()

    def texts(self):
        return {path: path.read_text(encoding="utf-8") for path in self.aims.rglob("*.md")}

    def assertRefused(self, message, *argv):
        before = self.texts()
        code, out, err = self.run_script("done", *argv)
        self.assertEqual((code, out), (1, ""))
        self.assertIn(message, err)
        self.assertEqual(self.texts(), before)

    def test_adds_months(self):
        for start, months, expected in (
            ("2027-01-31", 1, "2027-02-28"),
            ("2028-01-31", 1, "2028-02-29"),
            ("2028-02-29", 12, "2029-02-28"),
            ("2026-12-26", 12, "2027-12-26"),
            ("2026-08-31", 6, "2027-02-28"),
            ("2026-12-01", 1, "2027-01-01"),
            ("2026-01-15", 23, "2027-12-15"),
        ):
            with self.subTest(start=start, months=months):
                result = review.add_months(date.fromisoformat(start), months)
                self.assertEqual(result.isoformat(), expected)

    def test_records_a_review_of_several_documents(self):
        code, out, err = self.run_script("done", self.policy, self.active)
        self.assertEqual((code, err), (0, ""))
        self.assertIn("next review: 2027-02-28", out)
        for path in (self.policy, self.active):
            data, body = read(path)
            self.assertEqual(data["status"], "active")
            self.assertEqual(data["reviewed"], "2027-01-31")
            self.assertEqual(data["next_review"], "2027-02-28")
            self.assertEqual(body, "# Title\n\nstatus: draft\n")

    def test_accepts_an_earlier_review_and_an_earlier_next_review(self):
        options = ("--date", "2027-01-10", "--next-review", "2027-01-20")
        self.assertEqual(self.run_script("done", self.active, *options)[0], 0)
        data, _ = read(self.active)
        self.assertEqual((data["reviewed"], data["next_review"]), ("2027-01-10", "2027-01-20"))

    def test_refuses_invalid_input_and_changes_nothing(self):
        withdrawn = self.add("policy/withdrawn.md", status="withdrawn")
        report = self.add("reports/report.md")
        for message, *argv in (
            ("not a valid date", self.active, "--date", "31.01.2027"),
            ("not a valid date", self.active, "--date", "20270131"),
            ("not a valid date", self.active, "--next-review", "2027-02-30"),
            ("in the future", self.active, "--date", "2027-02-01"),
            ("the last review was later", self.active, "--date", "2026-01-01"),
            ("at the latest on 2027-02-28", self.active, "--next-review", "2027-03-01"),
            ("must be after 2027-01-31", self.active, "--next-review", "2027-01-31"),
            ("not 'withdrawn'", self.active, withdrawn),
            ("not a document", self.active, report),
            ("not a document", self.active, self.aims / "policy" / "missing.md"),
        ):
            with self.subTest(message=message, argv=argv[1:]):
                self.assertRefused(message, *argv)

    def test_the_next_review_of_an_exception_is_at_the_latest_its_end(self):
        for name, end, expected in (
            ("short", "2027-02-10", "2027-02-10"),
            ("long", "2027-12-31", "2027-02-28"),
            ("today", "2027-01-31", "2027-01-31"),
        ):
            with self.subTest(exception=name):
                path = self.add(f"registers/exceptions/{name}.md", more=f"end: {end}\n")
                code, out, err = self.run_script("done", path, self.active)
                self.assertEqual((code, err), (0, ""))
                self.assertIn(f"exceptions/{name}.md: next review: {expected}\n", out)
                self.assertIn("policy/active.md: next review: 2027-02-28\n", out)
                self.assertEqual(read(path)[0]["next_review"], expected)

    def test_refuses_the_review_of_an_exception_that_has_ended(self):
        ended = self.add("registers/exceptions/ended.md", more="end: 2027-01-30\n")
        self.assertRefused("has ended on 2027-01-30", self.active, ended)
        self.assertRefused("has ended on 2027-01-30", ended, "--date", "2027-01-20")
        invalid = self.add("registers/exceptions/invalid.md", more="end: soon\n")
        self.assertRefused("not a valid date", invalid)

    def test_an_exception_is_due_on_its_end_until_it_is_withdrawn(self):
        name = "registers/exceptions/ends.md"
        for end, status, due in (
            ("2027-02-01", "active", False),
            ("2027-01-31", "active", True),
            ("2027-01-30", "active", True),
            ("2027-01-30", "withdrawn", False),
        ):
            with self.subTest(end=end, status=status):
                self.add(name, status=status, next_review=end, more=f"end: {end}\n")
                self.assertEqual(name in self.run_script("due")[1], due)

    def test_the_next_review_of_an_objective_is_its_due_date_until_it_has_come(self):
        for name, due, expected in (
            ("soon", "2027-02-10", "2027-02-10"),
            ("later", "2027-12-31", "2027-02-28"),
            ("today", "2027-01-31", "2027-02-28"),
            ("overdue", "2026-12-31", "2027-02-28"),
        ):
            with self.subTest(objective=name):
                path = self.add(f"registers/objectives/{name}.md", more=f"due: {due}\n")
                code, _, err = self.run_script("done", path)
                self.assertEqual((code, err), (0, ""))
                self.assertEqual(read(path)[0]["next_review"], expected)

    def test_an_objective_is_due_on_its_due_date_until_it_is_withdrawn(self):
        name = "registers/objectives/due.md"
        for status, due in (("active", True), ("withdrawn", False)):
            with self.subTest(status=status):
                self.add(name, status=status, next_review="2027-01-31", more="due: 2027-01-31\n")
                self.assertEqual(name in self.run_script("due")[1], due)

    def test_needs_a_review_interval(self):
        for value in ("", "0", "every 6 months", "[6]"):
            with self.subTest(value=value):
                self.add(review.POLICY, more=f"review_interval_months: {value}\n")
                self.assertRefused("not a whole number of months", self.active)

    def test_lists_the_documents_due(self):
        self.add("policy/later.md", status="active", next_review="2027-02-01")
        self.add("policy/withdrawn.md", status="withdrawn")
        code, out, _ = self.run_script("due")
        self.assertEqual(code, 0)
        self.assertEqual(
            [line.split(" | ")[0] for line in out.splitlines()[2:]],
            ["| policy/active.md", f"| {review.POLICY}"],
        )
        self.assertIn("| yes | AI Officer, Top management | 2027-01-31 |", out)
        self.run_script("done", self.policy, self.active)
        self.assertEqual(self.run_script("due")[1], "No document is due for review.\n")


if __name__ == "__main__":
    unittest.main()
