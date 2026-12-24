"""Tests of the AIMS content in the main directory (doc/architecture.md, topics 1 to 3, 6 and 12).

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

from frontmatter import read
from tests.aims_documents import REPO_DIR, aims_documents

SKELETON = ["policy", "processes", "registers", "skills", "scripts", "reports", ".githooks"]
REQUIREMENTS_MAP = "iso42001-map.md"
STATUS_VALUES = {"open", "partial", "implemented", "verified"}
POLICY = "policy/control-of-documented-information.md"
ROLE_CATALOG = "policy/roles.md"
REVIEWS = "reports/reviews.md"
# Meta information keys of every AIMS document (doc/architecture.md, topic 3).
META_KEYS = {"id", "type", "title", "iso", "owner", "status", "approval", "reviewed", "next_review"}
AIMS_STATES = {"template-development", "initialized", "in-setup", "operational"}
# Placeholders for the values the setup fills in (doc/architecture.md, topic 1).
PLACEHOLDER = re.compile(r"TO-BE-SET\(([a-z_]+)\)")
# The placeholders left in the template, per file. TASK-0031 and TASK-0032 check them per
# state; the setup fills them in.
EXPECTED_PLACEHOLDERS = {"AGENTS.md": ["organization_name", "organization_name"]}
# Git identity for the commits in the test repository, independent of the developer's
# configuration.
GIT_ENV = {
    "GIT_AUTHOR_NAME": "Test",
    "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "Test",
    "GIT_COMMITTER_EMAIL": "test@example.com",
}


def placeholders() -> dict[str, list[str]]:
    """Return the placeholders in the AIMS documents: file -> keys, in the order found."""
    found = {}
    for path in aims_documents():
        keys = PLACEHOLDER.findall(path.read_text(encoding="utf-8"))
        if keys:
            found[path.relative_to(REPO_DIR).as_posix()] = keys
    return found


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
        self.assertEqual(body.count("<!-- iso-source:begin -->"), 1)
        self.assertEqual(body.count("<!-- iso-source:end -->"), 1)
        self.assertNotIn("\n\n\n", body)

    def test_all_front_matter_is_readable_and_has_no_old_placeholders(self):
        for path in aims_documents():
            with self.subTest(document=str(path.relative_to(REPO_DIR))):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("{{", text)
                if text.startswith("---"):
                    read(path)

    def test_lists_the_placeholders(self):
        self.assertEqual(placeholders(), EXPECTED_PLACEHOLDERS)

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

    def test_review_report_is_up_to_date(self):
        data, body = read(REPO_DIR / REVIEWS)
        self.assertEqual(data["id"], "REP-0001")
        self.assertIn(f"](../{POLICY})", body)
        for directory in ("aitasks/", "doc/", "tests/"):
            self.assertNotIn(f"](../{directory}", body)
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
        self.assertEqual(len(headers), 2)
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
        # S603, S607: the tests call git with fixed arguments and without a shell; git is
        # found via PATH on purpose.
        return subprocess.run(  # noqa: S603
            ["git", *args],  # noqa: S607
            cwd=self.aims,
            check=True,
            capture_output=True,
            text=True,
        ).stdout

    def test_the_hook_updates_the_review_report_with_every_commit(self):
        self.assertIn(REVIEWS, self.git("ls-files").splitlines())
        policy = self.aims / POLICY
        text = policy.read_text(encoding="utf-8").replace(
            "next_review:\n", "next_review: 2027-03-31\n", 1
        )
        policy.write_text(text, encoding="utf-8")
        self.git("add", POLICY)
        self.git("commit", "-q", "-m", "Plan the next review")

        committed = self.git("show", f"HEAD:{REVIEWS}")
        self.assertIn("| 2027-03-31 | [Control of documented information]", committed)
        self.assertEqual(self.git("status", "--porcelain"), "")


if __name__ == "__main__":
    unittest.main()
