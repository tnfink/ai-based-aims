"""Tests for the generation of an AIMS (python3 -m generator generate)."""

import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from frontmatter import read

from generator import __version__
from generator.__main__ import main

# Git identity for the commits in the generated repositories, independent of the developer's
# configuration.
GIT_ENV = {
    "GIT_AUTHOR_NAME": "Test",
    "GIT_AUTHOR_EMAIL": "test@example.com",
    "GIT_COMMITTER_NAME": "Test",
    "GIT_COMMITTER_EMAIL": "test@example.com",
}

# The input of the most tests: organization.md of a named project (doc/buildAndTest.md).
ORGANIZATION = "---\nid: ORG\nname: Demo GmbH\nproject: Demo AIMS\n---\n# Demo GmbH\n"
# The test project "SW Vendor" with fixed input data for everything the generator reads.
SW_VENDOR = Path(__file__).resolve().parent / "projects" / "sw-vendor"

SKELETON = ["policy", "processes", "registers", "skills", "scripts"]
REQUIREMENTS_MAP = "iso42001-map.md"
STATUS_VALUES = {"open", "partial", "implemented", "verified"}
POLICY = "policy/control-of-documented-information.md"
ROLE_CATALOG = "policy/roles.md"
REVIEWS = "reports/reviews.md"
# Meta information keys of every AIMS document (doc/architecture.md, topic 3).
META_KEYS = {"id", "type", "title", "iso", "owner", "status", "approval", "reviewed", "next_review"}


class GeneratorTest(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.dict(os.environ, GIT_ENV)
        patcher.start()
        self.addCleanup(patcher.stop)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.input = self.tmp / "input"
        self.input.mkdir()
        self.output = self.tmp / "aims"

    def write_organization(self, text):
        (self.input / "organization.md").write_text(text, encoding="utf-8")

    def run_main(self, *options):
        stderr = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(stderr):
            code = main(
                ["generate", "--input", str(self.input), "--output", str(self.output), *options]
            )
        return code, stderr.getvalue()

    def git(self, *args):
        # S603, S607: the tests call git with fixed arguments and without a shell; git is
        # found via PATH on purpose.
        return subprocess.run(  # noqa: S603
            ["git", *args],  # noqa: S607
            cwd=self.output,
            check=True,
            capture_output=True,
            text=True,
        ).stdout

    def test_generates_the_aims(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

        for directory in SKELETON:
            self.assertTrue((self.output / directory).is_dir(), directory)
        self.assertTrue((self.output / "CLAUDE.md").is_file())
        self.assertTrue((self.output / ".claude" / "skills").is_symlink())

        data, body = read(self.output / "AGENTS.md")
        self.assertEqual(data["organization"], "Demo GmbH")
        self.assertEqual(data["generator_version"], __version__)
        self.assertIn("Demo GmbH", body)
        self.assertNotIn("{{", body)
        self.assertNotIn("iso_source", data)
        self.assertNotIn("iso_source", body)
        self.assertNotIn("iso-source", body)
        self.assertIn("\n\n## Skills", body)
        self.assertNotIn("\n\n\n", body)

        self.assertEqual(self.git("rev-list", "--count", "HEAD").strip(), "1")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def assertApprovers(self, data):
        """Check that a document with approval: yes names at least one approving role."""
        self.assertEqual(data["approval"], "yes")
        approvers = data.get("approvers")
        self.assertIsInstance(approvers, list)
        self.assertTrue(approvers, "approvers must name at least one role")

    def test_generates_the_policy_on_documented_information(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

        data, body = read(self.output / POLICY)
        self.assertEqual(data["id"], "POL-0001")
        self.assertIn("7.5", data["iso"])
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertApprovers(data)
        self.assertNotIn("{{", body)
        index = (self.output / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn(f"]({POLICY})", index)

        _, map_body = read(self.output / REQUIREMENTS_MAP)
        row = next(line for line in map_body.splitlines() if line.startswith("| 7.5 "))
        self.assertIn(f"]({POLICY})", row)

    def test_generates_the_role_catalog(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

        data, body = read(self.output / ROLE_CATALOG)
        self.assertEqual(data["id"], "POL-0002")
        self.assertIn("5.3", data["iso"])
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertApprovers(data)
        self.assertNotIn("{{", body)
        self.assertIn('<a id="ai-officer"></a>AI Officer', body)
        index = (self.output / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn(f"]({ROLE_CATALOG})", index)

    def run_reports(self, *args):
        # S603: the tests run the report runner of the generated AIMS with fixed arguments.
        return subprocess.run(  # noqa: S603
            [sys.executable, "scripts/reports.py", *args],
            cwd=self.output,
            capture_output=True,
            text=True,
        )

    def test_generates_the_review_report_and_activates_the_hook(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

        self.assertEqual(self.git("config", "core.hooksPath").strip(), ".githooks")
        self.assertIn(REVIEWS, self.git("ls-files").splitlines())
        self.assertNotIn("__pycache__", self.git("ls-files"))
        data, body = read(self.output / REVIEWS)
        self.assertEqual(data["id"], "REP-0001")
        self.assertIn(f"](../{POLICY})", body)
        self.assertNotIn("{{", body)
        result = self.run_reports("--check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_the_hook_updates_the_review_report_with_every_commit(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

        policy = self.output / POLICY
        text = policy.read_text(encoding="utf-8").replace(
            "next_review:\n", "next_review: 2027-03-31\n", 1
        )
        policy.write_text(text, encoding="utf-8")
        self.git("add", POLICY)
        self.git("commit", "-q", "-m", "Plan the next review")

        committed = self.git("show", f"HEAD:{REVIEWS}")
        self.assertIn("| 2027-03-31 | [Control of documented information]", committed)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_generates_the_requirements_map(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

        path = self.output / REQUIREMENTS_MAP
        data, body = read(path)
        self.assertEqual(data["id"], "MAP-0001")
        self.assertTrue(META_KEYS <= data.keys(), META_KEYS - data.keys())
        self.assertApprovers(data)
        self.assertNotIn("{{", body)
        self.assertIn("(iso42001-map.md)", (self.output / "AGENTS.md").read_text(encoding="utf-8"))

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

    def test_stores_a_local_iso_source(self):
        self.write_organization(ORGANIZATION)
        source = self.tmp / "ISO 42001 source"
        source.mkdir()
        code, stderr = self.run_main("--iso-source", str(source))
        self.assertEqual(code, 0, stderr)

        data, body = read(self.output / "AGENTS.md")
        self.assertEqual(data["iso_source"], str(source.resolve()))
        self.assertEqual(data["organization"], "Demo GmbH")
        self.assertIn("## ISO/IEC 42001 source", body)
        self.assertIn("`iso_source`", body)
        self.assertNotIn("iso-source:", body)
        self.assertNotIn("{{", body)
        self.assertNotIn("\n\n\n", body)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_stores_an_iso_source_url(self):
        self.write_organization(ORGANIZATION)
        url = "https://docs.example.com/iso-42001/"
        code, stderr = self.run_main("--iso-source", url)
        self.assertEqual(code, 0, stderr)
        data, _ = read(self.output / "AGENTS.md")
        self.assertEqual(data["iso_source"], url)

    def test_fails_on_missing_iso_source_path(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main("--iso-source", str(self.tmp / "missing"))
        self.assertEqual(code, 1)
        self.assertIn("path not found", stderr)
        self.assertFalse(self.output.exists())

    def test_fails_on_multi_line_iso_source(self):
        self.write_organization(ORGANIZATION)
        code, stderr = self.run_main("--iso-source", "https://a.example.com/\nkey: x")
        self.assertEqual(code, 1)
        self.assertIn("single, non-empty line", stderr)
        self.assertFalse(self.output.exists())

    def test_accepts_an_empty_output_directory(self):
        self.write_organization(ORGANIZATION)
        self.output.mkdir()
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

    def test_fails_without_organization_file(self):
        code, stderr = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("organization.md not found", stderr)
        self.assertFalse(self.output.exists())

    def test_fails_without_name(self):
        self.write_organization("---\nid: ORG\nproject: Demo AIMS\n---\n")
        code, stderr = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("has no 'name'", stderr)

    def test_fails_without_project_name(self):
        for front_matter in ("name: Demo GmbH\n", "name: Demo GmbH\nproject:\n"):
            with self.subTest(front_matter=front_matter):
                self.write_organization(f"---\nid: ORG\n{front_matter}---\n")
                code, stderr = self.run_main()
                self.assertEqual(code, 1)
                self.assertIn("error: ", stderr)
                self.assertIn("has no 'project'", stderr)
                self.assertFalse(self.output.exists())

    def test_generates_the_aims_from_the_test_project_sw_vendor(self):
        self.input = SW_VENDOR
        code, stderr = self.run_main()
        self.assertEqual(code, 0, stderr)

        data, _ = read(self.output / "AGENTS.md")
        self.assertEqual(data["organization"], "SW Vendor GmbH")
        self.assertIn("project SW Vendor AIMS", self.git("log", "-1", "--format=%s"))
        for path in self.output.rglob("*"):
            if path.is_file() and ".git" not in path.relative_to(self.output).parts:
                text = path.read_text(encoding="utf-8", errors="replace")
                self.assertNotIn("{{", text, path)

    def test_fails_on_invalid_front_matter(self):
        self.write_organization("---\nname: {Demo}\n---\n")
        code, stderr = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("outside the allowed subset", stderr)

    def test_fails_on_non_empty_output_directory(self):
        self.write_organization(ORGANIZATION)
        self.output.mkdir()
        (self.output / "existing.md").write_text("x", encoding="utf-8")
        code, stderr = self.run_main()
        self.assertEqual(code, 1)
        self.assertIn("not empty", stderr)
        self.assertEqual(os.listdir(self.output), ["existing.md"])


if __name__ == "__main__":
    unittest.main()
