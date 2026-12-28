"""Tests of the report runner of the AIMS (scripts/reports.py)."""

import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path

import reports
from frontmatter import parse

REVIEWS = "reports/reviews.md"


def document(doc_id, title, next_review="", reviewed="", status="active", owner="AI Officer"):
    """Return the text of an AIMS document with the meta information of architecture topic 3."""
    return (
        f"---\nid: {doc_id}\ntype: policy\ntitle: {title}\niso: []\nowner: {owner}\n"
        f"status: {status}\napproval: no\nreviewed: {reviewed}\nnext_review: {next_review}\n"
        f"---\n# {title}\n"
    )


class ReportRunnerTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)

    def write(self, path, text):
        file = self.aims / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")

    def run_reports(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = reports.main(list(argv), aims_dir=self.aims)
        return code, err.getvalue()

    def rows(self):
        """Return the table rows of the review report as lists of cells."""
        text = (self.aims / REVIEWS).read_text(encoding="utf-8")
        lines = [line for line in text.splitlines() if line.startswith("| ")]
        return [[cell.strip() for cell in line.strip()[1:-1].split("|")] for line in lines[1:]]

    def write_sample(self):
        self.write("policy/future.md", document("POL-0001", "Future", "2027-06-01", "2026-06-01"))
        self.write("policy/past.md", document("POL-0002", "Past", "2025-01-15"))
        self.write("processes/b/first.md", document("PROC-0002", "First B"))
        self.write("processes/a/first.md", document("PROC-0001", "First A"))
        self.write("registers/same.md", document("REG-0001", "Same date", "2025-01-15"))
        self.write("policy/old.md", document("POL-0003", "Old", "2024-01-01", status="withdrawn"))
        self.write("policy/draft.md", document("POL-0004", "Draft", "2026-01-01", status="draft"))
        self.write("AGENTS.md", "---\nid: AIMS\ntype: aims\n---\n# AIMS\n")
        self.write("CLAUDE.md", "@AGENTS.md\n")
        self.write("reports/other.md", document("REP-0009", "Other report"))

    def test_lists_documents_sorted_by_next_review(self):
        self.write_sample()
        self.assertEqual(self.run_reports(), (0, ""))
        rows = self.rows()
        self.assertEqual(
            [row[0] for row in rows],
            [
                "first review due",
                "first review due",
                "2025-01-15",
                "2025-01-15",
                "2026-01-01",
                "2027-06-01",
            ],
        )
        documents = [row[1] for row in rows]
        # Same date: sorted by path; drafts are listed, withdrawn documents and documents
        # without next_review (AGENTS.md) or in reports/ are not.
        self.assertEqual(
            documents,
            [
                "[First A](../processes/a/first.md) (PROC-0001)",
                "[First B](../processes/b/first.md) (PROC-0002)",
                "[Past](../policy/past.md) (POL-0002)",
                "[Same date](../registers/same.md) (REG-0001)",
                "[Draft](../policy/draft.md) (POL-0004)",
                "[Future](../policy/future.md) (POL-0001)",
            ],
        )
        self.assertEqual(rows[-1][2:], ["AI Officer", "2026-06-01"])

    def test_report_has_the_meta_information_and_states_that_it_is_generated(self):
        self.write_sample()
        self.run_reports()
        data, body = parse((self.aims / REVIEWS).read_text(encoding="utf-8"))
        self.assertEqual(data["id"], "REP-0001")
        self.assertEqual(data["owner"], "AI Officer")
        self.assertIn("do not\n> edit this file by hand", body)
        self.assertNotIn("overdue", body.lower())

    def test_lists_no_document_in_an_empty_aims(self):
        self.assertEqual(self.run_reports(), (0, ""))
        self.assertEqual(self.rows(), [["", "No document needs a review.", "", ""]])

    def test_is_deterministic_and_does_not_rewrite_an_unchanged_report(self):
        self.write_sample()
        self.run_reports()
        path = self.aims / REVIEWS
        first = path.read_text(encoding="utf-8")
        # Set the modification time into the past: a rewrite would change it.
        stamp = path.stat().st_mtime_ns - 1_000_000_000
        os.utime(path, ns=(stamp, stamp))
        self.assertEqual(self.run_reports(), (0, ""))
        self.assertEqual(path.read_text(encoding="utf-8"), first)
        self.assertEqual(path.stat().st_mtime_ns, stamp, "an unchanged report was rewritten")

    def test_check_reports_an_outdated_report(self):
        self.write_sample()
        code, err = self.run_reports("--check")
        self.assertEqual(code, 1)
        self.assertIn(f"outdated: {REVIEWS}", err)
        self.assertFalse((self.aims / REVIEWS).exists(), "--check must not write")

        self.run_reports()
        self.assertEqual(self.run_reports("--check"), (0, ""))

        self.write("policy/past.md", document("POL-0002", "Past", "2026-03-01"))
        code, err = self.run_reports("--check")
        self.assertEqual(code, 1)
        self.assertIn(f"outdated: {REVIEWS}", err)

    def test_reports_an_invalid_date(self):
        self.write("policy/bad.md", document("POL-0001", "Bad", "next year"))
        code, err = self.run_reports()
        self.assertEqual(code, 2)
        self.assertIn("policy/bad.md: 'next_review' is not a date", err)

    def test_reports_an_invalid_front_matter(self):
        self.write("policy/bad.md", "---\nid: POL-0001\n  indented: x\n---\n")
        code, err = self.run_reports()
        self.assertEqual(code, 2)
        self.assertIn("policy/bad.md", err)

    def test_excludes_the_excluded_directories(self):
        for directory in ("aims-development", "issues", "reports", "setup", "templates"):
            self.assertIn(directory, reports.EXCLUDED_DIRS)
            self.write(f"{directory}/x.md", document("REP-0002", "X"))
        self.write(".hidden/y.md", document("POL-0009", "Y"))
        self.assertEqual(reports.input_files(self.aims, "**/*.md"), [])


if __name__ == "__main__":
    unittest.main()
