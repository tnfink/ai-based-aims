"""Tests of the setup script setup/scripts/setup_aims.py.

Every test runs the scripts in an initialized temporary copy of this repository.
"""

import re
import shutil
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import date

from frontmatter import read
from tests.aims_documents import REPO_DIR
from tests.template_copy import HAS_CHECK_TOOLS, INIT_SCRIPT, TemplateCopyTest, run

SCRIPT = "setup/scripts/setup_aims.py"
DEV_DIR = "aims-development"
KEY = "organization_name"
NAME = 'Müller & Söhne: "AI" GmbH'
POLICY = "policy/control-of-documented-information.md"
POLICY_ANSWERS = {
    "git_server": "GitLab of Müller & Söhne",
    "git_server_url": "https://git.example.com/aims?a=1&b=2",
    "review_interval_months": "6",
    "retention_period": "10 years",
    "document_copies": "PDF export on request from the AI Officer",
}
NO_GIT_SERVER_ANSWERS = {
    "storage_place": "the notebook of the AI Officer",
    "repository_access": "only the AI Officer, with a password and disk encryption",
    "repository_backup": "every week to an encrypted external drive",
}
# The files whose texts depend on whether there is a Git server.
GIT_SERVER_FILES = (
    POLICY,
    "AGENTS.md",
    "README.md",
    "aims-development/doc/architecture.md",
    "aims-development/doc/context.md",
    "aims-development/doc/qualityobjectives.md",
)
CONTEXT = "policy/context-of-the-organization.md"
CONTEXT_ANSWERS = {
    "organization_description": "Müller & Söhne sells tools.\n\nIt uses AI for its support.",
    "external_issues": "| EU AI Act | Defines duties |\n| Prices \\| costs | Limit the budget |",
    "internal_issues": "| Few AI skills | Training is needed |",
    "climate_change": "not relevant, because the AI systems need little energy.",
    "interested_parties": "| Customers | Correct answers | yes |\n| Owners | Profit | no: not AI |",
    "scope_statement": "All AI systems of the organization.",
    "scope_boundaries": "- All locations\n- All departments",
    "scope_exclusions": "none",
}
CONTEXT_FROM_FILES = {
    "organization_description",
    "external_issues",
    "internal_issues",
    "interested_parties",
    "scope_boundaries",
}
ROLES = "policy/roles.md"
ROLE_ANSWERS = {
    "ai_officer_holder": "Head of Quality",
    "top_management_holder": "Managing directors",
}
AI_POLICY = "policy/ai-policy.md"
STATEMENT = "policy/statement-of-applicability.md"
AI_POLICY_ANSWERS = {
    "ai_goals": "The organization wants to answer questions faster.\n\nIt also wants to learn.",
    "other_policies": "| Data protection | Chats contain personal data | It regulates the data |",
    "ai_policy_communication": "- Employees: intranet\n- Interested parties: on request",
}
REGISTER = "registers/ai-systems"
AI_SYSTEMS = {
    "Support chat": (
        *("--purpose", "Answers questions of customers", "--life-cycle-state", "operation"),
        *("--organization-roles", "AI customer", "--responsible", "Head of Support"),
    ),
    "Prüfung & Auswahl": (
        *("--purpose", "Checks tools for damage", "--life-cycle-state", "planned"),
        *("--organization-roles", "AI producer, AI provider", "--responsible", "Head of IT"),
    ),
}
ISSUE = "## Description\n\nText\n\n## Acceptance criteria\n\n- [ ] Done.\n"
FURTHER_ROLE = '| <a id="data-steward"></a>Data Steward | Checks the data. | Head of IT |'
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

    def set_lines(self, key, text):
        """Return the arguments of the command that fills in KEY with TEXT from a file."""
        file = self.aims.with_name("answer.md")
        file.write_text(text, encoding="utf-8")
        return "set", key, "--file", str(file)

    def fill_in_the_context(self):
        for key, value in CONTEXT_ANSWERS.items():
            if key in CONTEXT_FROM_FILES:
                self.succeed(*self.set_lines(key, f"{value}\n"))
            else:
                self.succeed("set", key, value)

    def fill_in_the_ai_policy(self):
        for key, value in AI_POLICY_ANSWERS.items():
            self.succeed(*self.set_lines(key, f"{value}\n"))

    def replace(self, name, old, new):
        file = self.aims / name
        text = file.read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, f"{old} in {name}")
        file.write_text(text.replace(old, new), encoding="utf-8", newline="\n")

    def tailor_the_role_catalog(self):
        for key, value in ROLE_ANSWERS.items():
            self.succeed("set", key, value)
        # The AI makes these changes by hand.
        self.replace(ROLES, '| <a id="ai-provider">', f'{FURTHER_ROLE}\n| <a id="ai-provider">')
        for name, approvers in (
            (ROLES, "Top management"),
            (CONTEXT, "Top management"),
            (POLICY, "AI Officer, Data Steward"),
        ):
            self.replace(name, "\napprovers: [AI Officer]\n", f"\napprovers: [{approvers}]\n")

    def check_role_catalog(self):
        return self.run_command(
            *(sys.executable, "-m", "unittest", "discover", "-s", f"{DEV_DIR}/tests"),
            *("-t", DEV_DIR, "-p", "test_role_catalog.py"),
        )

    def record_the_ai_systems(self):
        commands = [
            ("scripts/registers.py", "new", "ai-system", "--title", title, *values)
            for title, values in AI_SYSTEMS.items()
        ]
        for command in (*commands, ("scripts/reports.py",), ("scripts/registers.py", "check")):
            result = self.run_command(sys.executable, *command)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def check_ai_systems(self, titles):
        """Check that the register and the overview contain exactly the AI systems TITLES."""
        entries = sorted((self.aims / REGISTER).rglob("*.md"))
        self.assertEqual([read(path)[0]["title"] for path in entries], list(titles))
        names = ["AIS-0001-support-chat.md", "AIS-0002-pruefung-auswahl.md"][: len(entries)]
        self.assertEqual([path.name for path in entries], names)
        self.assertEqual([path.parent.name for path in entries], [path.stem for path in entries])
        report = (self.aims / "reports/ai-systems.md").read_text(encoding="utf-8")
        self.assertEqual(report.count("| [AIS-"), len(entries))
        for title in titles:
            self.assertIn(title, report)

    def approve_all_documents(self):
        """Follow the skill review-documents: entries on the main branch, the rest in a branch."""
        aims_documents = [
            path
            for d in ("policy", "processes", REGISTER)
            for path in (self.aims / d).rglob("*.md")
            if path != self.aims / STATEMENT
        ]
        aims_documents.append(self.aims / "iso42001-map.md")
        for approval, count in (("no", len(AI_SYSTEMS)), ("yes", 7)):
            files = [path for path in aims_documents if read(path)[0]["approval"] == approval]
            self.assertEqual(len(files), count)
            if approval == "yes":
                self.git("switch", "-q", "-c", "review")
            for command in (("review.py", "done", *map(str, files)), ("reports.py",)):
                result = self.run_command(sys.executable, f"scripts/{command[0]}", *command[1:])
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.commit("Review")
        self.git("switch", "-q", "-")
        self.git("merge", "-q", "--no-ff", "-m", "Approved", "review")
        for path in aims_documents:
            with self.subTest(document=path.name):
                data = read(path)[0]
                self.assertEqual(data["status"], "active")
                reviewed, following = (
                    date.fromisoformat(data[key]) for key in ("reviewed", "next_review")
                )
                self.assertIn((following - reviewed).days, range(181, 185))  # 6 months
        # The statement of applicability stays a draft until the skill select-controls is used.
        due = self.run_command(sys.executable, "scripts/review.py", "due").stdout
        self.assertEqual([name for name in re.findall(r"\S+\.md", due)], [STATEMENT])

    def complete_the_statement(self):
        """Follow the skill select-controls, with an excluded and an additional control."""
        result = self.run_command(sys.executable, "scripts/review.py", "done", STATEMENT)
        self.assertEqual(result.returncode, 1)
        self.git("switch", "-q", "-c", "statement")
        path = self.aims / STATEMENT
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"\| undecided \| +\|", "| included | Needed for AIS-0001 |", text)
        text = re.sub(r"(\| A\.7\.3 .*?\|) included \| .*", r"\1 excluded | No own data |", text)
        text += "| ORG.1 Approval of prompts | included | Quality of the answers |\n"
        path.write_text(text, encoding="utf-8", newline="\n")
        with (self.aims / "iso42001-map.md").open("a", encoding="utf-8", newline="\n") as file:
            file.write("| ORG.1 Approval of prompts | open | |\n")
        self.run_scripts(
            ("controls.py", "check"), ("review.py", "done", STATEMENT), ("reports.py",)
        )
        self.commit("Statement of applicability")
        self.git("switch", "-q", "-")
        self.git("merge", "-q", "--no-ff", "-m", "Approved", "statement")
        self.assertEqual(read(path)[0]["status"], "active")
        due = self.run_command(sys.executable, "scripts/review.py", "due")
        self.assertEqual(due.stdout, "No document is due for review.\n")

    def run_scripts(self, *commands):
        for script, *args in commands:
            result = self.run_command(sys.executable, f"scripts/{script}", *args)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def approve_and_end_an_exception(self):
        """Follow the skills add-exception and review-documents with an exception of one day."""
        name = "registers/exceptions/EXC-0001-pruefung-eines-werkzeugs.md"
        today = date.today().isoformat()
        self.git("switch", "-q", "-c", "exception")
        self.run_scripts(
            (
                *("registers.py", "new", "exception", "--title", "Prüfung eines Werkzeugs"),
                *("--rule", "POL-0004, section Principles", "--applies-to", "IT department"),
                *("--ai-systems", "AIS-0001", "--start", today, "--end", today),
                *("--responsible", "Head of IT", "--approvers", "Top management"),
            ),
            ("review.py", "done", name),
            ("reports.py",),
            ("registers.py", "check"),
        )
        self.commit("Exception")
        self.git("switch", "-q", "-")
        self.assertFalse((self.aims / name).exists())
        self.git("merge", "-q", "--no-ff", "-m", "Approved", "exception")
        data = read(self.aims / name)[0]
        self.assertEqual((data["status"], data["next_review"]), ("active", today))
        due = self.run_command(sys.executable, "scripts/review.py", "due").stdout
        self.assertIn(name, due)

        self.replace(name, "status: active", "status: withdrawn")
        self.run_scripts(("reports.py",), ("registers.py", "check"))
        self.commit("The exception has ended")
        due = self.run_command(sys.executable, "scripts/review.py", "due")
        self.assertEqual(due.stdout, "No document is due for review.\n")
        report = (self.aims / "reports/exceptions.md").read_text(encoding="utf-8")
        self.assertRegex(report, r"EXC-0001.*Prüfung eines Werkzeugs.*\| withdrawn \|")

    def approve_and_evaluate_an_objective(self):
        """Follow the skills add-objective and review-documents until the objective is achieved."""
        name = "registers/objectives/OBJ-0001-fewer-wrong-answers.md"
        today = date.today().isoformat()
        self.git("switch", "-q", "-c", "objective")
        self.run_scripts(
            (
                *("registers.py", "new", "objective", "--title", "Fewer wrong answers"),
                *("--goal", "Principle: Safety and reliability", "--area", "use"),
                *("--ai-systems", "AIS-0001", "--due", today, "--responsible", "Head of Support"),
            ),
            ("review.py", "done", name),
            ("reports.py",),
        )
        self.commit("Objective")
        self.git("switch", "-q", "-")
        self.git("merge", "-q", "--no-ff", "-m", "Approved", "objective")
        self.assertEqual(read(self.aims / name)[0]["status"], "active")

        with (self.aims / name).open("a", encoding="utf-8", newline="\n") as file:
            file.write(f"| {today} | 4 of 100 wrong | Achieved |\n")
        self.run_scripts(("review.py", "done", name))
        self.replace(name, "progress: open", "progress: achieved")
        self.replace(name, "status: active", "status: withdrawn")
        self.run_scripts(("reports.py",), ("registers.py", "check"))
        self.commit("Evaluate the objective")
        report = (self.aims / "reports/objectives.md").read_text(encoding="utf-8")
        self.assertRegex(report, r"OBJ-0001.*\| achieved \| withdrawn \|")

    def approve_and_evaluate_risks(self):
        """Follow the skill manage-risks with a risk of an AI system and one of the AIMS itself."""
        today = date.today().isoformat()
        file = self.aims.with_name("activity.md")
        file.write_text(ISSUE, encoding="utf-8")
        risks = {
            "RISK-0001-wrong-answers.md": ("AI systems", "--ai-systems", "AIS-0001"),
            "RISK-0002-too-little-time.md": ("AIMS",),
        }
        titles = ("Wrong answers", "Too little time")
        self.git("switch", "-q", "-c", "risks")
        for number, (title, concerns) in enumerate(zip(titles, risks.values(), strict=True), 1):
            self.run_scripts(
                ("issues.py", "new", f"Activity {number}", "--due", today, "--body", str(file)),
                (
                    *("registers.py", "new", "risk", "--title", title, "--concerns", *concerns),
                    *("--probability", "2", "--damage", "3", "--handling", "mitigate"),
                    *("--controls", "A.6.2.4, ORG.1"),
                    *("--activities", f"ISSUE-000{number + 5}", "--responsible", "Head of IT"),
                ),
                self.evaluation(number, "2"),
            )
        self.run_scripts(("reports.py",), ("registers.py", "check"), ("issues.py", "check"))
        self.commit("Risks")
        self.git("switch", "-q", "-")
        self.git("merge", "-q", "--no-ff", "-m", "Approved", "risks")
        report = (self.aims / "reports/risks.md").read_text(encoding="utf-8")
        self.assertEqual(report.count(f"(due {today})"), 2)

        self.git("switch", "-q", "-c", "evaluation")
        for number, name in enumerate(risks, 1):
            self.run_scripts(
                ("issues.py", "status", f"ISSUE-000{number + 5}", "done"),
                self.evaluation(number, "1"),
            )
            data, body = read(self.aims / "registers/risks" / name)
            self.assertEqual((data["status"], data["risk_class"]), ("active", "medium"))
            self.assertRegex(body, r"\| high \| mitigate \| Checked \|\n.*\| medium \| mitigate \|")
        self.run_scripts(("reports.py",), ("registers.py", "check"))
        self.commit("Evaluate the risks")
        self.git("switch", "-q", "-")
        self.git("merge", "-q", "--no-ff", "-m", "Approved", "evaluation")
        report = (self.aims / "reports/risks.md").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"RISK-.*\| medium \|.*\| active \|", report)), 2)

    def evaluation(self, number, probability):
        """Return the command that evaluates the risk NUMBER with the damage 3."""
        return (
            *("risks.py", "evaluate", f"RISK-000{number}", "--probability", probability),
            *("--damage", "3", "--conclusion", "Checked"),
        )

    def assess_the_impacts(self):
        """Follow the skill assess-impacts with an assessment that leads to a new risk."""
        directory = next((self.aims / REGISTER).glob("AIS-0001-*")) / "impact-assessments"
        path = directory / "IMP-0001-first-assessment.md"
        self.git("switch", "-q", "-c", "impacts")
        self.run_scripts(
            (
                *("registers.py", "new", "impact-assessment", "--title", "First assessment"),
                *("--ai-system", "AIS-0001", "--approvers", "AI Officer"),
            ),
            (
                *("registers.py", "new", "risk", "--title", "Unfair answers"),
                *("--concerns", "AI systems", "--ai-systems", "AIS-0001", "--probability", "1"),
                *("--damage", "3", "--handling", "mitigate", "--responsible", "Head of IT"),
            ),
            self.evaluation(3, "1"),
        )
        text = path.read_text(encoding="utf-8").replace("? | | |", "? | yes | Reason |")
        text = text.replace("Not known yet.", "Text").replace("Not assessed.", "Text")
        text = text.replace(
            "|-------------|----------|--------|-------|\n",
            "|-------------|----------|--------|-------|\n| Unfair | Customers | 3 | RISK-0003 |\n",
        )
        path.write_text(text, encoding="utf-8", newline="\n")
        evaluate = ("impacts.py", "evaluate", "IMP-0001", "--result", "acceptable with measures")
        self.run_scripts(
            (*evaluate, "--conclusion", "Checked"), ("reports.py",), ("registers.py", "check")
        )
        self.commit("Impact assessment")
        self.git("switch", "-q", "-")
        self.git("merge", "-q", "--no-ff", "-m", "Approved", "impacts")
        self.assertEqual(read(path)[0]["status"], "active")
        report = (self.aims / "reports/impact-assessments.md").read_text(encoding="utf-8")
        self.assertRegex(report, r"AIS-0002.*no valid assessment.*\n.*AIS-0001.*\| RISK-0003 \|")

    def create_the_issues_on_impacts_and_risks(self):
        """Create the issues as the setup task of the AI policy describes it."""
        setup_task = next((self.aims / "setup/tasks").glob("*-ai-policy.md"))
        commands = re.findall(
            r'^python3 scripts/(issues\.py) new "(.+)" --responsible "(.+)" --body (setup/.+)$',
            setup_task.read_text(encoding="utf-8"),
            re.M,
        )
        self.assertEqual(len(commands), 3)
        for script, title, responsible, body in commands:
            self.run_scripts(
                (script, "new", title, "--responsible", responsible, "--body", body),
                (script, "check"),
            )

    def create_the_issue_on_the_objectives(self):
        """Create the issue as the setup task of the AI policy describes it."""
        setup_task = next((self.aims / "setup/tasks").glob("*-ai-policy.md"))
        command = re.search(
            r'^python3 (scripts/issues\.py) new "(.+)" --responsible "(.+)" --body <file>$',
            setup_task.read_text(encoding="utf-8"),
            re.M,
        )
        text = (self.aims / "setup/objectives-issue.md").read_text(encoding="utf-8")
        self.assertEqual(text.count("\n<ideas>\n"), 1)
        file = self.aims.with_name("objectives.md")
        file.write_text(text.replace("<ideas>", "- Fewer wrong answers"), encoding="utf-8")
        for args in (
            (command[1], "new", command[2], "--responsible", command[3], "--body", str(file)),
            (command[1], "check"),
        ):
            result = self.run_command(sys.executable, *args)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def record_an_issue(self):
        file = self.aims.with_name("issue.md")
        file.write_text(ISSUE, encoding="utf-8")
        for args in (
            ("new", "Prüfung der Einträge", "--body", str(file)),
            ("status", "ISSUE-0005", "waiting", "Waiting for the supplier"),
            ("check",),
        ):
            result = self.run_command(sys.executable, "scripts/issues.py", *args)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        listed = self.run_command(sys.executable, "scripts/issues.py", "list", "waiting").stdout
        self.assertIn("Prüfung der Einträge", listed)
        self.commit("Record an issue")

    def fill_in_the_policy(self, git_server=True):
        answers = POLICY_ANSWERS
        if not git_server:
            self.succeed("no-git-server")
            answers = {k: v for k, v in answers.items() if not k.startswith("git_server")}
            answers |= NO_GIT_SERVER_ANSWERS
        for key, value in answers.items():
            self.succeed("set", key, value)

    def git_server_texts(self):
        """Return the texts of GIT_SERVER_FILES with single spaces instead of line breaks."""
        return {
            name: " ".join((self.aims / name).read_text(encoding="utf-8").split())
            for name in GIT_SERVER_FILES
        }

    def create_the_task_for_checks(self):
        """Create the AI task as its setup task describes it and return its file."""
        setup_task = next((self.aims / "setup/tasks").glob("*-documented-information.md"))
        text = setup_task.read_text(encoding="utf-8")
        command = re.search(r'^(\S+/tasks\.sh) new "(.+)" --body (\S+)$', text, re.M)
        title = command[2].replace("<name of the Git server>", POLICY_ANSWERS["git_server"])
        result = self.run_command("bash", command[1], "new", title, "--body", command[3])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return next((self.aims / DEV_DIR / "aitasks").glob("TASK-0001-*.md"))

    def complete_all_but_the_final_task(self, git_server=True, ai_systems=True, checks_task=False):
        self.succeed("next")
        self.succeed("set", "organization_name", NAME)
        self.succeed("done", "SETUP-01")
        self.commit("SETUP-01: Name of the organization")
        self.succeed("set-iso-source", "--none")
        self.succeed("done", "SETUP-02")
        self.commit("SETUP-02: Source of the ISO/IEC 42001 text")
        self.fill_in_the_policy(git_server)
        if checks_task:
            self.create_the_task_for_checks()
        self.succeed("done", "SETUP-03")
        self.commit("SETUP-03: Management of documented information")
        self.fill_in_the_context()
        self.succeed("done", "SETUP-04")
        self.commit("SETUP-04: Context of the organization")
        self.tailor_the_role_catalog()
        self.succeed("done", "SETUP-05")
        self.commit("SETUP-05: Role catalog")
        if ai_systems:
            self.record_the_ai_systems()
        self.succeed("done", "SETUP-06")
        self.commit("SETUP-06: AI systems of the organization")
        self.fill_in_the_ai_policy()
        self.create_the_issue_on_the_objectives()
        self.create_the_issues_on_impacts_and_risks()
        self.succeed("done", "SETUP-07")
        self.commit("SETUP-07: AI policy")

    def check_the_diagram_of_the_approval(self):
        """Check that the policy of the AIMS contains the diagram, unchanged and for every AIMS."""
        pattern = r"^```mermaid\n.*?^```$"
        original = (REPO_DIR / POLICY).read_text(encoding="utf-8")
        policy = (self.aims / POLICY).read_text(encoding="utf-8")
        section = policy.split("\n## 5. ")[1].split("\n## 6. ")[0]
        diagrams = re.findall(pattern, section, re.M | re.S)
        self.assertEqual(len(diagrams), 1)
        self.assertEqual(diagrams, re.findall(pattern, original, re.M | re.S))
        self.assertNotRegex(diagrams[0], r"(?i)(pull|merge) request|git server")

    def test_sets_up_the_aims(self):
        output = self.succeed("next")
        self.assertIn("The state is now 'in-setup'.", output)
        self.assertIn("(0 of 8 done): SETUP-01", output)
        self.assertIn("## Questions", output)
        self.assertEqual(self.agents()[0]["aims_state"], "in-setup")
        self.assertNotIn("The state is now", self.succeed("next"))

        self.complete_all_but_the_final_task()
        data, body = self.agents()
        self.assertEqual(data["organization"], NAME)
        self.assertIn(f"# AGENTS.md: AI management system of {NAME}\n", body)
        self.assertIn("(7 of 8 done): SETUP-08", self.succeed("next"))
        in_setup = self.aims.with_name("in-setup")
        shutil.copytree(self.aims, in_setup, symlinks=True)

        self.assertIn("All checks passed", self.succeed("finish", "--check"))
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertIn("documents are still drafts", self.succeed("finish"))
        self.assertFalse((self.aims / "setup").exists())
        data, body = self.agents()
        self.assertEqual(data["aims_state"], "operational")
        self.assertIn(SOURCE_SECTION, body)
        self.assertIn("\n## Operating the AIMS\n", body)
        self.commit("Finish the setup of the AIMS")
        self.assertEqual(self.git("rev-list", "--count", "HEAD"), "9")
        self.check_ai_systems(AI_SYSTEMS)
        self.approve_all_documents()
        self.complete_the_statement()
        self.approve_and_end_an_exception()
        issue = next((self.aims / "issues").glob("ISSUE-0001-*.md"))
        self.assertEqual(issue.name, "ISSUE-0001-define-the-ai-objectives.md")
        self.assertIn("\n- Fewer wrong answers\n", issue.read_text(encoding="utf-8"))
        self.approve_and_evaluate_an_objective()
        self.assertTrue((self.aims / "issues/ISSUE-0003-assess-the-ai-risks.md").is_file())
        impacts = self.aims / "issues/ISSUE-0002-assess-the-impacts-of-the-ai-systems.md"
        self.assertTrue(impacts.is_file())
        statement = self.aims / "issues/ISSUE-0004-create-the-statement-of-applicability.md"
        self.assertTrue(statement.is_file())
        self.record_an_issue()
        self.approve_and_evaluate_risks()
        self.assess_the_impacts()

        for path in self.aims.rglob("*.md"):
            with self.subTest(file=path.relative_to(self.aims).as_posix()):
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"setup/|check_state|Setup of the AIMS|TO-BE-SET\(")

        self.check_the_diagram_of_the_approval()
        for name, text in self.git_server_texts().items():
            with self.subTest(file=name):
                self.assertNotRegex(text, r"(?i)(no|without a) git server|storage place|--no-ff")

        if HAS_CHECK_TOOLS:
            with ThreadPoolExecutor() as pool:
                checks = pool.map(
                    lambda cwd: self.run_command(
                        "bash", "aims-development/scripts/check.sh", cwd=cwd
                    ),
                    (in_setup, self.aims),
                )
            for state, result in zip(("in-setup", "operational"), checks, strict=True):
                with self.subTest(state=state):
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    @unittest.skipUnless(HAS_CHECK_TOOLS, "needs the tools of check.sh")
    def test_offers_a_task_for_checks_on_another_git_server(self):
        self.complete_all_but_the_final_task(ai_systems=False, checks_task=True)
        self.succeed("finish")
        self.commit("Finish the setup of the AIMS")
        tasks = list((self.aims / DEV_DIR / "aitasks").glob("TASK-*.md"))
        self.assertEqual(len(tasks), 1)
        text = tasks[0].read_text(encoding="utf-8")
        self.assertIn(f"# TASK-0001: Automatic checks on {POLICY_ANSWERS['git_server']}\n", text)
        self.assertNotRegex(text, r"setup/|TO-BE-SET|<name")
        paths = set(re.findall(r"`([\w.-]+/[\w./-]+\.\w+)`", text))
        self.assertGreater(len(paths), 5)
        for path in paths:
            with self.subTest(path=path):
                self.assertTrue((self.aims / path).is_file())

        # The organization deletes the workflow for GitHub, as the task offers.
        shutil.rmtree(self.aims / ".github")
        file = self.aims / CONTEXT
        lines = file.read_text(encoding="utf-8").splitlines(keepends=True)
        left = [line for line in lines if not line.startswith("| `.github/workflows/` |")]
        self.assertEqual(len(left), len(lines) - 1)
        file.write_text("".join(left), encoding="utf-8", newline="\n")
        self.commit("Delete the workflow for GitHub")
        check = self.run_command("bash", "aims-development/scripts/check.sh")
        self.assertEqual(check.returncode, 0, check.stdout + check.stderr)

    def test_sets_up_an_aims_without_a_git_server(self):
        self.complete_all_but_the_final_task(git_server=False, ai_systems=False)
        self.succeed("finish")
        self.commit("Finish the setup of the AIMS")
        self.check_ai_systems([])
        self.assertEqual(self.agents()[0]["aims_state"], "operational")
        texts = self.git_server_texts()
        for name, text in texts.items():
            with self.subTest(file=name):
                self.assertNotRegex(text, r"(?i)(?<!no )(?<!without a )git server")
                self.assertNotRegex(text, r"(?i)(?<!no )(pull|merge) request|TO-BE-SET")
        self.check_the_diagram_of_the_approval()
        for value in NO_GIT_SERVER_ANSWERS.values():
            with self.subTest(answer=value):
                self.assertEqual(texts[POLICY].count(value), 2)  # in the table and in the text
        for name in (POLICY, "AGENTS.md"):
            self.assertIn("`git merge --no-ff`", texts[name])
        if HAS_CHECK_TOOLS:
            result = self.run_command("bash", "aims-development/scripts/check.sh")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_no_git_server_changes_everything_or_nothing(self):
        self.succeed("next")
        self.replace(
            "aims-development/doc/qualityobjectives.md",
            "mostly by Git and the Git server",
            "by Git",
        )
        self.assertRefused(
            "aims-development/doc/qualityobjectives.md does not contain", "no-git-server"
        )
        self.git("checkout", "--", "aims-development/doc/qualityobjectives.md")
        self.succeed("no-git-server")
        self.assertRefused("already replaced", "no-git-server")
        self.assertRefused("no value to fill in for 'git_server'", "set", "git_server", "GitLab")

    def test_commands_need_the_state_in_setup(self):
        for args in (
            ("done", "SETUP-01"),
            ("set", "organization_name", NAME),
            ("set-iso-source", "--none"),
            ("no-git-server",),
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
        texts = dict(POLICY_ANSWERS)
        self.assertIn(f"\nreview_interval_months: {texts.pop('review_interval_months')}\n", table)
        for key, value in texts.items():
            with self.subTest(key=key):
                self.assertIn(value, "".join(re.findall(r"^\|.*$", table, re.M)))
                self.assertIn(value, body)

    def test_rejects_invalid_answers_for_the_policy(self):
        self.succeed("next")
        for value in ("", "a\nb", "a | b"):
            with self.subTest(value=value):
                self.assertRefused(
                    "the value of 'document_copies'", "set", "document_copies", value
                )
        for value in ("every 6 months", "0", "1.5", "six", "1000"):
            with self.subTest(months=value):
                self.assertRefused(
                    "not a whole number of months", "set", "review_interval_months", value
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

    def test_fills_in_the_context_of_the_organization(self):
        self.succeed("next")
        self.fill_in_the_context()
        text = (self.aims / CONTEXT).read_text(encoding="utf-8")
        self.assertNotIn("TO-BE-SET", text)
        for key, value in CONTEXT_ANSWERS.items():
            with self.subTest(key=key):
                self.assertIn(value, text)
        # The rows directly follow the header, so that they belong to the table.
        self.assertRegex(text, r"\|-+\|-+\|\n\| EU AI Act ")
        self.assertRegex(text, r"\|-+\|-+\|-+\|\n\| Customers ")

    def test_fills_in_the_ai_policy(self):
        self.succeed("next")
        self.fill_in_the_ai_policy()
        text = (self.aims / AI_POLICY).read_text(encoding="utf-8")
        self.assertNotIn("TO-BE-SET", text)
        for key, value in AI_POLICY_ANSWERS.items():
            with self.subTest(key=key):
                self.assertIn(f"\n{value}\n", text)
        self.assertRegex(text, r"\|-+\|-+\|-+\|\n\| Data protection ")

    def test_tailors_the_role_catalog(self):
        self.succeed("next")
        self.tailor_the_role_catalog()
        text = (self.aims / ROLES).read_text(encoding="utf-8")
        self.assertNotIn("TO-BE-SET", text)
        self.assertRegex(text, r"</a>AI Officer \|.*\| Head of Quality \|\n")
        self.assertRegex(text, r"</a>Top management \|.*\| Managing directors \|\n")
        self.assertIn(f"\n{FURTHER_ROLE}\n", text)
        result = self.check_role_catalog()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_the_role_catalog_test_finds_an_unknown_approver(self):
        self.replace(CONTEXT, "\napprovers: [AI Officer]\n", "\napprovers: [Unknown Role]\n")
        result = self.check_role_catalog()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("'Unknown Role' not found", result.stderr)

    def test_rejects_invalid_lines(self):
        self.succeed("next")
        for key, text, message in (
            ("external_issues", "\n \n", "is empty"),
            ("external_issues", "| a | TO-BE-SET(b) |", "contains a placeholder"),
            ("external_issues", "| a | b\a |", "contains a control character"),
            ("external_issues", "Text", "needs --file with rows"),
            ("external_issues", "| a | b |\n\n| c | d |", "needs --file with rows"),
            ("external_issues", "| a | b |\n| a | b | c |", "rows with 2 cells, not 3"),
            ("interested_parties", "| a | b \\| c |", "rows with 3 cells, not 2"),
            ("climate_change", "a\nb", "only be filled in with one line"),
            ("review_interval_months", "6\n7", "only be filled in with one line"),
            (KEY, "a\nb", "only be filled in with one line"),
            (KEY, "[a, b]", "the value of 'organization_name'"),
        ):
            with self.subTest(key=key, text=text):
                self.assertRefused(message, *self.set_lines(key, text))
        self.assertRefused("needs --file with rows", "set", "external_issues", "Text")
        file = self.aims.with_name("latin-1.md")
        file.write_bytes("Müller".encode("latin-1"))
        self.assertRefused("not a UTF-8", "set", "scope_boundaries", "--file", str(file))
        self.assertRefused("missing.md", "set", "scope_boundaries", "--file", "missing.md")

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
            ("aims-development/doc", "outside this repository"),
        ):
            with self.subTest(source=source):
                self.assertRefused(message, "set-iso-source", source)

    def test_done_keeps_the_order_of_the_setup_tasks(self):
        self.succeed("next")
        self.assertRefused("unknown setup task", "done", "SETUP-99")
        self.assertRefused("still open: SETUP-01", "done", "SETUP-02")
        self.assertRefused("the final setup task", "done", "SETUP-08")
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
