"""Tests of the unfilled AIMS template, which an AIMS does not pass any more after its setup.

The initialization removes this file; checks that apply to every AIMS are in
aims-development/tests/test_aims_content.py.
"""

import re
import unittest

import check_state
import controls
from frontmatter import read
from tests.aims_documents import REPO_DIR, aims_documents

# The placeholders left in the template, per file; the setup fills them in.
PLACEHOLDER = re.compile(r"TO-BE-SET\(([a-z_]+)\)")
POLICY = "policy/control-of-documented-information.md"
POLICY_KEYS = [
    "git_server",
    "git_server_url",
    "document_copies",
    "retention_period",
]
EXPECTED_PLACEHOLDERS = {
    "AGENTS.md": ["organization_name", "organization_name"],
    # In the front matter, in the overview table and, in the same order, in the text.
    POLICY: ["review_interval_months"] + POLICY_KEYS + POLICY_KEYS,
    "policy/context-of-the-organization.md": [
        "organization_description",
        "external_issues",
        "internal_issues",
        "climate_change",
        "interested_parties",
        "scope_statement",
        "scope_boundaries",
        "scope_exclusions",
    ],
    "policy/ai-policy.md": ["ai_goals", "other_policies", "ai_policy_communication"],
    "policy/roles.md": ["ai_officer_holder", "top_management_holder"],
}


class TemplateContentTest(unittest.TestCase):
    def test_lists_the_placeholders(self):
        found = {}
        for path in aims_documents():
            keys = PLACEHOLDER.findall(path.read_text(encoding="utf-8"))
            if keys:
                found[path.relative_to(REPO_DIR).as_posix()] = keys
        self.assertEqual(found, EXPECTED_PLACEHOLDERS)

    def test_the_overview_of_the_policy_links_its_sections(self):
        text = (REPO_DIR / POLICY).read_text(encoding="utf-8")
        headings = {
            number: f"{number}-{title.lower().replace(' ', '-')}"
            for number, title in re.findall(r"^## (\d+)\. (.+)$", text, re.M)
        }
        links = re.findall(r"\| \[(\d+)\]\(#([^)]+)\) \|$", text, re.M)
        self.assertEqual(len(links), 8)
        for number, anchor in links:
            with self.subTest(section=number):
                self.assertEqual(anchor, headings[number])

    def test_the_ai_policy_has_six_principles(self):
        text = (REPO_DIR / "policy" / "ai-policy.md").read_text(encoding="utf-8")
        principles = text.split("\n## 2. Principles\n", 1)[1].split("\n## ", 1)[0]
        self.assertEqual(len(re.findall(r"^- \*\*.+:\*\* ", principles, re.M)), 6)

    def test_the_register_of_ai_systems_is_empty(self):
        directory = REPO_DIR / "registers" / "ai-systems"
        self.assertEqual([path.name for path in directory.iterdir()], [".gitkeep"])
        overview = (REPO_DIR / "reports" / "ai-systems.md").read_text(encoding="utf-8")
        self.assertIn("| No AI system is registered. |", overview)
        self.assertNotIn("AIS-", overview)

    def test_the_register_of_exceptions_is_empty(self):
        directory = REPO_DIR / "registers" / "exceptions"
        self.assertEqual([path.name for path in directory.iterdir()], [".gitkeep"])
        overview = (REPO_DIR / "reports" / "exceptions.md").read_text(encoding="utf-8")
        self.assertIn("| No exception is registered. |", overview)

    def test_the_register_of_ai_objectives_is_empty(self):
        directory = REPO_DIR / "registers" / "objectives"
        self.assertEqual([path.name for path in directory.iterdir()], [".gitkeep"])
        overview = (REPO_DIR / "reports" / "objectives.md").read_text(encoding="utf-8")
        self.assertIn("| No AI objective is registered. |", overview)

    def test_the_register_of_risks_is_empty(self):
        directory = REPO_DIR / "registers" / "risks"
        self.assertEqual([path.name for path in directory.iterdir()], [".gitkeep"])
        overview = (REPO_DIR / "reports" / "risks.md").read_text(encoding="utf-8")
        self.assertIn("| No risk is registered. |", overview)

    def test_the_overview_of_the_impact_assessments_is_empty(self):
        overview = (REPO_DIR / "reports" / "impact-assessments.md").read_text(encoding="utf-8")
        self.assertIn("| No AI system is registered. |", overview)

    def test_all_controls_of_the_statement_are_undecided(self):
        _, body = read(REPO_DIR / controls.STATEMENT)
        rows = controls.controls(body)
        self.assertEqual([row.id for row in rows], list(controls.ANNEX_A))
        self.assertEqual(len(rows), 38)
        self.assertEqual({(row.first, row.second) for row in rows}, {("undecided", "")})

    def test_contains_no_issue(self):
        self.assertEqual([p.name for p in (REPO_DIR / "issues").iterdir()], [".gitkeep"])

    def test_all_setup_tasks_are_open(self):
        tasks = check_state.setup_tasks(REPO_DIR)
        self.assertGreaterEqual(len(tasks), 3)
        self.assertEqual({task.status for task in tasks}, {"open"})


if __name__ == "__main__":
    unittest.main()
