"""Tests of the AIMS content in the main directory.

See aims-development/doc/architecture.md, topics 1 to 3, 6 and 12.

These checks were tests of the generated AIMS until the generator was replaced by the project
template (TASK-0030); they now check the AIMS documents of this repository directly.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import controls
import impact_criteria
import registers
from frontmatter import read
from tests.aims_documents import REPO_DIR, aims_documents

SKELETON = [
    "policy",
    "processes",
    "registers",
    "issues",
    "templates",
    "skills",
    "scripts",
    "reports",
    ".githooks",
]
REQUIREMENTS_MAP = "iso42001-map.md"
STATUS_VALUES = {"open", "partial", "implemented", "verified"}
POLICY = "policy/control-of-documented-information.md"
ROLE_CATALOG = "policy/roles.md"
CONTEXT = "policy/context-of-the-organization.md"
AI_POLICY = "policy/ai-policy.md"
IMPACTS = "processes/ai-impact-assessment/ai-impact-assessment.md"
PROCESS = "processes/ai-risk-management/ai-risk-management.md"
REVIEWS = "reports/reviews.md"
AI_SYSTEMS = "reports/ai-systems.md"
EXCEPTIONS = "reports/exceptions.md"
# Meta information keys of every AIMS document (aims-development/doc/architecture.md, topic 3).
META_KEYS = {"id", "type", "title", "iso", "owner", "status", "approval", "reviewed", "next_review"}
AIMS_STATES = {"template-development", "initialized", "in-setup", "operational"}
# Git identity for the commits in the test repository, independent of the developer's
# configuration.
GIT_ENV = {
    "GIT_AUTHOR_NAME": "Test",
    "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "Test",
    "GIT_COMMITTER_EMAIL": "test@example.com",
}


class AimsContentTest(unittest.TestCase):
    def assertApprovers(self, data):
        """Check that a document with approval: yes names at least one approving role."""
        self.assertEqual(data["approval"], "yes")
        approvers = data.get("approvers")
        self.assertIsInstance(approvers, list)
        self.assertTrue(approvers, "approvers must name at least one role")

    def test_has_the_aims_skeleton(self):
        for directory in SKELETON:
            self.assertTrue((REPO_DIR / directory).is_dir(), directory)
        self.assertFalse((REPO_DIR / "aims-template").exists())
        self.assertFalse((REPO_DIR / "generator").exists())
        self.assertTrue((REPO_DIR / "CLAUDE.md").is_file())
        self.assertTrue((REPO_DIR / ".claude" / "skills").is_symlink())

    def test_agents_md_has_the_meta_information_and_both_sections(self):
        data, body = read(REPO_DIR / "AGENTS.md")
        self.assertEqual(data["id"], "AIMS")
        self.assertIn(data["aims_state"], AIMS_STATES)
        self.assertNotIn("generator_version", data)
        self.assertIn("\n## Operating the AIMS\n", body)
        self.assertIn("\n## Changing the AIMS\n", body)
        self.assertEqual(body.count("\n### ISO/IEC 42001 source\n"), 1)
        self.assertNotIn("\n\n\n", body)

    def test_all_front_matter_is_readable_and_has_no_old_placeholders(self):
        for path in aims_documents():
            with self.subTest(document=str(path.relative_to(REPO_DIR))):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("{{", text)
                if text.startswith("---"):
                    read(path)

    def test_policy_on_documented_information(self):
        data, _ = read(REPO_DIR / POLICY)
        self.assertEqual(data["id"], "POL-0001")
        self.assertIn("7.5", data["iso"])
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertApprovers(data)
        self.assertIn(f"]({POLICY})", (REPO_DIR / "AGENTS.md").read_text(encoding="utf-8"))

        _, map_body = read(REPO_DIR / REQUIREMENTS_MAP)
        row = next(line for line in map_body.splitlines() if line.startswith("| 7.5 "))
        self.assertIn(f"]({POLICY})", row)

    def test_role_catalog(self):
        data, body = read(REPO_DIR / ROLE_CATALOG)
        self.assertEqual(data["id"], "POL-0002")
        self.assertIn("5.3", data["iso"])
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertApprovers(data)
        self.assertIn('<a id="ai-officer"></a>AI Officer', body)
        self.assertIn(f"]({ROLE_CATALOG})", (REPO_DIR / "AGENTS.md").read_text(encoding="utf-8"))

    def test_context_of_the_organization(self):
        data, _ = read(REPO_DIR / CONTEXT)
        self.assertEqual(data["id"], "POL-0003")
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertApprovers(data)
        self.assertIn(f"]({CONTEXT})", (REPO_DIR / "AGENTS.md").read_text(encoding="utf-8"))

        _, map_body = read(REPO_DIR / REQUIREMENTS_MAP)
        for chapter in ("4.1", "4.2", "4.3", "4.4"):
            with self.subTest(chapter=chapter):
                self.assertIn(chapter, data["iso"])
                row = next(
                    line for line in map_body.splitlines() if line.startswith(f"| {chapter} ")
                )
                self.assertIn(f"]({CONTEXT})", row)

    def test_ai_policy(self):
        data, _ = read(REPO_DIR / AI_POLICY)
        self.assertEqual(data["id"], "POL-0004")
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertEqual(data["owner"], "AI Officer")
        self.assertApprovers(data)
        self.assertIn("Top management", data["approvers"])

        _, map_body = read(REPO_DIR / REQUIREMENTS_MAP)
        for requirement in ("5.2", "6.2", "A.2.2", "A.2.3", "A.2.4"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, data["iso"])
                row = next(
                    line for line in map_body.splitlines() if line.startswith(f"| {requirement} ")
                )
                self.assertIn(f"]({AI_POLICY})", row)

    def test_the_policy_describes_the_structure(self):
        _, body = read(REPO_DIR / CONTEXT)
        structure = body.split("\n### Structure of the AIMS\n", 1)[1]
        described = set(re.findall(r"^\| \[?`([^`]+)`", structure, re.M))
        expected = {f"{name}/" for name in SKELETON} | {REQUIREMENTS_MAP}
        # An organization that does not use GitHub may delete the workflow and its row.
        if any((REPO_DIR / ".github" / "workflows").glob("*")):
            expected.add(".github/workflows/")
        # An organization may add its own directories.
        self.assertEqual(expected - described, set())
        self.assertIn("`aims-development/` does not belong to the AIMS itself", structure)
        self.assertNotIn("setup/", structure)
        # A new script needs no change of the policy.
        self.assertNotIn(".py", structure)
        self.assertNotIn("](../AGENTS.md)", body)

    def test_register_of_ai_systems(self):
        template = "templates/registers/ai-system/ai-system.md"
        for name in ("registers/ai-systems", template, AI_SYSTEMS):
            self.assertTrue((REPO_DIR / name).exists(), name)
        self.assertIn(f"](../{AI_SYSTEMS})", (REPO_DIR / CONTEXT).read_text(encoding="utf-8"))
        self.assertEqual(registers.check_entries(REPO_DIR), [])

    def test_register_of_exceptions(self):
        for name in ("registers/exceptions", "templates/registers/exception.md"):
            self.assertTrue((REPO_DIR / name).exists(), name)
        text = (REPO_DIR / AI_POLICY).read_text(encoding="utf-8")
        section = text.split("\n## 6. Exceptions\n", 1)[1].split("\n## ", 1)[0]
        for target in (EXCEPTIONS, "registers/exceptions/"):
            self.assertIn(f"](../{target})", section)
        for role in ("ai-officer", "top-management"):
            self.assertIn(f"](roles.md#{role})", section)

    def test_register_of_ai_objectives(self):
        for name in ("registers/objectives", "templates/registers/objective.md"):
            self.assertTrue((REPO_DIR / name).exists(), name)
        text = (REPO_DIR / AI_POLICY).read_text(encoding="utf-8")
        section = text.split("\n## 4. AI objectives\n", 1)[1].split("\n## ", 1)[0]
        for target in ("registers/objectives/", "reports/objectives.md"):
            self.assertIn(f"](../{target})", section)
        examples = (REPO_DIR / "skills/add-objective/examples.md").read_text(encoding="utf-8")
        for area in ("development", "use", "AIMS"):
            self.assertIn(f"(area `{area}`)", examples)

    def test_risk_management(self):
        for name in ("registers/risks", "templates/registers/risk.md"):
            self.assertTrue((REPO_DIR / name).exists(), name)
        text = (REPO_DIR / PROCESS).read_text(encoding="utf-8")
        for target in (POLICY, CONTEXT, AI_POLICY, "registers/risks/", "reports/risks.md"):
            self.assertIn(f"](../../{target}", text)
        steps = text.split("\n## 2. Steps\n", 1)[1].split("\n## ", 1)[0]
        self.assertEqual(len(re.findall(r"^\| \d\. ", steps, re.M)), 7)
        self.assertIn("\n## 7. Relations to other parts of the AIMS\n", text)
        policy = (REPO_DIR / POLICY).read_text(encoding="utf-8")
        self.assertIn(f"](../{PROCESS})", policy.split("\n## 5. ")[1].split("\n## 6. ")[0])

    def test_impact_assessment(self):
        process, text = read(REPO_DIR / IMPACTS)
        months = process["assessment_months"]
        self.assertIn(f"- at least every {months} months, or earlier", text)
        for result in impact_criteria.RESULTS:
            self.assertIn(f"\n| `{result}` |", text)
        for heading in ("When an assessment is made", "Steps", "Rating", "Approval", "Retention"):
            self.assertRegex(text, rf"(?m)^## \d\. {heading}$")
        self.assertIn("](../../reports/impact-assessments.md)", self.sources_of_the_risks())
        policy = (REPO_DIR / POLICY).read_text(encoding="utf-8")
        self.assertIn(f"](../{IMPACTS})", policy.split("\n## 5. ")[1].split("\n## 6. ")[0])
        template = "templates/registers/ai-system/ai-system.md"
        text = (REPO_DIR / template).read_text(encoding="utf-8")
        self.assertNotIn("links to the risk and impact assessments", text)

    def sources_of_the_risks(self):
        text = (REPO_DIR / PROCESS).read_text(encoding="utf-8")
        return text.split("\n## 3. Sources\n", 1)[1].split("\n## ", 1)[0]

    def test_statement_of_applicability(self):
        self.assertEqual(controls.statement_errors(REPO_DIR), [])
        data, _ = read(REPO_DIR / controls.STATEMENT)
        self.assertEqual(data["approvers"], ["Top management"])
        for name in (CONTEXT, REQUIREMENTS_MAP, PROCESS):
            text = (REPO_DIR / name).read_text(encoding="utf-8")
            self.assertIn("statement-of-applicability.md)", text)
            self.assertNotIn("Not applicable:", text)
        report = (REPO_DIR / "reports/statement-of-applicability.md").read_text(encoding="utf-8")
        for control in controls.ANNEX_A:
            self.assertIn(f"\n| {control} ", report)
        for target in re.findall(r"\]\(([^)#]+)", report):
            self.assertTrue((REPO_DIR / "reports" / target).exists(), target)

    def test_review_report_is_up_to_date(self):
        data, body = read(REPO_DIR / REVIEWS)
        self.assertEqual(data["id"], "REP-0001")
        self.assertIn(f"](../{POLICY})", body)
        for report in sorted((REPO_DIR / "reports").glob("*.md")):
            for directory in ("aims-development/", "issues/", "setup/", "templates/"):
                if report.name == "statement-of-applicability.md" and directory == "templates/":
                    continue  # the links of the requirements map, which can name templates
                with self.subTest(report=report.name, directory=directory):
                    self.assertNotIn(f"](../{directory}", report.read_text(encoding="utf-8"))
        # S603: the test runs the report runner with fixed arguments.
        result = subprocess.run(  # noqa: S603
            [sys.executable, "scripts/reports.py", "--check"],
            cwd=REPO_DIR,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_requirements_map(self):
        path = REPO_DIR / REQUIREMENTS_MAP
        data, body = read(path)
        self.assertEqual(data["id"], "MAP-0001")
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertApprovers(data)
        self.assertIn("(iso42001-map.md)", (REPO_DIR / "AGENTS.md").read_text(encoding="utf-8"))

        rows = [line for line in body.splitlines() if line.startswith("| ")]
        headers = [row for row in rows if row.startswith("| Requirement ")]
        self.assertEqual(len(headers), 3)
        for header in headers:
            cells = [cell.strip() for cell in header.strip("|").split("|")]
            self.assertEqual(cells, ["Requirement", "Status", "Implementation"])
        requirements = [row.split()[1] for row in rows if row not in headers]
        self.assertIn("4.1", requirements)
        self.assertIn("10.2", requirements)
        self.assertIn("A.2.2", requirements)
        self.assertIn("A.10.4", requirements)
        for row in rows:
            if row not in headers:
                status = row.strip("|").split("|")[1].strip()
                self.assertIn(status, STATUS_VALUES, row)

        for target in re.findall(r"\]\(([^)#]+)", body):
            if "://" not in target:
                self.assertTrue((path.parent / target).exists(), target)


class PreCommitHookTest(unittest.TestCase):
    """The pre-commit hook updates the review report with every commit."""

    def setUp(self):
        patcher = mock.patch.dict(os.environ, GIT_ENV)
        patcher.start()
        self.addCleanup(patcher.stop)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        for directory in ("policy", "scripts", ".githooks"):
            shutil.copytree(
                REPO_DIR / directory,
                self.aims / directory,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        shutil.copy(REPO_DIR / ".gitignore", self.aims / ".gitignore")
        self.git("init", "-q")
        self.git("config", "core.hooksPath", ".githooks")
        self.git("add", ".")
        self.git("commit", "-q", "-m", "Initial commit")

    def git(self, *args):
        return self.run_git(*args).stdout

    def run_git(self, *args):
        # S603, S607: the tests call git with fixed arguments and without a shell; git is
        # found via PATH on purpose.
        return subprocess.run(  # noqa: S603
            ["git", *args],  # noqa: S607
            cwd=self.aims,
            check=True,
            capture_output=True,
            text=True,
        )

    def test_the_hook_updates_the_review_report_with_every_commit(self):
        self.assertIn(REVIEWS, self.git("ls-files").splitlines())
        policy = self.aims / POLICY
        # In an AIMS in operation, the policy already has a date.
        text, count = re.subn(
            r"^next_review:.*$",
            "next_review: 2099-03-31",
            policy.read_text(encoding="utf-8"),
            count=1,
            flags=re.M,
        )
        self.assertEqual(count, 1)
        policy.write_text(text, encoding="utf-8")
        self.git("add", POLICY)
        commit = self.run_git("commit", "-q", "-m", "Plan the next review")
        self.assertEqual((commit.stdout, commit.stderr), ("", ""))

        committed = self.git("show", f"HEAD:{REVIEWS}")
        self.assertIn("| 2099-03-31 | [Control of documented information]", committed)
        self.assertEqual(self.git("status", "--porcelain"), "")


if __name__ == "__main__":
    unittest.main()
