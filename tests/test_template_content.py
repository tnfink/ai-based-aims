"""Tests of the unfilled AIMS template, which an AIMS does not pass any more after its setup.

The initialization removes this file; checks that apply to every AIMS are in
tests/test_aims_content.py.
"""

import re
import unittest

import check_state
from tests.aims_documents import REPO_DIR, aims_documents

# The placeholders left in the template, per file; the setup fills them in.
PLACEHOLDER = re.compile(r"TO-BE-SET\(([a-z_]+)\)")
EXPECTED_PLACEHOLDERS = {"AGENTS.md": ["organization_name", "organization_name"]}


class TemplateContentTest(unittest.TestCase):
    def test_lists_the_placeholders(self):
        found = {}
        for path in aims_documents():
            keys = PLACEHOLDER.findall(path.read_text(encoding="utf-8"))
            if keys:
                found[path.relative_to(REPO_DIR).as_posix()] = keys
        self.assertEqual(found, EXPECTED_PLACEHOLDERS)

    def test_all_setup_tasks_are_open(self):
        tasks = check_state.setup_tasks(REPO_DIR)
        self.assertGreaterEqual(len(tasks), 3)
        self.assertEqual({task.status for task in tasks}, {"open"})


if __name__ == "__main__":
    unittest.main()
