"""Tests of the register of risks, their evaluation (scripts/risks.py) and their overview.

Every test works in a temporary AIMS with the templates of this repository.
"""

import contextlib
import io
import re
import shutil
import unittest
from datetime import date

import controls
import issues
import registers
import reports
import review
import risk_criteria
import risks
from frontmatter import read
from tests.aims_documents import REPO_DIR
from tests.test_registers import ANSWERS as AI_SYSTEM
from tests.test_registers import TODAY, RegisterTestCase

CLASSES = {
    ("1", "1"): "low",
    ("1", "2"): "low",
    ("2", "1"): "low",
    ("1", "3"): "medium",
    ("3", "1"): "medium",
    ("2", "2"): "medium",
    ("2", "3"): "high",
    ("3", "2"): "high",
    ("3", "3"): "high",
}
FILE = "registers/risks/RISK-0001-wrong-answers.md"
ISSUE = "## Description\n\nText\n\n## Acceptance criteria\n\n- [ ] Done.\n"
POLICY = "---\nid: POL-0001\nreview_interval_months: {}\n---\n# Policy\n"


class RisksTest(RegisterTestCase):
    TYPE = "risk"
    DIRECTORY = "registers/risks"
    ANSWERS = {
        "title": "Wrong answers",
        "concerns": "AI systems",
        "ai_systems": "AIS-0001",
        "probability": "2",
        "damage": "3",
        "handling": "mitigate",
        "controls": "A.6.2.4, A.9.2",
        "activities": "ISSUE-0001",
        "responsible": "Head of Support",
    }

    def setUp(self):
        super().setUp()
        self.set_review_interval(24)
        # Not the statement of this AIMS, whose decisions depend on the organization.
        rows = "".join(f"| {control} Topic | included | Needed |\n" for control in controls.ANNEX_A)
        (self.aims / controls.STATEMENT).write_text(
            f"---\nid: POL-0005\n---\n| Control | Decision | Reason |\n|---|---|---|\n{rows}",
            encoding="utf-8",
        )
        process = self.aims / risk_criteria.PROCESS
        process.parent.mkdir(parents=True)
        shutil.copyfile(REPO_DIR / risk_criteria.PROCESS, process)
        registers.new_entry(
            self.aims,
            "ai-system",
            AI_SYSTEM | {"organization_roles": ["AI customer"]},
            TODAY,
        )
        issues.new_issue(self.aims, "Check answers", ISSUE, "", "", "", "2027-03-01")

    def set_review_interval(self, months):
        path = self.aims / review.POLICY
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(POLICY.format(months), encoding="utf-8")

    def run_script(self, script, *argv, today=TODAY):
        if script is not risks:
            return super().run_script(script, *argv)
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = risks.main(list(argv), aims_dir=self.aims, today=today)
        return code, out.getvalue(), err.getvalue()

    def evaluate(self, probability, damage, *options, risk="RISK-0001", today=TODAY):
        arguments = ("--probability", probability, "--damage", damage, "--conclusion", "Checked")
        code, out, err = self.run_script(risks, "evaluate", risk, *arguments, *options, today=today)
        self.assertEqual((code, err), (0, ""))
        return out

    def check(self):
        return self.run_script(registers, "check")

    def test_derives_the_class_for_all_nine_combinations(self):
        for numbers, name in CLASSES.items():
            with self.subTest(numbers=numbers):
                self.assertEqual(risk_criteria.risk_class(*numbers), name)
                data, _ = read(self.create(probability=numbers[0], damage=numbers[1]))
                self.assertEqual(data["risk_class"], name)
        self.assertEqual(self.check(), (0, "", ""))
        for value in ("0", "4", "", "-1", "1.5", "high", None):
            self.assertEqual(risk_criteria.risk_class(value, "1"), "")
            self.assertEqual(risk_criteria.risk_class("1", value), "")

    def test_the_process_describes_the_criteria_of_the_script(self):
        data, body = read(REPO_DIR / risk_criteria.PROCESS)
        rows = re.findall(r"^\| Probability (\d) \| (\w+) \| (\w+) \| (\w+) \|$", body, re.M)
        table = {
            (probability, str(damage)): name
            for probability, *names in rows
            for damage, name in enumerate(names, start=1)
        }
        self.assertEqual(table, CLASSES)
        for name in risk_criteria.CLASSES:
            months = data[risk_criteria.interval_key(name)]
            self.assertRegex(body, rf"(?m)^\| {name} \|.*\| every {months} months \|$")
        for handling in risk_criteria.HANDLINGS:
            self.assertIn(f"\n| `{handling}` |", body)

    def test_creates_a_risk(self):
        path = self.create()
        self.assertEqual(path, self.aims / FILE)
        data, body = read(path)
        expected = {
            "id": "RISK-0001",
            "owner": "Risk owner",
            "status": "draft",
            "approvers": ["Risk owner"],
            "ai_systems": ["AIS-0001"],
            "objectives": [],
            "risk_class": "high",
            "controls": ["A.6.2.4", "A.9.2"],
            "activities": ["ISSUE-0001"],
            "responsible": "Head of Support",
        }
        self.assertEqual({key: data[key] for key in expected}, expected)
        self.assertNotIn("<!--", body)
        self.assertEqual(self.check(), (0, "", ""))

    def test_accepting_a_high_risk_needs_top_management(self):
        for damage, handling, count in (("3", "accept", 2), ("2", "accept", 1), ("3", "avoid", 1)):
            with self.subTest(damage=damage, handling=handling):
                data, _ = read(self.create(damage=damage, handling=handling))
                self.assertEqual(data["approvers"], ["Risk owner", "Top management"][:count])

    def test_accepts_a_risk_of_the_aims_itself(self):
        path = self.create(concerns="AIMS", ai_systems=None, controls=None, activities=None)
        self.assertEqual(read(path)[0]["ai_systems"], [])
        self.assertEqual(self.check(), (0, "", ""))

    def test_refuses_missing_and_invalid_values(self):
        before = self.entries()
        for message, changes in (
            ("'probability': '4' is not one of", {"probability": "4"}),
            ("'damage': '0' is not one of", {"damage": "0"}),
            ("'damage' is missing", {"damage": None}),
            ("'handling': 'ignore' is not one of", {"handling": "ignore"}),
            ("'concerns' is missing", {"concerns": None, "ai_systems": None}),
            ("'ai_systems' names none", {"ai_systems": None}),
            ("names an AI system", {"concerns": "AIMS"}),
            ("'AIS-0009' is not in registers/ai-systems/", {"ai_systems": "AIS-0009"}),
            ("'OBJ-0009' is not in registers/objectives/", {"objectives": "OBJ-0009"}),
            ("'ISSUE-0009' is not in issues/", {"activities": "ISSUE-0009"}),
            ("'controls': 'A.6.2.9' is not in policy/", {"controls": "A.6.2.9"}),
            ("'responsible' is missing", {"responsible": None}),
        ):
            with self.subTest(message=message):
                code, _, err = self.new(**changes)
                self.assertEqual(code, 1)
                self.assertIn(message, err)
                self.assertEqual(self.entries(), before)

    def test_check_finds_errors_in_the_entries(self):
        path = self.create()
        text = path.read_text(encoding="utf-8")
        for message, old, new in (
            ("'risk_class' is not 'high'", "risk_class: high", "risk_class: low"),
            ("'risk_class' is not 'medium'", "probability: 2", "probability: 1"),
            ("'probability': '5' is not one of", "probability: 2", "probability: 5"),
            ("'approvers' is not 'Risk owner, Top management'", "mitigate", "accept"),
            ("'owner' is not 'Risk owner'", "owner: Risk owner", "owner: AI Officer"),
            ("'ai_systems' names none", "[AIS-0001]", "[]"),
            ("'AIS-0009' is not in", "[AIS-0001]", "[AIS-0009]"),
            ("'OBJ-0009' is not in", "objectives: []", "objectives: [OBJ-0009]"),
            ("'ISSUE-0009' is not in", "[ISSUE-0001]", "[ISSUE-0009]"),
        ):
            with self.subTest(message=message):
                self.replace(path, old, new)
                code, _, err = self.check()
                self.assertEqual(code, 1)
                self.assertIn(message, err)
                path.write_text(text, encoding="utf-8")

    def test_compares_the_controls_with_the_statement(self):
        path = self.create()
        statement = self.aims / controls.STATEMENT
        text = statement.read_text(encoding="utf-8")
        excluded = text.replace("A.9.2 Topic | included | Needed", "A.9.2 Topic | excluded | No")
        self.assertNotEqual(excluded, text)
        statement.write_text(f"{excluded}| ORG.1 Prompts | included | Yes |\n", encoding="utf-8")
        self.assertIn(f"'controls': A.9.2 is excluded in {controls.STATEMENT}", self.check()[2])
        self.assertIn("A.9.2 is excluded", self.new()[2])
        self.create(controls="ORG.1, A.6.2.4")
        self.assertIn("'ORG.2' is not in policy/", self.new(controls="ORG.2")[2])
        self.replace(path, "status: draft", "status: withdrawn")
        self.assertEqual(self.check(), (0, "", ""))

    def test_a_finished_activity_lowers_the_class_at_the_next_evaluation(self):
        path = self.create()
        out = self.evaluate("2", "3")
        self.assertIn("class high, handling mitigate, next evaluation: 2027-04-30", out)
        self.assertIn("Approval needed by: Risk owner\n", out)

        issues.change_state(self.aims, "ISSUE-0001", "done", "")
        self.assertEqual(read(path)[0]["risk_class"], "high")
        later = date(2027, 4, 30)
        out = self.evaluate("1", "3", today=later)
        self.assertIn("class high -> medium", out)
        self.assertIn("Approval needed by: Risk owner\n", out)
        data, body = read(path)
        self.assertEqual((data["risk_class"], data["status"]), ("medium", "active"))
        self.assertEqual((data["reviewed"], data["next_review"]), ("2027-04-30", "2027-10-30"))
        self.assertTrue(
            body.endswith(
                "| 2027-01-31 | 2 | 3 | high | mitigate | Checked |\n"
                "| 2027-04-30 | 1 | 3 | medium | mitigate | Checked |\n"
            )
        )
        self.assertEqual(self.check(), (0, "", ""))

        out = self.evaluate("3", "1", today=later)
        self.assertIn("No approval needed", out)
        out = self.evaluate("3", "3", "--handling", "accept", today=later)
        self.assertIn("Approval needed by: Risk owner and Top management\n", out)
        self.assertEqual(self.check(), (0, "", ""))

    def test_a_change_of_the_handling_needs_an_approval(self):
        self.create(probability="1", damage="1")
        self.evaluate("1", "1")
        self.assertIn("Approval needed", self.evaluate("1", "1", "--handling", "accept"))
        self.assertIn("No approval needed", self.evaluate("1", "1", "--handling", "accept"))

    def test_the_shorter_interval_applies(self):
        path = self.create(probability="1", damage="1")
        for months, following in ((24, "2028-01-31"), (12, "2028-01-31"), (1, "2027-02-28")):
            with self.subTest(months=months):
                self.set_review_interval(months)
                self.evaluate("1", "1")
                self.assertEqual(read(path)[0]["next_review"], following)
        self.set_review_interval(24)
        self.evaluate("1", "1", "--next-review", "2027-06-01")
        self.assertEqual(read(path)[0]["next_review"], "2027-06-01")

    def test_refuses_an_invalid_evaluation_and_changes_nothing(self):
        path = self.create()
        numbers = ("--probability", "1", "--damage", "1", "--conclusion")
        text = path.read_text(encoding="utf-8")
        withdrawn = text.replace("status: draft", "status: withdrawn")
        no_table = text.split("## Evaluations")[0]
        for message, content, arguments in (
            ("0 entries with the ID 'RISK-0009'", text, ("RISK-0009", *numbers, "x")),
            ("must be one line without '|'", text, ("RISK-0001", *numbers, "a | b")),
            ("must be one line without '|'", text, ("RISK-0001", *numbers, " ")),
            ("not a valid date", text, ("RISK-0001", *numbers, "x", "--next-review", "soon")),
            ("must be after", text, ("RISK-0001", *numbers, "x", "--next-review", "2027-01-31")),
            ("only drafts and active documents", withdrawn, ("RISK-0001", *numbers, "x")),
            ("no table in the section", no_table, ("RISK-0001", *numbers, "x")),
        ):
            with self.subTest(message=message):
                path.write_text(content, encoding="utf-8")
                code, out, err = self.run_script(risks, "evaluate", *arguments)
                self.assertEqual((code, out), (1, ""))
                self.assertIn(message, err)
                self.assertEqual(path.read_text(encoding="utf-8"), content)

    def test_a_review_without_an_evaluation_is_refused(self):
        path = self.create()
        text = path.read_text(encoding="utf-8")
        with self.assertRaisesRegex(review.ReviewError, "scripts/risks.py"):
            review.record_review(self.aims, [path], TODAY, TODAY)
        self.assertEqual(path.read_text(encoding="utf-8"), text)

    def test_overview_lists_the_highest_class_first(self):
        issues.new_issue(self.aims, "Without a date", ISSUE, "", "", "")
        issues.new_issue(self.aims, "Finished", ISSUE, "", "", "")
        issues.change_state(self.aims, "3", "done", "")
        withdrawn = self.create(title="Old", damage="3", probability="3")
        self.replace(withdrawn, "status: draft", "status: withdrawn")
        self.create(title="Small", probability="1", damage="1", activities=None)
        self.create(title="No time", concerns="AIMS", ai_systems=None, probability="1")
        self.create(activities="ISSUE-0001, ISSUE-0002, ISSUE-0003")
        self.evaluate("2", "3", risk="RISK-0004")
        self.assertEqual(self.run_script(reports)[0], 0)
        _, body = read(self.aims / "reports/risks.md")
        rows = [line for line in body.splitlines() if line.startswith("| [")]
        ids = [re.search(r"RISK-\d+", row)[0] for row in rows]
        self.assertEqual(ids, ["RISK-0004", "RISK-0003", "RISK-0002", "RISK-0001"])
        self.assertEqual(
            rows[0],
            "| [RISK-0004](../registers/risks/RISK-0004-wrong-answers.md) | Wrong answers "
            "| AIS-0001 | high | 2 | 3 | mitigate | Head of Support "
            "| ISSUE-0001 (due 2027-03-01), ISSUE-0002 | 2027-04-30 | active |",
        )
        self.assertIn("| No time | AIMS | medium |", rows[1])
        reviews = (self.aims / "reports/reviews.md").read_text(encoding="utf-8")
        self.assertRegex(reviews, r"\| 2027-04-30 \| .*RISK-0004")
        self.assertNotIn("RISK-0001", reviews)

    def test_overview_of_an_empty_register(self):
        self.assertEqual(self.run_script(reports)[0], 0)
        _, body = read(self.aims / "reports/risks.md")
        self.assertIn("| No risk is registered. |", body)


if __name__ == "__main__":
    unittest.main()
