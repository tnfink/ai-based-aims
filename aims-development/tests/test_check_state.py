"""Tests of the state check setup/scripts/check_state.py (QA-16)."""

import shutil
import tempfile
import unittest
from pathlib import Path

import check_state
from tests.aims_documents import REPO_DIR

BEFORE_OPERATIONAL = ("template-development", "initialized", "in-setup")
FIRST_TASK = "setup/tasks/SETUP-01-organization-name.md"


class CheckStateTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        shutil.copytree(
            REPO_DIR / "setup", self.aims / "setup", ignore=shutil.ignore_patterns("__pycache__")
        )

    def check(self, front_matter, body=check_state.SKILL):
        text = f"---\n{front_matter}---\n{body}\n"
        (self.aims / "AGENTS.md").write_text(text, encoding="utf-8")
        return check_state.check(self.aims)

    def findings(self):
        return self.check("aims_state: in-setup\n")[1]

    def replace(self, name, old, new):
        path = self.aims / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_this_repository_passes_in_template_development(self):
        self.assertEqual(check_state.check(REPO_DIR), ("template-development", []))

    def test_every_known_state_passes(self):
        for state in BEFORE_OPERATIONAL:
            with self.subTest(state=state):
                self.assertEqual(self.check(f"aims_state: {state}\n"), (state, []))
        self.assertEqual(self.check("aims_state: operational\n", "AIMS"), ("operational", []))

    def test_missing_or_unknown_state_fails(self):
        for line in ("", "aims_state:\n", "aims_state: cloned\n", "aims_state: [initialized]\n"):
            with self.subTest(line=line):
                self.assertEqual(len(self.check(f"id: AIMS\n{line}")[1]), 1)

    def test_missing_agents_md_fails(self):
        self.assertEqual(len(check_state.check(self.aims)[1]), 1)

    def test_incomplete_setup_fails(self):
        (self.aims / "setup" / "starter" / "README.md").unlink()
        for state in BEFORE_OPERATIONAL:
            with self.subTest(state=state):
                findings = self.check(f"aims_state: {state}\n")[1]
                self.assertEqual(findings, ["missing: setup/starter/README.md"])

    def test_all_setup_scripts_are_required(self):
        scripts = {
            path.relative_to(REPO_DIR).as_posix()
            for path in (REPO_DIR / "setup" / "scripts").glob("*.py")
        }
        self.assertLessEqual(scripts, set(check_state.SETUP_FILES))

    def test_setup_task_ids_must_be_consecutive(self):
        (self.aims / FIRST_TASK).unlink()
        self.assertIn("not consecutive", "\n".join(self.findings()))

    def test_the_final_setup_task_must_be_the_last_one(self):
        (self.aims / "setup" / "tasks" / "SETUP-06-finish-setup.md").unlink()
        self.assertIn("the last setup task must be", "\n".join(self.findings()))

    def test_setup_task_layout(self):
        for old, new, message in (
            ("| SETUP-01 |", "| SETUP-09 |", "the row ID does not match"),
            ("| open |", "| waiting |", "the status is not one of"),
            ("| Name of the organization |", "| |", "'Short description' is missing"),
            ("## Steps", "## Actions", "the sections are not"),
        ):
            with self.subTest(change=new):
                original = (self.aims / FIRST_TASK).read_text(encoding="utf-8")
                self.replace(FIRST_TASK, old, new)
                self.assertIn(message, "\n".join(self.findings()))
                (self.aims / FIRST_TASK).write_text(original, encoding="utf-8")

    def test_setup_task_with_a_wrong_file_name(self):
        (self.aims / "setup" / "tasks" / "notes.md").touch()
        self.assertIn("notes.md: the name is not", "\n".join(self.findings()))

    def test_setup_skill_must_be_well_formed_and_referenced(self):
        findings = self.check("aims_state: initialized\n", "no reference")[1]
        self.assertEqual(findings, [f"AGENTS.md does not refer to {check_state.SKILL}"])
        self.replace(check_state.SKILL, "name: setup-aims", "name: other")
        self.assertIn("'name' is not the directory", "\n".join(self.findings()))

    def test_operational_allows_no_placeholder_and_no_setup_reference(self):
        body = "TO-BE-SET(organization_name)\nSee setup/README.md."
        findings = self.check("aims_state: operational\n", body)[1]
        self.assertEqual(
            findings,
            [
                "AGENTS.md: not filled in: TO-BE-SET(organization_name)",
                "AGENTS.md:5: still refers to setup/",
            ],
        )

    def test_requirements_map(self):
        path = self.aims / check_state.REQUIREMENTS_MAP
        row = "| 4.1 Context | {} | {} |\n"
        for text, findings in (
            (row.format("open", ""), 0),
            (row.format("implemented", "[Agents](AGENTS.md)"), 0),
            (row.format("implemented", ""), 1),
            (row.format("verified", ""), 1),
            (row.format("partial", "[Missing](missing.md)"), 1),
        ):
            with self.subTest(text=text):
                (self.aims / "AGENTS.md").touch()
                path.write_text(text, encoding="utf-8")
                self.assertEqual(len(check_state.check_requirements_map(self.aims)), findings)
        self.assertEqual(check_state.check_requirements_map(REPO_DIR), [])


if __name__ == "__main__":
    unittest.main()
