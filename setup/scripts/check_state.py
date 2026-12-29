#!/usr/bin/env python3
"""Check the state of the AIMS and what this state requires (QA-16).

Usage:
    python3 setup/scripts/check_state.py

The state is the front matter key aims_state of AGENTS.md; the states and their checks are
described in setup/README.md. aims-development/scripts/check.sh runs this script as long as it
exists: it is removed with setup/ at the end of the setup, because an operational AIMS never
returns to an earlier state. setup_aims.py uses the checks of this module, too.

Prints the findings and exits with 1 if there are any. Does not change any file.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_DIR / "scripts"))

from frontmatter import FrontMatterError, read  # noqa: E402 (needs the path set above)
from init_aims import STARTER_DIR, STARTER_FILES, use_utf8  # noqa: E402
from reports import input_files  # noqa: E402

SKILL = "setup/skills/setup-aims/SKILL.md"
TASKS_DIR = "setup/tasks"
DOC_DIR = "aims-development/doc"
# The files that must exist in setup/ until the end of the setup, besides the setup tasks.
SETUP_FILES = (
    "setup/README.md",
    "setup/automatic-checks-task.md",
    "setup/no-git-server.md",
    "setup/objectives-issue.md",
    "setup/risks-issue.md",
    "setup/impacts-issue.md",
    "setup/statement-issue.md",
    "setup/scripts/check_state.py",
    "setup/scripts/init_aims.py",
    "setup/scripts/setup_aims.py",
    SKILL,
    *(f"{STARTER_DIR}/{name}" for name in STARTER_FILES),
)
# The slug of the final setup task, which must be the last one.
FINAL_TASK = "finish-setup"
TASK_FILE = re.compile(r"^(SETUP-(\d{2}))-([a-z0-9-]+)\.md$")
TASK_SECTIONS = ("Purpose", "Questions", "Steps", "Documents tailored", "Completion check")
TASK_STATUS = ("open", "done")
PLACEHOLDER = re.compile(r"TO-BE-SET\(([a-z_]+)\)")
REQUIREMENTS_MAP = "iso42001-map.md"
# Files that point to setup/ during the setup, each in a section of its own.
FILES_WITH_SETUP_SECTION = ("AGENTS.md", "README.md")


@dataclass(frozen=True)
class SetupTask:
    """A setup task: its ID (which gives the order), slug, file and header table."""

    id: str
    slug: str
    path: Path
    title: str
    status: str


def field(text: str, name: str) -> str:
    """Return the value of the row NAME of the header table in TEXT, or an empty string."""
    match = re.search(rf"^\| \*\*{re.escape(name)}\*\* *\|([^|\n]*)\|", text, re.M)
    return match.group(1).strip() if match else ""


def setup_tasks(aims_dir: Path) -> list[SetupTask]:
    """Return the setup tasks in their order."""
    tasks = []
    for path in sorted((aims_dir / TASKS_DIR).glob("*.md")):
        match = TASK_FILE.match(path.name)
        if match:
            text = path.read_text(encoding="utf-8")
            title, status = field(text, "Short description"), field(text, "Status")
            tasks.append(SetupTask(match.group(1), match.group(3), path, title, status))
    return tasks


def check_setup_complete(aims_dir: Path) -> list[str]:
    """Return a finding for every missing setup file."""
    return [f"missing: {name}" for name in SETUP_FILES if not (aims_dir / name).is_file()]


def check_setup_tasks(aims_dir: Path) -> list[str]:
    """Check the file names, consecutive IDs and layout of the setup tasks."""
    findings = [
        f"{TASKS_DIR}/{path.name}: the name is not SETUP-<NN>-<slug>.md"
        for path in sorted((aims_dir / TASKS_DIR).glob("*.md"))
        if not TASK_FILE.match(path.name)
    ]
    tasks = setup_tasks(aims_dir)
    ids = [task.id for task in tasks]
    if ids != [f"SETUP-{number:02}" for number in range(1, len(tasks) + 1)]:
        findings.append(f"{TASKS_DIR}: the IDs are not consecutive from SETUP-01: {', '.join(ids)}")
    if not tasks or tasks[-1].slug != FINAL_TASK:
        findings.append(f"{TASKS_DIR}: the last setup task must be SETUP-<NN>-{FINAL_TASK}.md")
    for task in tasks:
        name = f"{TASKS_DIR}/{task.path.name}"
        text = task.path.read_text(encoding="utf-8")
        if field(text, "ID") != task.id or not text.startswith(f"# {task.id}: "):
            findings.append(f"{name}: the title or the row ID does not match the file name")
        if not task.title:
            findings.append(f"{name}: the row 'Short description' is missing or empty")
        if task.status not in TASK_STATUS:
            findings.append(f"{name}: the status is not one of: {', '.join(TASK_STATUS)}")
        if tuple(re.findall(r"^## (.+?) *$", text, re.M)) != TASK_SECTIONS:
            findings.append(f"{name}: the sections are not: {', '.join(TASK_SECTIONS)}")
    return findings


def check_setup_skill(aims_dir: Path) -> list[str]:
    """Check the format of the setup skills and that AGENTS.md refers to the setup skill."""
    findings = []
    for path in sorted((aims_dir / "setup" / "skills").glob("*/SKILL.md")):
        name = path.relative_to(aims_dir).as_posix()
        try:
            data, _ = read(path)
        except FrontMatterError as error:
            findings.append(str(error))
            continue
        if data.get("name") != path.parent.name or not data.get("description"):
            findings.append(f"{name}: 'name' is not the directory or 'description' is missing")
    if SKILL not in (aims_dir / "AGENTS.md").read_text(encoding="utf-8"):
        findings.append(f"AGENTS.md does not refer to {SKILL}")
    return findings


def files_with_placeholders(aims_dir: Path) -> list[str]:
    """Return the Markdown files of the AIMS, incl. DOC_DIR, that contain a placeholder."""
    files = input_files(aims_dir, "**/*.md")
    files += [path.relative_to(aims_dir).as_posix() for path in (aims_dir / DOC_DIR).rglob("*.md")]
    return sorted(
        name
        for name in files
        if name != "local-settings.md"
        and PLACEHOLDER.search((aims_dir / name).read_text(encoding="utf-8"))
    )


def check_no_placeholders(aims_dir: Path) -> list[str]:
    """Return a finding for every kind of placeholder left in a file."""
    return [
        f"{name}: not filled in: TO-BE-SET({key})"
        for name in files_with_placeholders(aims_dir)
        for key in sorted(set(PLACEHOLDER.findall((aims_dir / name).read_text(encoding="utf-8"))))
    ]


def check_no_setup_reference(aims_dir: Path) -> list[str]:
    """Return a finding for every line that still refers to setup/."""
    return [
        f"{name}:{number}: still refers to setup/"
        for name in FILES_WITH_SETUP_SECTION
        if (aims_dir / name).is_file()
        for number, line in enumerate(
            (aims_dir / name).read_text(encoding="utf-8").splitlines(), start=1
        )
        if "setup/" in line
    ]


def check_requirements_map(aims_dir: Path) -> list[str]:
    """Check that implemented requirements have an implementation and that all links exist."""
    path = aims_dir / REQUIREMENTS_MAP
    if not path.is_file():
        return [f"missing: {REQUIREMENTS_MAP}"]
    text = path.read_text(encoding="utf-8")
    findings = []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if line.startswith("| ") and len(cells) == 3:
            requirement, status, implementation = cells
            if status in ("implemented", "verified") and not implementation:
                findings.append(f"{REQUIREMENTS_MAP}: {requirement}: {status}, but nothing linked")
    for target in re.findall(r"\]\(([^)#\s]+)", text):
        if "://" not in target and not (aims_dir / target).exists():
            findings.append(f"{REQUIREMENTS_MAP}: the link {target} does not exist")
    return findings


# The checks of every state. setup_aims.py runs those of operational once, at the end.
DURING_SETUP = (check_setup_complete, check_setup_tasks, check_setup_skill)
CHECKS = {
    "template-development": DURING_SETUP,
    "initialized": DURING_SETUP,
    "in-setup": DURING_SETUP,
    "operational": (check_no_placeholders, check_no_setup_reference),
}


def check(aims_dir: Path) -> tuple[str, list[str]]:
    """Return the state of the AIMS in AIMS_DIR and the findings."""
    try:
        state = read(aims_dir / "AGENTS.md")[0].get("aims_state")
    except (OSError, FrontMatterError) as error:
        return "unknown", [str(error)]
    if not state:
        return "unknown", ["AGENTS.md: the front matter key 'aims_state' is missing or empty"]
    if not isinstance(state, str) or state not in CHECKS:
        return str(state), [f"AGENTS.md: unknown state '{state}' (known: {', '.join(CHECKS)})"]
    return state, [finding for run in CHECKS[state] for finding in run(aims_dir)]


def main() -> int:
    use_utf8()
    state, findings = check(REPO_DIR)
    print(f"State of the AIMS: {state}")
    for finding in findings:
        print(f"  {finding}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
