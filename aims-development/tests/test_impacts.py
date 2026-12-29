"""Tests of the impact assessments of AI systems, of scripts/impacts.py and of the overview.

Every test works in a temporary AIMS with the templates of this repository.
"""

import contextlib
import io
import re
import shutil
import unittest
from datetime import date

import impact_criteria
import impacts
import registers
import reports
import review
import risk_criteria
from frontmatter import read
from tests.aims_documents import REPO_DIR
from tests.test_registers import ANSWERS as AI_SYSTEM
from tests.test_registers import NAME, TODAY, RegisterTestCase

DIRECTORY = f"registers/ai-systems/{NAME}/impact-assessments"
FILE = f"{DIRECTORY}/IMP-0001-first-assessment.md"
POLICY = "---\nid: POL-0001\nreview_interval_months: {}\n---\n# Policy\n"
RISK = {
    "title": "Wrong letters",
    "concerns": "AI systems",
    "ai_systems": ["AIS-0001"],
    "probability": "1",
    "damage": "2",
    "handling": "mitigate",
    "responsible": "Head of Sales",
}


def answered(text, answer="no"):
    """Return the assessment TEXT with ANSWER to all short questions and without open sections."""
    text = text.replace("? | | |", f"? | {answer} | Reason |")
    return text.replace(impact_criteria.OPEN, "Text")


def with_consequences(text, *rows):
    """Return TEXT with the consequences ROWS, each a pair of the damage and the risks."""
    table = "|-------------|----------|--------|-------|\n"
    lines = [f"| Error \\| delay | Customers | {damage} | {risks} |\n" for damage, risks in rows]
    return text.replace(table, table + "".join(lines))


class ImpactsTest(RegisterTestCase):
    TYPE = "impact-assessment"
    DIRECTORY = DIRECTORY
    ANSWERS = {"title": "First assessment", "ai_system": "AIS-0001", "approvers": "AI Officer"}

    def setUp(self):
        super().setUp()
        self.set_review_interval(24)
        for name in (impact_criteria.PROCESS, risk_criteria.PROCESS):
            process = self.aims / name
            process.parent.mkdir(parents=True)
            shutil.copyfile(REPO_DIR / name, process)
        self.system = self.add_system(AI_SYSTEM["title"])
        for title in ("Wrong letters", "Second risk"):
            registers.new_entry(self.aims, "risk", RISK | {"title": title}, TODAY)

    def add_system(self, title):
        values = AI_SYSTEM | {"title": title, "organization_roles": ["AI customer"]}
        return registers.new_entry(self.aims, "ai-system", values, TODAY)

    def set_review_interval(self, months):
        path = self.aims / review.POLICY
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(POLICY.format(months), encoding="utf-8")

    def change(self, path, function, *arguments):
        text = function(path.read_text(encoding="utf-8"), *arguments)
        path.write_text(text, encoding="utf-8")

    def assessment(self, *rows, **changes):
        """Create a complete assessment with the consequences ROWS."""
        path = self.create(**changes)
        self.change(path, answered, "yes" if rows else "no")
        if rows:
            self.change(path, lambda text: text.replace(impact_criteria.NOT_ASSESSED, "Text"))
            self.change(path, with_consequences, *rows)
        return path

    def evaluate(self, *options, imp="IMP-0001", result="acceptable", today=TODAY):
        out, err = io.StringIO(), io.StringIO()
        arguments = ["evaluate", imp, "--result", result, "--conclusion", "Checked", *options]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = impacts.main(arguments, aims_dir=self.aims, today=today)
        return code, out.getvalue(), err.getvalue()

    def succeed(self, *options, **values):
        code, out, err = self.evaluate(*options, **values)
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(registers.check_entries(self.aims), [])
        return out

    def assertRefused(self, message, *options, **values):
        before = {p: p.read_text(encoding="utf-8") for p in self.aims.rglob("*.md")}
        code, out, err = self.evaluate(*options, **values)
        self.assertEqual((code, out), (1, ""))
        self.assertIn(message, err)
        after = {p: p.read_text(encoding="utf-8") for p in self.aims.rglob("*.md")}
        self.assertEqual(after, before)

    def test_creates_assessments_with_ids_unique_in_the_aims(self):
        path = self.create()
        self.assertEqual(path, self.aims / FILE)
        data, body = read(path)
        expected = {
            "id": "IMP-0001",
            "owner": "AI system owner",
            "status": "draft",
            "approvers": ["AI Officer"],
            "ai_system": "AIS-0001",
            "risks": [],
        }
        self.assertEqual({key: data[key] for key in expected}, expected)
        self.assertNotIn("<!--", body)
        second = self.add_system("Second")
        other = self.create(ai_system="AIS-0002", approvers="Top management")
        self.assertEqual(other, second.parent / "impact-assessments/IMP-0002-first-assessment.md")
        self.assertEqual(read(other)[0]["approvers"], ["Top management"])
        self.assertEqual(self.create(title="Third").name, "IMP-0003-third.md")
        self.assertEqual(registers.check_entries(self.aims), [])
        self.assertEqual(registers.entry_ids(self.aims, "ai-system"), {"AIS-0001", "AIS-0002"})

    def test_refuses_missing_and_invalid_values(self):
        for message, changes in (
            ("'AIS-0009' is not in registers/ai-systems/", {"ai_system": "AIS-0009"}),
            ("'ai_system' is missing", {"ai_system": None}),
            ("'title' is missing", {"title": None}),
            ("'Risk owner' is not one of", {"approvers": "Risk owner"}),
        ):
            with self.subTest(message=message):
                code, _, err = self.new(**changes)
                self.assertEqual(code, 1)
                self.assertIn(message, err)
        self.move(self.system, f"{NAME}.md")
        code, _, err = self.new()
        self.assertEqual(code, 1)
        self.assertIn("AIS-0001 has no directory of its own", err)

    def test_the_short_questions_are_enough_if_all_answers_are_no(self):
        path = self.assessment()
        out = self.succeed()
        self.assertIn("rating 1, acceptable, next assessment: 2028-01-31", out)
        self.assertIn("Approval needed by: AI Officer", out)
        data, body = read(path)
        self.assertEqual((data["status"], data["rating"], data["risks"]), ("active", "1", []))
        self.assertTrue(body.endswith("| 2027-01-31 | 1 | 0 | acceptable | Checked |\n"))

    def test_a_full_assessment_leads_to_risks(self):
        path = self.assessment(("1", ""), ("2", "RISK-0002, RISK-0001"), ("2", "RISK-0001"))
        self.succeed(result="acceptable with measures")
        data, _ = read(path)
        self.assertEqual((data["rating"], data["risks"]), ("2", ["RISK-0002", "RISK-0001"]))

    def test_a_low_consequence_needs_no_risk(self):
        self.assessment(("1", ""))
        self.assertIn("rating 1,", self.succeed())

    def test_refuses_an_incomplete_assessment_and_changes_nothing(self):
        path = self.create()
        self.assertRefused("the answer is not 'yes' or 'no' with a reason")
        empty = path.read_text(encoding="utf-8")
        full = answered(empty, "yes")
        written = full.replace(impact_criteria.NOT_ASSESSED, "Text")
        for message, text in (
            ("with a reason", empty.replace("? | | |", "? | no | |")),
            ("a section is still 'Not known yet.'", empty.replace("? | | |", "? | no | x |")),
            ("the full assessment is needed", with_consequences(full, ("1", ""))),
            ("the full assessment is needed", written),
            ("is not 1, 2 or 3", with_consequences(written, ("4", "RISK-0001"))),
            ("names no risk", with_consequences(written, ("2", ""))),
            ("'RISK-0009' is not in", with_consequences(written, ("2", "RISK-0009"))),
            ('"Negative consequences" is missing', written.replace("Negative", "Bad")),
            ("no table", re.sub(r"(?s)(# Evaluations\n).*", r"\1", answered(empty))),
        ):
            with self.subTest(message=message):
                path.write_text(text, encoding="utf-8")
                self.assertRefused(message)
        self.assertRefused("0 entries with the ID 'IMP-0009'", imp="IMP-0009")
        path.write_text(answered(empty), encoding="utf-8")
        self.assertRefused("one line without '|'", "--conclusion", "a | b")
        self.assertRefused("not a valid date", "--next-review", "soon")
        self.assertRefused("must be after", "--next-review", "2027-01-31")

    def test_a_repeated_assessment_without_a_change_adds_a_row(self):
        path = self.assessment(("2", "RISK-0001"))
        self.succeed()
        out = self.succeed(today=date(2027, 7, 1))
        self.assertIn("No approval needed", out)
        data, body = read(path)
        self.assertEqual((data["reviewed"], data["next_review"]), ("2027-07-01", "2028-07-01"))
        self.assertTrue(
            body.endswith(
                "| 2027-01-31 | 2 | 1 | acceptable | Checked |\n"
                "| 2027-07-01 | 2 | 1 | acceptable | Checked |\n"
            )
        )
        self.assertEqual(self.entries(), ["IMP-0001-first-assessment.md"])

    def test_a_change_needs_a_new_assessment(self):
        path = self.assessment(("2", "RISK-0001"))
        self.succeed()
        self.assertRefused("the result changes", result="not acceptable")
        valid = path.read_text(encoding="utf-8")
        for message, row in (
            ("the rating changes from 2 to 3", ("3", "RISK-0001")),
            ("there is a new negative consequence with 2 or 3", ("2", "RISK-0002")),
        ):
            with self.subTest(message=message):
                self.change(path, with_consequences, row)
                self.assertRefused(message)
                path.write_text(valid, encoding="utf-8")

        new = self.assessment(("3", "RISK-0001"), title="New use")
        out = self.succeed(imp="IMP-0002", result="acceptable with measures")
        self.assertIn("Withdrawn, because it is replaced: IMP-0001-first-assessment.md", out)
        self.assertIn("Approval needed by: AI Officer", out)
        self.assertEqual(read(new)[0]["status"], "active")
        self.assertEqual(read(path)[0]["status"], "withdrawn")
        self.assertEqual(
            path.read_text(encoding="utf-8"),
            valid.replace("status: active", "status: withdrawn"),
        )
        self.assertRefused("only drafts and active documents")

    def test_the_shorter_interval_applies(self):
        path = self.assessment()
        for months, following in ((24, "2028-01-31"), (12, "2028-01-31"), (6, "2027-07-31")):
            with self.subTest(months=months):
                self.set_review_interval(months)
                self.succeed()
                self.assertEqual(read(path)[0]["next_review"], following)
        self.succeed("--next-review", "2027-03-01")
        self.assertEqual(read(path)[0]["next_review"], "2027-03-01")

    def test_a_review_without_an_evaluation_is_refused(self):
        path = self.assessment()
        text = path.read_text(encoding="utf-8")
        with self.assertRaisesRegex(review.ReviewError, "scripts/impacts.py"):
            review.record_review(self.aims, [path], TODAY, TODAY)
        self.assertEqual(path.read_text(encoding="utf-8"), text)

    def test_check_finds_errors(self):
        path = self.assessment(("2", "RISK-0001"))
        self.succeed()
        second = self.add_system("Second")
        aims_risk = RISK | {"title": "Time", "concerns": "AIMS", "ai_systems": []}
        registers.new_entry(self.aims, "risk", aims_risk, TODAY)
        text = path.read_text(encoding="utf-8")
        for message, old, new in (
            ("'rating': '5' is not one of", "rating: 2", "rating: 5"),
            ("'rating' is not '2'", "rating: 2", "rating: 1"),
            ("'risks' is not 'RISK-0001'", "risks: [RISK-0001]", "risks: []"),
            ("a consequence with 2 or 3 names no risk", "| 2 | RISK-0001 |", "| 2 | |"),
            ("'result': 'fine' is not one of", "result: acceptable", "result: fine"),
            ("'result' is missing", "result: acceptable", "result:"),
            ("'RISK-0009' is not in registers/risks/", "[RISK-0001]", "[RISK-0009]"),
            ("RISK-0003 does not concern AIS-0001", "[RISK-0001]", "[RISK-0003]"),
            ("'ai_system' is AIS-0002, but it is in", "system: AIS-0001", "system: AIS-0002"),
            ("'AIS-0009' is not in", "system: AIS-0001", "system: AIS-0009"),
        ):
            with self.subTest(message=message):
                self.replace(path, old, new)
                self.assertIn(message, "\n".join(registers.check_entries(self.aims)))
                path.write_text(text, encoding="utf-8")

        copy = path.with_name("IMP-0002-copy.md")
        copy.write_text(text.replace("id: IMP-0001", "id: IMP-0002"), encoding="utf-8")
        self.assertEqual(
            registers.check_entries(self.aims),
            ["registers/ai-systems: AIS-0001 has 2 active impact assessments"],
        )
        copy.unlink()
        self.assertEqual(second.parent.name, "AIS-0002-second")

        old = path.parent / "old" / path.name
        old.parent.mkdir()
        path.rename(old)
        self.assertEqual(
            registers.check_entries(self.aims),
            [
                f"{DIRECTORY}/old/{path.name}: the entry is not directly in impact-assessments/; "
                f"expected path: {FILE}"
            ],
        )

    def test_a_retired_ai_system_has_no_valid_assessment(self):
        path = self.assessment()
        self.succeed()
        self.replace(self.system, "life_cycle_state: operation", "life_cycle_state: retired")
        self.assertEqual(
            registers.check_entries(self.aims),
            [f"{FILE}: AIS-0001 is retired, but the assessment is still active"],
        )
        self.replace(path, "status: active", "status: withdrawn")
        self.assertEqual(registers.check_entries(self.aims), [])

    def test_a_withdrawn_assessment_stays_valid_evidence_if_the_risk_changes(self):
        path = self.assessment(("2", "RISK-0001"))
        self.succeed()
        self.replace(path, "status: active", "status: withdrawn")
        self.add_system("Second")
        risk = self.aims / "registers/risks/RISK-0001-wrong-letters.md"
        self.replace(risk, "ai_systems: [AIS-0001]", "ai_systems: [AIS-0002]")
        self.assertEqual(registers.check_entries(self.aims), [])

    def test_overview_lists_the_open_points_first(self):
        self.assessment()
        self.succeed()
        for title in ("Without", "Forbidden", "Retired"):
            self.add_system(title)
        draft = self.create(ai_system="AIS-0002")
        self.assertEqual(read(draft)[0]["status"], "draft")
        self.assessment(ai_system="AIS-0003")
        self.succeed(imp="IMP-0003", result="not acceptable")
        retired = self.aims / "registers/ai-systems/AIS-0004-retired/AIS-0004-retired.md"
        self.replace(retired, "life_cycle_state: operation", "life_cycle_state: retired")
        self.assertEqual(self.run_script(reports)[0], 0)
        _, body = read(self.aims / "reports/impact-assessments.md")
        rows = [line for line in body.splitlines() if line.startswith("| [")]
        ids = [re.search(r"AIS-\d+", row)[0] for row in rows]
        self.assertEqual(ids, ["AIS-0003", "AIS-0002", "AIS-0001"])
        self.assertIn("| 1 | not acceptable |", rows[0])
        self.assertIn(
            "| **no valid assessment** | | | | Head of Sales | |", re.sub(" +", " ", rows[1])
        )
        self.assertIn(f"| [IMP-0001](../{FILE}) | 1 | acceptable |", rows[2])
        self.assertTrue(rows[2].endswith("| 2028-01-31 |"))
        reviews = (self.aims / "reports/reviews.md").read_text(encoding="utf-8")
        self.assertRegex(reviews, r"\| 2028-01-31 \| .*IMP-0001")

    def test_the_template_covers_the_contents(self):
        name = registers.REGISTERS["impact-assessment"].template
        text = (REPO_DIR / name).read_text(encoding="utf-8")
        headings = re.findall(r"(?m)^## (.+)$", text)
        for heading in (
            impact_criteria.QUESTIONS,
            "Use and foreseeable misuse",
            "Technical and social context",
            "Affected individuals and groups",
            "Positive consequences",
            impact_criteria.CONSEQUENCES,
            "Result",
            "Evaluations",
        ):
            self.assertIn(heading, headings)
        self.assertGreaterEqual(text.count("? | | |"), 5)


if __name__ == "__main__":
    unittest.main()
