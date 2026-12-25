"""Tests of the setup script setup/scripts/setup_aims.py.

Every test runs the scripts in an initialized temporary copy of this repository.
"""

import re
import shutil
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor

from frontmatter import read
from tests.template_copy import HAS_CHECK_TOOLS, INIT_SCRIPT, TemplateCopyTest, run

SCRIPT = "setup/scripts/setup_aims.py"
KEY = "organization_name"
NAME = 'Müller & Söhne: "AI" GmbH'
POLICY = "policy/control-of-documented-information.md"
POLICY_ANSWERS = {
    "git_server": "GitLab of Müller & Söhne",
    "git_server_url": "https://git.example.com/aims?a=1&b=2",
    "review_interval": "every 6 months",
    "retention_period": "10 years",
    "document_copies": "PDF export on request from the AI Officer",
}
CONTEXT = "policy/context-of-the-organization.md"
SOURCE_SECTION = "\n### ISO/IEC 42001 source\n"


class SetupAimsTest(TemplateCopyTest):
    @classmethod
    def prepare(cls):
        super().prepare()
        run(cls, sys.executable, INIT_SCRIPT, stdin="yes\n").check_returncode()

    def setup_aims(self, *args):
        return self.run_command(sys.executable, SCRIPT, *args)

    def succeed(self, *args):
        result = self.setup_aims(*args)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def assertRefused(self, message, *args):
        """Check that the command fails with MESSAGE and changes nothing."""
        before = self.git("diff"), self.git("status", "--porcelain")
        result = self.setup_aims(*args)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(message, result.stderr)
        self.assertEqual((self.git("diff"), self.git("status", "--porcelain")), before)

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)

    def agents(self):
        return read(self.aims / "AGENTS.md")

    def fill_in_the_context(self):
        """Fill in the context of the organization, which no setup task does yet (TASK-0020)."""
        path = self.aims / CONTEXT
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"^TO-BE-SET\(interested_parties\)$", "| a | b | c |", text, flags=re.M)
        text = re.sub(r"^TO-BE-SET\(\w+_issues\)$", "| a | b |", text, flags=re.M)
        path.write_text(re.sub(r"TO-BE-SET\(\w+\)", "Text", text), encoding="utf-8")

    def complete_all_but_the_final_task(self):
        self.succeed("next")
        self.succeed("set", "organization_name", NAME)
        self.succeed("done", "SETUP-01")
        self.commit("SETUP-01: Name of the organization")
        self.succeed("set-iso-source", "--none")
        self.succeed("done", "SETUP-02")
        self.commit("SETUP-02: Source of the ISO/IEC 42001 text")
        for key, value in POLICY_ANSWERS.items():
            self.succeed("set", key, value)
        self.fill_in_the_context()
        self.succeed("done", "SETUP-03")
        self.commit("SETUP-03: Management of documented information")

    def test_sets_up_the_aims(self):
        output = self.succeed("next")
        self.assertIn("The state is now 'in-setup'.", output)
        self.assertIn("(0 of 4 done): SETUP-01", output)
        self.assertIn("## Questions", output)
        self.assertEqual(self.agents()[0]["aims_state"], "in-setup")
        self.assertNotIn("The state is now", self.succeed("next"))

        self.complete_all_but_the_final_task()
        data, body = self.agents()
        self.assertEqual(data["organization"], NAME)
        self.assertIn(f"# AGENTS.md: AI management system of {NAME}\n", body)
        self.assertIn("(3 of 4 done): SETUP-04", self.succeed("next"))
        in_setup = self.aims.with_name("in-setup")
        shutil.copytree(self.aims, in_setup, symlinks=True)

        self.assertIn("All checks passed", self.succeed("finish", "--check"))
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.succeed("finish")
        self.assertFalse((self.aims / "setup").exists())
        data, body = self.agents()
        self.assertEqual(data["aims_state"], "operational")
        self.assertIn(SOURCE_SECTION, body)
        self.assertIn("\n## Operating the AIMS\n", body)
        self.commit("Finish the setup of the AIMS")
        self.assertEqual(self.git("rev-list", "--count", "HEAD"), "5")

        for path in self.aims.rglob("*.md"):
            with self.subTest(file=path.relative_to(self.aims).as_posix()):
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"setup/|check_state|Setup of the AIMS|TO-BE-SET\(")

        if HAS_CHECK_TOOLS:
            with ThreadPoolExecutor() as pool:
                checks = pool.map(
                    lambda cwd: self.run_command("bash", "scripts/check.sh", cwd=cwd),
                    (in_setup, self.aims),
                )
            for state, result in zip(("in-setup", "operational"), checks, strict=True):
                with self.subTest(state=state):
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_commands_need_the_state_in_setup(self):
        for args in (
            ("done", "SETUP-01"),
            ("set", "organization_name", NAME),
            ("set-iso-source", "--none"),
            ("finish",),
        ):
            with self.subTest(command=args[0]):
                self.assertRefused("must be 'in-setup'", *args)

    def test_rejects_an_invalid_name(self):
        self.succeed("next")
        for name in ("", "  ", "Two\nlines", "[a, b]", "a | b", "TO-BE-SET(git_server)"):
            with self.subTest(name=name):
                self.assertRefused("the value of 'organization_name'", "set", KEY, name)

    def test_rejects_setting_the_name_twice(self):
        self.succeed("next")
        self.succeed("set", "organization_name", NAME)
        self.assertRefused("no value to fill in for", "set", KEY, "Other")
        self.assertRefused("document_copies, external_issues, git_server", "set", "unknown", "x")

    def test_fills_in_the_policy(self):
        self.succeed("next")
        for key, value in POLICY_ANSWERS.items():
            self.succeed("set", key, value)
        text = (self.aims / POLICY).read_text(encoding="utf-8")
        self.assertNotIn("TO-BE-SET", text)
        table, body = text.split("\n## 1. ", 1)
        for key, value in POLICY_ANSWERS.items():
            with self.subTest(key=key):
                self.assertIn(value, "".join(re.findall(r"^\|.*$", table, re.M)))
                self.assertIn(value, body)

    def test_rejects_invalid_answers_for_the_policy(self):
        self.succeed("next")
        for value in ("", "a\nb", "a | b"):
            with self.subTest(value=value):
                self.assertRefused(
                    "the value of 'review_interval'", "set", "review_interval", value
                )
        for url in (
            "git.example.com",
            "ssh://git.example.com",
            "https://",
            "https://a b",
            "http://[",
        ):
            with self.subTest(url=url):
                self.assertRefused("not a valid http(s) URL", "set", "git_server_url", url)

    def test_prints_utf8_on_every_system(self):
        self.env["PYTHONIOENCODING"] = "cp1252"  # as on Windows
        self.succeed("next")
        self.assertIn("Łódź GmbH", self.succeed("set", KEY, "Łódź GmbH"))

    def test_sets_replaces_and_removes_the_iso_source(self):
        self.succeed("next")
        url = "https://example.com/iso#42001"
        directory = self.aims.with_name("ISO copy")
        directory.mkdir()
        for source, stored in ((url, url), (str(directory), str(directory))):
            with self.subTest(source=source):
                self.succeed("set-iso-source", source)
                data, body = self.agents()
                self.assertEqual(data["iso_source"], stored)
                self.assertIn(SOURCE_SECTION, body)
        self.succeed("set-iso-source", "--none")
        data, body = self.agents()
        self.assertNotIn("iso_source", data)
        self.assertIn(SOURCE_SECTION, body)

    def test_rejects_an_invalid_iso_source(self):
        self.succeed("next")
        for source, message in (
            ("", "is empty"),
            ("/does/not/exist", "does not exist"),
            ("ftp://example.com/iso", "not a valid http(s) URL"),
            ("https://", "not a valid http(s) URL"),
            ("doc", "outside this repository"),
        ):
            with self.subTest(source=source):
                self.assertRefused(message, "set-iso-source", source)

    def test_done_keeps_the_order_of_the_setup_tasks(self):
        self.succeed("next")
        self.assertRefused("unknown setup task", "done", "SETUP-99")
        self.assertRefused("still open: SETUP-01", "done", "SETUP-02")
        self.assertRefused("the final setup task", "done", "SETUP-04")
        self.succeed("done", "SETUP-01")
        self.assertRefused("already done", "done", "SETUP-01")

    def test_finish_reports_all_findings_and_changes_nothing(self):
        self.succeed("next")
        for args in (("finish",), ("finish", "--check")):
            with self.subTest(args=args):
                self.assertRefused("uncommitted changes", *args)
                self.assertRefused("SETUP-01 is still open", *args)
                self.assertRefused("SETUP-02 is still open", *args)
                self.assertRefused("not filled in: TO-BE-SET(organization_name)", *args)

    def test_finish_refuses_uncommitted_changes(self):
        self.complete_all_but_the_final_task()
        (self.aims / "new.txt").touch()
        self.assertRefused("uncommitted changes", "finish")

    def test_finish_keeps_setup_if_the_state_check_fails(self):
        self.complete_all_but_the_final_task()
        with (self.aims / "README.md").open("a", encoding="utf-8") as file:
            file.write("\n## Notes\n\nSee setup/README.md.\n")
        self.commit("Another reference to setup/")
        result = self.setup_aims("finish")
        self.assertEqual(result.returncode, 1)
        self.assertIn("still refers to setup/", result.stderr)
        self.assertIn("git checkout -- AGENTS.md README.md", result.stderr)
        self.assertTrue((self.aims / "setup" / "README.md").is_file())
        self.git("checkout", "--", "AGENTS.md", "README.md")
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.agents()[0]["aims_state"], "in-setup")


if __name__ == "__main__":
    unittest.main()
