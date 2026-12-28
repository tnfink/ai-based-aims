"""Tests of the script for the register entries (scripts/registers.py) and of their overview.

Every test works in a temporary AIMS with the templates of this repository.
"""

import contextlib
import io
import shutil
import tempfile
import unittest
from pathlib import Path

import registers
import reports
from frontmatter import read
from tests.aims_documents import REPO_DIR

DIRECTORY = "registers/ai-systems"
ANSWERS = {
    "title": 'Übersetzer \\1 "Plus" | Pro',
    "purpose": "Translates letters | mails of customers.",
    "organization_roles": "AI customer, AI producer",
    "life_cycle_state": "operation",
    "responsible": "Head of Sales",
}


class RegistersTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        shutil.copytree(REPO_DIR / "templates", self.aims / "templates")

    def run_script(self, script, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = script.main(list(argv), aims_dir=self.aims)
        return code, out.getvalue(), err.getvalue()

    def new(self, **changes):
        options = []
        for key, value in (ANSWERS | changes).items():
            if value is not None:
                options += [f"--{key.replace('_', '-')}", value]
        return self.run_script(registers, "new", "ai-system", *options)

    def create(self, **changes):
        code, out, err = self.new(**changes)
        self.assertEqual((code, err), (0, ""))
        return self.aims / out.strip()

    def replace(self, path, old, new):
        text = path.read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, old)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def entries(self):
        return sorted(path.name for path in (self.aims / DIRECTORY).glob("*"))

    def test_creates_an_entry_from_the_template(self):
        path = self.create()
        self.assertEqual(path, self.aims / DIRECTORY / "AIS-0001.md")
        data, body = read(path)
        template, template_body = read(self.aims / "templates/registers/ai-system.md")
        self.assertEqual(data.keys(), template.keys())
        expected = ANSWERS | {
            "id": "AIS-0001",
            "organization_roles": ["AI customer", "AI producer"],
            "owner": "AI system owner",
            "status": "draft",
            "approval": "no",
        }
        self.assertLessEqual(expected.items(), data.items())
        self.assertTrue(body.startswith(f"# {ANSWERS['title']}\n\n## Description\n\nNot known"))
        self.assertNotIn("<!--", body)
        for line in template_body.splitlines():
            if line.startswith("##"):
                self.assertIn(f"\n{line}\n\n", body)
        self.assertEqual(self.run_script(registers, "check"), (0, "", ""))

    def test_assigns_consecutive_ids_also_after_a_withdrawal(self):
        self.create()
        second = self.create(title="Second")
        self.assertEqual(self.entries(), ["AIS-0001.md", "AIS-0002.md"])
        self.replace(second, "status: draft", "status: withdrawn")
        self.create(title="Third")
        self.assertEqual(self.entries(), ["AIS-0001.md", "AIS-0002.md", "AIS-0003.md"])
        self.assertEqual(registers.check_entries(self.aims), [])

    def test_refuses_missing_and_invalid_values(self):
        for key, value, message in (
            *((key, None, f"'{key}' is missing") for key in ANSWERS),
            ("title", "  ", "'title' is missing"),
            ("organization_roles", " , ", "'organization_roles' is missing"),
            ("organization_roles", "AI customer, Boss", "'Boss' is not one of: AI provider"),
            ("life_cycle_state", "running", "'running' is not one of: planned"),
            ("purpose", "Two\nlines", "invalid value"),
            ("purpose", "One\nstatus: active", "invalid value"),
            ("purpose", "One\nnote: more", "cannot be stored"),
            ("title", "[Beta] chat", "invalid value"),
            ("title", "[Beta]", "cannot be stored"),
        ):
            with self.subTest(key=key, value=value):
                code, out, err = self.new(**{key: value})
                self.assertEqual((code, out), (1, ""))
                self.assertIn(message, err)
                self.assertEqual(self.entries(), [])

    def test_check_finds_errors_in_the_entries(self):
        self.create()
        for old, new, message in (
            ("id: AIS-0001", "id: AIS-0007", "'id' is not 'AIS-0001'"),
            ("owner: AI system owner", "owner: AI Officer", "'owner' is not 'AI system owner'"),
            ("responsible: Head of Sales", "responsible:", "'responsible' is missing"),
            ("purpose: Translates", "aim: Translates", "'purpose' is missing"),
            ("AI customer, AI producer", "AI customer, Boss", "'Boss' is not one of"),
            ("[AI customer, AI producer]", "AI customer", "must be a list"),
            ("_state: operation", "_state: running", "'running' is not one of"),
            ("status: draft", "  status: draft", "indentation is not allowed"),
        ):
            with self.subTest(error=message):
                path = self.aims / DIRECTORY / "AIS-0001.md"
                original = path.read_text(encoding="utf-8")
                self.replace(path, old, new)
                code, _, err = self.run_script(registers, "check")
                self.assertEqual(code, 1)
                self.assertIn("registers/ai-systems/AIS-0001.md", err)
                self.assertIn(message, err)
                path.write_text(original, encoding="utf-8")

    def test_check_finds_duplicate_ids_and_wrong_file_names(self):
        path = self.create()
        shutil.copy(path, path.with_name("AIS-0002.md"))
        findings = "\n".join(registers.check_entries(self.aims))
        self.assertIn("the ID 'AIS-0001' is used 2 times", findings)
        self.assertIn("AIS-0002.md: 'id' is not 'AIS-0002'", findings)
        path.with_name("AIS-0002.md").rename(path.with_name("translator.md"))
        findings = "\n".join(registers.check_entries(self.aims))
        self.assertIn("translator.md: the name is not AIS-<NNNN>.md", findings)

    def test_overview_lists_the_ai_systems(self):
        self.create()
        self.create(title="Second", life_cycle_state="planned", organization_roles="AI partner")
        self.replace(self.create(title="Old"), "status: draft", "status: withdrawn")
        self.assertEqual(self.run_script(reports)[0], 0)
        code, _, err = self.run_script(reports, "--check")
        self.assertEqual((code, err), (0, ""))
        data, body = read(self.aims / "reports/ai-systems.md")
        self.assertEqual(data["id"], "REP-0002")
        self.assertEqual(
            [line for line in body.splitlines() if "AIS-" in line],
            [
                "| [AIS-0001](../registers/ai-systems/AIS-0001.md) "
                '| Übersetzer \\1 "Plus" \\| Pro | Translates letters \\| mails of customers. '
                "| AI customer, AI producer | operation | Head of Sales |",
                "| [AIS-0002](../registers/ai-systems/AIS-0002.md) | Second "
                "| Translates letters \\| mails of customers. | AI partner | planned "
                "| Head of Sales |",
            ],
        )

    def test_overview_of_an_empty_register(self):
        self.assertEqual(self.run_script(reports)[0], 0)
        _, body = read(self.aims / "reports/ai-systems.md")
        self.assertIn("| No AI system is registered. |", body)


if __name__ == "__main__":
    unittest.main()
