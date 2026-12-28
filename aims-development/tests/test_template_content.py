"""Tests of the unfilled AIMS template, which an AIMS does not pass any more after its setup.

The initialization removes this file; checks that apply to every AIMS are in
aims-development/tests/test_aims_content.py.
"""

import re
import unittest

import check_state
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

    def test_the_register_of_ai_systems_is_empty(self):
        self.assertEqual(list((REPO_DIR / "registers" / "ai-systems").glob("*.md")), [])
        overview = (REPO_DIR / "reports" / "ai-systems.md").read_text(encoding="utf-8")
        self.assertIn("| No AI system is registered. |", overview)
        self.assertNotIn("AIS-", overview)

    def test_contains_no_issue(self):
        self.assertEqual([p.name for p in (REPO_DIR / "issues").iterdir()], [".gitkeep"])

    def test_all_setup_tasks_are_open(self):
        tasks = check_state.setup_tasks(REPO_DIR)
        self.assertGreaterEqual(len(tasks), 3)
        self.assertEqual({task.status for task in tasks}, {"open"})


if __name__ == "__main__":
    unittest.main()
