"""Tests of the state check setup/scripts/check_state.py (QA-16)."""

import tempfile
import unittest
from pathlib import Path

import check_state
from tests.aims_documents import REPO_DIR


class CheckStateTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        for name in check_state.SETUP_FILES:
            path = self.aims / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()

    def check(self, front_matter):
        (self.aims / "AGENTS.md").write_text(f"---\n{front_matter}---\n", encoding="utf-8")
        return check_state.check(self.aims)

    def test_this_repository_passes_in_template_development(self):
        self.assertEqual(check_state.check(REPO_DIR), ("template-development", []))

    def test_every_known_state_passes(self):
        for state in ("template-development", "initialized", "in-setup", "operational"):
            with self.subTest(state=state):
                self.assertEqual(self.check(f"aims_state: {state}\n"), (state, []))

    def test_missing_or_unknown_state_fails(self):
        for line in ("", "aims_state:\n", "aims_state: cloned\n", "aims_state: [initialized]\n"):
            with self.subTest(line=line):
                self.assertEqual(len(self.check(f"id: AIMS\n{line}")[1]), 1)

    def test_missing_agents_md_fails(self):
        self.assertEqual(len(check_state.check(self.aims)[1]), 1)

    def test_incomplete_setup_fails(self):
        (self.aims / "setup" / "starter" / "README.md").unlink()
        for state in ("template-development", "initialized"):
            with self.subTest(state=state):
                findings = self.check(f"aims_state: {state}\n")[1]
                self.assertEqual(findings, ["missing: setup/starter/README.md"])


if __name__ == "__main__":
    unittest.main()
