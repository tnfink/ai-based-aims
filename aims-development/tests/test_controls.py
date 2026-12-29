"""Tests of the statement of applicability: its check (scripts/controls.py), review and report.

Every test works in a temporary copy of the statement and the map, in which all controls of Annex A
are included, A.7.3 is excluded and ORG.1 is an additional control.
"""

import contextlib
import io
import re
import tempfile
import unittest
from datetime import date
from pathlib import Path

import controls
import reports
import review
from frontmatter import read
from tests.aims_documents import REPO_DIR

TODAY = date(2027, 1, 31)
TOPIC = "ORG.1 Approval of prompts"
LINK = "[P](roles.md#a)"  # a reason with a relative link
RISK = """---
id: {id}
type: risk
title: Risk
status: {status}
controls: [A.6.2.4, ORG.1]
---
# Risk
"""


class ControlsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        self.write(review.POLICY, "---\nid: POL-0001\nreview_interval_months: 12\n---\n# P\n")
        head = (REPO_DIR / controls.STATEMENT).read_text(encoding="utf-8")
        head = re.sub(r"(?m)^(status|reviewed|next_review):.*$", r"\1:", head)
        head = head.replace("\nstatus:\n", "\nstatus: draft\n").split("\n## 3. ")[0]
        rows = "".join(f"| {c} Topic | included | Needed |\n" for c in controls.ANNEX_A)
        rows = rows.replace("A.7.3 Topic | included | Needed", "A.7.3 Topic | excluded | No")
        rows = rows.replace("A.2.2 Topic | included | Needed", "A.2.2 Topic | included | " + LINK)
        table = "| Control | Decision | Reason |\n|---|---|---|\n"
        additional = f"| {TOPIC} | included | RISK-0001 |\n"
        self.statement = self.write(
            controls.STATEMENT, f"{head}\n\n{table}{rows}\n## 4. More\n\n{table}{additional}"
        )
        table = "| Requirement | Status | Implementation |\n|---|---|---|\n"
        rows = "".join(f"| {c} Topic | open | |\n" for c in controls.ANNEX_A)
        rows = rows.replace("| A.2.2 Topic | open | |", "| A.2.2 Topic | partial | [S](skills/) |")
        self.map = self.write(
            controls.MAP,
            f"---\nid: MAP-0001\n---\n# Map\n\n{table}| 4.1 Context | open | |\n\n{table}{rows}\n"
            f"{table}| {TOPIC} | implemented | [Risks](registers/risks/x.md) |\n",
        )

    def write(self, name, text):
        path = self.aims / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def check(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code = controls.main(["check"], aims_dir=self.aims)
        self.assertEqual(code, 1 if err.getvalue() else 0)
        return err.getvalue()

    def test_accepts_a_complete_statement(self):
        self.assertEqual(len(controls.ANNEX_A), 38)
        self.assertEqual(self.check(), "")

    def test_finds_all_errors(self):
        included = "| A.8.2 Topic | included | Needed |\n"
        additional = f"| {TOPIC} | included | RISK-0001 |\n"
        open_row = "| A.8.2 Topic | open | |\n"
        statement = self.statement
        for message, path, old, new in (
            (
                "A.8.2: the reason is missing",
                statement,
                "A.8.2 Topic | included | Needed",
                "A.8.2 Topic | included | ",
            ),
            ("A.7.3: the reason is missing", self.statement, "excluded | No |", "excluded | |"),
            (
                "A.8.2: invalid decision 'yes'",
                statement,
                "A.8.2 Topic | included",
                "A.8.2 Topic | yes",
            ),
            (f"{controls.STATEMENT}: A.8.2 is missing", self.statement, included, ""),
            (f"{controls.MAP}: A.8.2 is missing", self.map, open_row, ""),
            (f"{controls.STATEMENT}: A.8.2 is listed 2 times", statement, included, included * 2),
            (f"{controls.MAP}: A.8.2 is listed 2 times", self.map, open_row, open_row * 2),
            (f"{controls.STATEMENT}: ORG.1 is missing, but", self.statement, additional, ""),
            (f"{controls.MAP}: ORG.1 is missing, but", self.map, "| ORG.1 ", "| ORG.2 "),
            ("'ORG-1' is no control", self.statement, "| ORG.1 ", "| ORG-1 "),
            ("A.8.2: the topic 'Other' is not that", self.statement, "A.8.2 Topic", "A.8.2 Other"),
            ("cannot be read", self.statement, "---\nid", "id"),
        ):
            with self.subTest(message=message):
                text = path.read_text(encoding="utf-8")
                self.assertEqual(text.count(old), 1, old)
                path.write_text(text.replace(old, new), encoding="utf-8")
                self.assertIn(message, self.check())
                path.write_text(text, encoding="utf-8")

    def test_only_a_draft_can_have_undecided_controls(self):
        text = self.statement.read_text(encoding="utf-8")
        text = text.replace("A.8.2 Topic | included | Needed", "A.8.2 Topic | undecided | ")
        self.statement.write_text(text, encoding="utf-8")
        self.assertEqual(self.check(), "")
        with self.assertRaisesRegex(review.ReviewError, "A.8.2 is undecided"):
            review.record_review(self.aims, [self.statement], TODAY, TODAY)
        self.assertEqual(self.statement.read_text(encoding="utf-8"), text)
        self.statement.write_text(text.replace("status: draft", "status: active"), encoding="utf-8")
        self.assertIn("A.8.2 is undecided", self.check())

    def test_a_complete_statement_is_put_into_effect(self):
        review.record_review(self.aims, [self.statement], TODAY, TODAY)
        self.assertEqual(read(self.statement)[0]["status"], "active")
        self.assertEqual(self.check(), "")

    def test_the_report_combines_the_statement_the_map_and_the_risks(self):
        for name, status in (("RISK-0001", "active"), ("RISK-0002", "withdrawn")):
            self.write(f"registers/risks/{name}.md", RISK.format(id=name, status=status))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(reports.main([], aims_dir=self.aims), 0)
        report = (self.aims / "reports/statement-of-applicability.md").read_text(encoding="utf-8")
        link = "[Risks](../registers/risks/x.md)"
        risk = "[RISK-0001](../registers/risks/RISK-0001.md)"
        for row in (
            "| A.2.2 Topic | included | [P](../policy/roles.md#a) | partial | [S](../skills/) |  |",
            f"| A.6.2.4 Topic | included | Needed | open |  | {risk} |",
            "| A.7.3 Topic | excluded | No |  |  |  |",
            f"| {TOPIC} | included | RISK-0001 | implemented | {link} | {risk} |",
        ):
            self.assertIn(f"\n{row}\n", report)
        self.assertNotIn("RISK-0002", report)
        self.assertIn("**draft**; controls: 38 included, 1 excluded, 0 undecided.", report)


if __name__ == "__main__":
    unittest.main()
