"""Tests of the script for the register entries (scripts/registers.py) and of their overview.

Every test works in a temporary AIMS with the templates of this repository.
"""

import contextlib
import io
import shutil
import tempfile
import unittest
from datetime import date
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
EXCEPTIONS = "registers/exceptions"
NAME = "AIS-0001-uebersetzer-1-plus-pro"
FILE = f"{NAME}/{NAME}.md"
EXCEPTION_FILE = "EXC-0001-test-of-a-new-tool.md"
TODAY = date(2027, 1, 31)
EXCEPTION = {
    "title": "Test of a new tool",
    "rule": "POL-0004, section Principles",
    "applies_to": "Sales | Support",
    "ai_systems": "AIS-0001",
    "start": "2027-01-31",
    "end": "2027-04-30",
    "responsible": "Head of Sales",
    "approvers": "AI Officer",
}


class RegisterTestCase(unittest.TestCase):
    TYPE = "ai-system"
    ANSWERS = ANSWERS
    DIRECTORY = DIRECTORY

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.aims = Path(tmp.name)
        shutil.copytree(REPO_DIR / "templates", self.aims / "templates")

    def run_script(self, script, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            options = {"today": TODAY} if script is registers else {}
            code = script.main(list(argv), aims_dir=self.aims, **options)
        return code, out.getvalue(), err.getvalue()

    def new(self, **changes):
        options = []
        for key, value in (self.ANSWERS | changes).items():
            if value is not None:
                options += [f"--{key.replace('_', '-')}", value]
        return self.run_script(registers, "new", self.TYPE, *options)

    def create(self, **changes):
        code, out, err = self.new(**changes)
        self.assertEqual((code, err), (0, ""))
        return self.aims / out.strip()

    def replace(self, path, old, new):
        text = path.read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, old)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def move(self, path, name):
        """Move the entry PATH to NAME in the register of AI systems, without an empty directory."""
        target = self.aims / DIRECTORY / name
        target.parent.mkdir(exist_ok=True)
        path.rename(target)
        if not any(path.parent.iterdir()):
            path.parent.rmdir()

    def entries(self):
        return sorted(path.name for path in (self.aims / self.DIRECTORY).glob("*"))


class RegistersTest(RegisterTestCase):
    def test_creates_an_entry_from_the_template(self):
        path = self.create()
        self.assertEqual(path, self.aims / DIRECTORY / FILE)
        data, body = read(path)
        template, template_body = read(self.aims / "templates/registers/ai-system/ai-system.md")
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
        self.assertEqual(self.entries(), [NAME, "AIS-0002-second"])
        self.replace(second, "status: draft", "status: withdrawn")
        self.create(title="Third")
        self.assertEqual(self.entries(), [NAME, "AIS-0002-second", "AIS-0003-third"])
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
                path = self.aims / DIRECTORY / FILE
                original = path.read_text(encoding="utf-8")
                self.replace(path, old, new)
                code, _, err = self.run_script(registers, "check")
                self.assertEqual(code, 1)
                self.assertIn(f"registers/ai-systems/{FILE}", err)
                self.assertIn(message, err)
                path.write_text(original, encoding="utf-8")

    def test_check_finds_duplicate_ids_and_wrong_file_names(self):
        path = self.create()
        shutil.copy(path, path.with_name("AIS-0002-copy.md"))
        findings = "\n".join(registers.check_entries(self.aims))
        self.assertIn("the ID 'AIS-0001' is used 2 times", findings)
        self.assertIn("AIS-0002-copy.md: 'id' is not 'AIS-0002'", findings)
        path.with_name("AIS-0002-copy.md").rename(path.with_name("translator.md"))
        findings = "\n".join(registers.check_entries(self.aims))
        self.assertIn("translator.md: the name is not AIS-<NNNN>-<short name>.md", findings)

    def test_the_file_name_is_only_the_id_if_nothing_is_left_of_the_title(self):
        path = self.create(title="日本")
        self.assertEqual(path, self.aims / DIRECTORY / "AIS-0001/AIS-0001.md")
        self.assertEqual(registers.check_entries(self.aims), [])

    def test_check_finds_a_missing_short_name(self):
        self.move(self.create(), "AIS-0001/AIS-0001.md")
        self.assertEqual(
            registers.check_entries(self.aims),
            [
                f"{DIRECTORY}/AIS-0001/AIS-0001.md: the short name is missing; "
                f"expected path: {DIRECTORY}/{FILE}"
            ],
        )
        # The next ID takes entries with and without a short name into account.
        self.assertEqual(self.create(title="Second").name, "AIS-0002-second.md")

    def test_check_finds_an_entry_in_the_old_place(self):
        path = self.create()
        for old, reason in (
            (f"{NAME}.md", "the entry has no directory of its own"),
            (
                "AIS-0001.md",
                "the short name is missing and the entry has no directory of its own",
            ),
        ):
            with self.subTest(name=old):
                self.move(path, old)
                path = self.aims / DIRECTORY / old
                self.assertEqual(
                    registers.check_entries(self.aims),
                    [f"{DIRECTORY}/{old}: {reason}; expected path: {DIRECTORY}/{FILE}"],
                )
        # Until it is moved, it is still found: its ID is not used again, and the report shows it.
        self.assertEqual(self.create(title="Second").name, "AIS-0002-second.md")
        self.assertEqual(registers.entry_ids(self.aims, "ai-system"), {"AIS-0001", "AIS-0002"})
        self.assertEqual(self.run_script(reports)[0], 0)
        report = (self.aims / "reports/ai-systems.md").read_text(encoding="utf-8")
        self.assertIn("(../registers/ai-systems/AIS-0001.md)", report)

    def test_check_finds_wrong_and_empty_directories(self):
        path = self.create()
        path.parent.rename(path.parent.with_name("chat"))
        (self.aims / DIRECTORY / "AIS-0002-empty/impact-assessments").mkdir(parents=True)
        self.assertEqual(
            registers.check_entries(self.aims),
            [
                f"{DIRECTORY}/AIS-0002-empty: the directory contains no entry",
                f"{DIRECTORY}/chat/{NAME}.md: the name of the directory 'chat' is not that of the "
                f"entry; expected path: {DIRECTORY}/{FILE}",
            ],
        )

    def test_records_of_an_ai_system_are_no_entries(self):
        path = self.create()
        record = path.parent / "impact-assessments/AIS-0009-record.md"
        record.parent.mkdir()
        record.write_text("---\nid: IMP-0001\ntype: impact-assessment\n---\n# X\n", "utf-8")
        self.assertEqual(registers.check_entries(self.aims), [])
        self.assertEqual(registers.entry_ids(self.aims, "ai-system"), {"AIS-0001"})
        self.assertEqual(self.create(title="Second").name, "AIS-0002-second.md")
        self.assertEqual(self.run_script(reports)[0], 0)
        report = (self.aims / "reports/ai-systems.md").read_text(encoding="utf-8")
        self.assertNotIn("IMP-0001", report)
        self.assertEqual(report.count("| [AIS-"), 2)

    def test_templates_have_the_depth_of_the_entries(self):
        # Therefore, relative links are valid in both.
        for entry_type, register in registers.REGISTERS.items():
            with self.subTest(type=entry_type):
                entry = registers.entry_path(register, f"{register.prefix}-0001-name")
                self.assertEqual(entry.count("/"), register.template.count("/"))

    def test_check_accepts_a_changed_title_and_refuses_other_characters(self):
        path = self.create()
        self.replace(path, f"title: {ANSWERS['title']}", "title: New name")
        self.assertEqual(registers.check_entries(self.aims), [])
        path.rename(path.with_name("AIS-0001-New_name.md"))
        findings = registers.check_entries(self.aims)
        self.assertEqual(len(findings), 1)
        self.assertIn("the name is not AIS-<NNNN>-<short name>.md", findings[0])

    def test_check_finds_an_id_that_two_branches_have_created(self):
        shutil.copytree(self.create().parent, self.aims / DIRECTORY / "AIS-0001-chat")
        self.move(
            self.aims / DIRECTORY / f"AIS-0001-chat/{NAME}.md", "AIS-0001-chat/AIS-0001-chat.md"
        )
        self.assertEqual(
            registers.check_entries(self.aims),
            ["registers/ai-systems: the ID 'AIS-0001' is used 2 times"],
        )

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
                f"| [AIS-0001](../registers/ai-systems/{FILE}) "
                '| Übersetzer \\1 "Plus" \\| Pro | Translates letters \\| mails of customers. '
                "| AI customer, AI producer | operation | Head of Sales |",
                "| [AIS-0002](../registers/ai-systems/AIS-0002-second/AIS-0002-second.md) | Second "
                "| Translates letters \\| mails of customers. | AI partner | planned "
                "| Head of Sales |",
            ],
        )

    def test_overview_of_an_empty_register(self):
        self.assertEqual(self.run_script(reports)[0], 0)
        _, body = read(self.aims / "reports/ai-systems.md")
        self.assertIn("| No AI system is registered. |", body)


class ExceptionsTest(RegisterTestCase):
    TYPE = "exception"
    ANSWERS = EXCEPTION
    DIRECTORY = EXCEPTIONS

    def setUp(self):
        super().setUp()
        options = [o for k, v in ANSWERS.items() for o in (f"--{k.replace('_', '-')}", v)]
        code, _, err = self.run_script(registers, "new", "ai-system", *options)
        self.assertEqual((code, err), (0, ""))

    def test_creates_an_exception(self):
        path = self.create()
        self.assertEqual(path, self.aims / EXCEPTIONS / EXCEPTION_FILE)
        data, body = read(path)
        self.assertEqual(
            data,
            EXCEPTION
            | {
                "id": "EXC-0001",
                "type": "exception",
                "iso": ["A.2.2"],
                "owner": "AI Officer",
                "status": "draft",
                "approval": "yes",
                "approvers": ["AI Officer"],
                "ai_systems": ["AIS-0001"],
                "reviewed": "",
                "next_review": "",
            },
        )
        self.assertNotIn("<!--", body)
        self.assertIn("\n## Reason\n", body)
        self.assertIn("\n## Conditions\n", body)
        self.assertEqual(self.run_script(registers, "check"), (0, "", ""))

    def test_refers_to_ai_systems_with_and_without_a_short_name(self):
        path = self.aims / DIRECTORY / FILE
        self.assertTrue(path.is_file())
        self.create()
        self.move(path, "AIS-0001/AIS-0001.md")
        self.create(title="Second")

    def test_creates_exceptions_without_ai_systems_and_for_the_ai_officer(self):
        for value in ("", None):
            with self.subTest(ai_systems=value):
                self.assertEqual(read(self.create(ai_systems=value))[0]["ai_systems"], [])
        data, _ = read(self.create(approvers="Top management"))
        self.assertEqual(data["approvers"], ["Top management"])
        self.assertEqual(registers.check_entries(self.aims), [])

    def test_refuses_missing_and_invalid_values(self):
        for key, value, message in (
            *((key, None, f"'{key}' is missing") for key in EXCEPTION if key != "ai_systems"),
            ("start", "2027-01-30", "'start' is in the past"),
            ("start", "31.01.2027", "'start': not a valid date"),
            ("end", "2027-02-30", "'end': not a valid date"),
            ("end", "2027-01-30", "'end' (2027-01-30) is before 'start' (2027-01-31)"),
            ("ai_systems", "AIS-0001, AIS-0009", "'AIS-0009' is not in registers/ai-systems/"),
            ("approvers", "Head of IT", "'Head of IT' is not one of: AI Officer"),
            ("approvers", "AI Officer, Top management", "more than 1 value"),
        ):
            with self.subTest(key=key, value=value):
                code, out, err = self.new(**{key: value})
                self.assertEqual((code, out), (1, ""))
                self.assertIn(message, err)
                self.assertEqual(self.entries(), [])

    def test_check_finds_errors_in_the_entries(self):
        path = self.create()
        original = path.read_text(encoding="utf-8")
        for old, new, message in (
            ("start: 2027-01-31", "start:", "'start' is missing"),
            ("start: 2027-01-31", "start: soon", "'start': not a valid date"),
            ("end: 2027-04-30", "end: 2027-04-31", "'end': not a valid date"),
            ("end: 2027-04-30", "end: 2027-01-01", "is before 'start'"),
            ("next_review:", "next_review: 2027-05-01", "is after 'end' (2027-04-30)"),
            ("next_review:", "next_review: soon", "'next_review': not a valid date"),
            ("[AIS-0001]", "[AIS-0002]", "'AIS-0002' is not in registers/ai-systems/"),
            ("rule: POL-0004, section Principles", "rule:", "'rule' is missing"),
            ("[AI Officer]", "[Head of IT]", "'Head of IT' is not one of"),
            ("[AI Officer]", "[AI Officer, Top management]", "more than 1 value"),
            ("[AI Officer]", "[]", "'approvers' is missing"),
            ("approval: yes", "approval: no", "'approval' is not 'yes'"),
        ):
            with self.subTest(new=new, error=message):
                self.replace(path, old, new)
                code, _, err = self.run_script(registers, "check")
                self.assertEqual(code, 1)
                self.assertIn(f"{EXCEPTIONS}/{EXCEPTION_FILE}: ", err)
                self.assertIn(message, err)
                path.write_text(original, encoding="utf-8")

    def test_check_accepts_an_exception_that_has_ended(self):
        path = self.create()
        self.replace(path, "start: 2027-01-31", "start: 2026-01-31")
        self.replace(path, "end: 2027-04-30", "end: 2026-04-30")
        self.replace(path, "next_review:", "next_review: 2026-04-30")
        self.replace(path, "status: draft", "status: withdrawn")
        self.assertEqual(registers.check_entries(self.aims), [])

    def test_overview_lists_all_exceptions(self):
        self.create()
        self.create(title="Last", end="2028-01-01", ai_systems="")
        self.replace(self.create(title="Old"), "status: draft", "status: withdrawn")
        self.assertEqual(self.run_script(reports)[0], 0)
        data, body = read(self.aims / "reports/exceptions.md")
        self.assertEqual(data["id"], "REP-0003")
        common = "| POL-0004, section Principles | Sales \\| Support "
        link = "| [{0}](../registers/exceptions/{0}-{1}.md) "
        self.assertEqual(
            [line for line in body.splitlines() if "EXC-" in line],
            [
                link.format("EXC-0002", "last") + f"| Last {common}|  "
                "| 2027-01-31 | 2028-01-01 | Head of Sales | draft |",
                link.format("EXC-0001", "test-of-a-new-tool")
                + f"| Test of a new tool {common}| AIS-0001 "
                "| 2027-01-31 | 2027-04-30 | Head of Sales | draft |",
                link.format("EXC-0003", "old") + f"| Old {common}| AIS-0001 "
                "| 2027-01-31 | 2027-04-30 | Head of Sales | withdrawn |",
            ],
        )

    def test_overview_of_an_empty_register(self):
        self.assertEqual(self.run_script(reports)[0], 0)
        _, body = read(self.aims / "reports/exceptions.md")
        self.assertIn("| No exception is registered. |", body)


class ObjectivesTest(RegisterTestCase):
    TYPE = "objective"
    DIRECTORY = "registers/objectives"
    ANSWERS = {
        "title": "Fewer wrong answers",
        "goal": "Principle: Safety and reliability",
        "area": "use",
        "ai_systems": None,
        "due": "2027-12-31",
        "responsible": "Head of Support",
    }

    def test_creates_an_objective(self):
        path = self.create()
        self.assertEqual(path.name, "OBJ-0001-fewer-wrong-answers.md")
        data, body = read(path)
        expected = self.ANSWERS | {
            "id": "OBJ-0001",
            "type": "objective",
            "owner": "AI Officer",
            "status": "draft",
            "approval": "yes",
            "approvers": ["Top management"],
            "ai_systems": [],
            "progress": "open",
        }
        self.assertLessEqual(expected.items(), data.items())
        self.assertNotIn("<!--", body)
        for section in ("Target", "Measures", "Resources", "Evaluation"):
            self.assertIn(f"\n## {section}\n\nNot known yet.\n", body)
        self.assertTrue(
            body.endswith(
                "\n\n| Date | Measured value | Conclusion |\n"
                "|------|----------------|------------|\n"
            )
        )
        self.assertEqual(self.run_script(registers, "check"), (0, "", ""))

    def test_refuses_missing_and_invalid_values(self):
        keys = [key for key in self.ANSWERS if key != "ai_systems"]
        for key, value, message in (
            *((key, None, f"'{key}' is missing") for key in keys),
            ("area", "sales", "'sales' is not one of: development, use, AIMS"),
            ("due", "2027-01-30", "'due' is in the past: 2027-01-30"),
            ("due", "2027", "'due': not a valid date"),
            ("ai_systems", "AIS-0001", "'AIS-0001' is not in registers/ai-systems/"),
        ):
            with self.subTest(key=key, value=value):
                code, out, err = self.new(**{key: value})
                self.assertEqual((code, out), (1, ""))
                self.assertIn(message, err)
                self.assertEqual(self.entries(), [])

    def test_check_finds_errors_in_the_entries(self):
        path = self.create()
        original = path.read_text(encoding="utf-8")
        for old, new, message in (
            ("progress: open", "progress: late", "'late' is not one of: open, achieved"),
            ("progress: open", "progress:", "'progress' is missing"),
            ("due: 2027-12-31", "due: soon", "'due': not a valid date"),
            ("goal: Principle: Safety and reliability", "goal:", "'goal' is missing"),
            ("[Top management]", "[AI Officer]", "'AI Officer' is not one of: Top management"),
            ("approval: yes", "approval: no", "'approval' is not 'yes'"),
        ):
            with self.subTest(new=new):
                self.replace(path, old, new)
                code, _, err = self.run_script(registers, "check")
                self.assertEqual(code, 1)
                self.assertIn(message, err)
                path.write_text(original, encoding="utf-8")

    def test_check_accepts_an_overdue_and_a_finished_objective(self):
        path = self.create()
        self.replace(path, "due: 2027-12-31", "due: 2026-12-31")
        self.replace(path, "next_review:", "next_review: 2027-06-30")
        self.assertEqual(registers.check_entries(self.aims), [])
        self.replace(path, "progress: open", "progress: not achieved")
        self.replace(path, "status: draft", "status: withdrawn")
        self.assertEqual(registers.check_entries(self.aims), [])

    def test_overview_lists_the_open_objectives_first(self):
        finished = self.create(title="Finished", due="2027-02-01")
        self.replace(finished, "progress: open", "progress: achieved")
        self.replace(finished, "status: draft", "status: withdrawn")
        self.create(title="Late")
        self.create(title="Early", due="2027-03-01")
        self.assertEqual(self.run_script(reports)[0], 0)
        data, body = read(self.aims / "reports/objectives.md")
        self.assertEqual(data["id"], "REP-0004")
        row = (
            "| [{0}](../registers/objectives/{0}-{1}.md) | {2} | Principle: Safety and reliability "
            "| use |  | {3} | Head of Support | {4} |"
        )
        self.assertEqual(
            [line for line in body.splitlines() if "OBJ-" in line],
            [
                row.format("OBJ-0003", "early", "Early", "2027-03-01", "open | draft"),
                row.format("OBJ-0002", "late", "Late", "2027-12-31", "open | draft"),
                row.format(
                    "OBJ-0001", "finished", "Finished", "2027-02-01", "achieved | withdrawn"
                ),
            ],
        )

    def test_overview_of_an_empty_register(self):
        self.assertEqual(self.run_script(reports)[0], 0)
        _, body = read(self.aims / "reports/objectives.md")
        self.assertIn("| No AI objective is registered. |", body)


if __name__ == "__main__":
    unittest.main()
