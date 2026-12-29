#!/usr/bin/env python3
"""Creates and checks the entries of the registers of the AIMS.

Usage (from any directory of the AIMS repository):

    python3 scripts/registers.py new ai-system --title NAME --purpose SENTENCE \\
        --organization-roles "AI customer, AI producer" --life-cycle-state operation \\
        --responsible FUNCTION
    python3 scripts/registers.py new exception --title NAME --rule "POL-0004, section Principles" \\
        --applies-to DEPARTMENT --ai-systems "AIS-0002" --start YYYY-MM-DD --end YYYY-MM-DD \\
        --responsible FUNCTION --approvers "AI Officer"
    python3 scripts/registers.py new objective --title NAME --goal "Principle: Fairness" \\
        --area use --ai-systems "AIS-0002" --due YYYY-MM-DD --responsible FUNCTION
    python3 scripts/registers.py new risk --title NAME --concerns "AI systems" \\
        --ai-systems "AIS-0002" --objectives "OBJ-0001" --probability 2 --damage 3 \\
        --handling mitigate --controls "A.6.2.4" --activities "ISSUE-0003" --responsible FUNCTION
    python3 scripts/registers.py new impact-assessment --title "First assessment" \\
        --ai-system "AIS-0002" --approvers "AI Officer"
    python3 scripts/registers.py check        Check all entries; exit with 1 if one has errors

A register is a directory with one file per entry, called <ID>-<short name>.md, e.g.
AIS-0001-support-chat.md. The short name is formed from the title; the file keeps its name if the
title is changed later. An AI system has a directory of its own with the same name, e.g.
AIS-0001-support-chat/AIS-0001-support-chat.md; the subdirectories of this directory contain the
records that belong only to this AI system, which are no entries.

"new" creates an entry with the next free ID from the template of the register, fills
in the front matter and the heading, removes the instructions of the template (HTML comments) and
prints the path of the entry. If a value is missing or invalid, nothing is
created. The body is completed by hand afterwards.

To add a register, add its template to templates/registers/ and an entry to REGISTERS.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path

from controls import EXCLUDED, STATEMENT, decisions
from file_names import slug
from frontmatter import FrontMatterError, Value, parse, read
from impact_criteria import RESULTS, AssessmentError, assess
from issues import DIRECTORY as ISSUES
from issues import file_id, issue_files
from review import ReviewError, to_date
from risk_criteria import CONCERNS, HANDLINGS, NUMBERS, derived_values

AIMS_DIR = Path(__file__).resolve().parent.parent
INSTRUCTION = re.compile(r"<!--.*?-->\n*", re.S)
HEADING = re.compile(r"^# .*$", re.M)


class RegisterError(Exception):
    """An entry cannot be created; nothing was changed."""


@dataclass(frozen=True)
class Field:
    """A front matter key of an entry; CHOICES are its valid values, if limited.

    REFERENCE is the type of the entries whose IDs are the valid values, or "issue". MAX_ITEMS
    limits the length of a list; 0 means no limit. The value of a field that is not ASKED
    comes from the template or is derived.
    """

    key: str
    help: str
    choices: tuple[str, ...] = ()
    is_list: bool = False
    is_date: bool = False
    required: bool = True
    reference: str = ""
    max_items: int = 0
    asked: bool = True


@dataclass(frozen=True)
class Register:
    """A register: its entries are DIRECTORY/PREFIX-<NNNN>-<short name>.md, created from TEMPLATE.

    APPROVAL is the value that the key `approval` must have, if it is fixed. With HAS_PERIOD, an
    entry applies from the date in `start` to the date in `end`. In a new entry, the date in the key
    NOT_PAST must not be in the past. DERIVE returns the values that follow from the others, and
    CHECK returns what is wrong with the combination of the values. With OWN_DIRECTORY, every entry
    is in a directory of DIRECTORY that has the name of the entry. With SUBDIRECTORY, every entry
    belongs to the AI system in its key `ai_system`, and is in the directory SUBDIRECTORY of the
    directory of this AI system in DIRECTORY.
    """

    directory: str
    prefix: str
    template: str
    owner: str
    fields: tuple[Field, ...]
    approval: str = ""
    has_period: bool = False
    not_past: str = ""
    derive: Callable[[dict[str, Value]], dict[str, Value]] = lambda data: {}
    check: Callable[[dict[str, Value]], list[str]] = lambda data: []
    own_directory: bool = False
    subdirectory: str = ""


def concerns_errors(data: dict[str, Value]) -> list[str]:
    """Return an error if a risk does not concern either AI systems or the AIMS itself."""
    if data.get("concerns") == "AI systems" and not data.get("ai_systems"):
        return ["'concerns' is 'AI systems', but 'ai_systems' names none"]
    if data.get("concerns") == "AIMS" and data.get("ai_systems"):
        return ["'concerns' is 'AIMS', but 'ai_systems' names an AI system"]
    return []


# The roles the organization itself can have for an AI system (policy/roles.md).
ORGANIZATION_ROLES = ("AI provider", "AI producer", "AI customer", "AI partner")
LIFE_CYCLE_STATES = ("planned", "development", "operation", "retired")
OBJECTIVE_AREAS = ("development", "use", "AIMS")
PROGRESS = ("open", "achieved", "not achieved", "dropped")
# The registers by the type of their entries (front matter key `type`).
REGISTERS = {
    "ai-system": Register(
        directory="registers/ai-systems",
        prefix="AIS",
        template="templates/registers/ai-system/ai-system.md",
        own_directory=True,
        owner="AI system owner",
        fields=(
            Field("title", "name of the AI system"),
            Field("purpose", "intended purpose in one sentence"),
            Field(
                "organization_roles",
                "roles of the organization for the AI system, separated by commas",
                ORGANIZATION_ROLES,
                is_list=True,
            ),
            Field("life_cycle_state", "state in the life cycle", LIFE_CYCLE_STATES),
            Field("responsible", "function or person responsible for the AI system"),
        ),
    ),
    "exception": Register(
        directory="registers/exceptions",
        prefix="EXC",
        template="templates/registers/exception.md",
        owner="AI Officer",
        fields=(
            Field("title", "short name of the exception"),
            Field("rule", "rule it deviates from: ID of the document and section"),
            Field("applies_to", "for whom it applies, e.g. a department; no names of persons"),
            Field(
                "ai_systems",
                "IDs of the AI systems it applies to, separated by commas; empty if none",
                is_list=True,
                required=False,
                reference="ai-system",
            ),
            Field("start", "first day on which it applies (YYYY-MM-DD)", is_date=True),
            Field("end", "last day on which it applies (YYYY-MM-DD)", is_date=True),
            Field("responsible", "function responsible for keeping the conditions"),
            Field(
                "approvers",
                "role that approves it; Top management if the AI Officer needs the exception",
                ("AI Officer", "Top management"),
                is_list=True,
                max_items=1,
            ),
        ),
        approval="yes",
        has_period=True,
        not_past="start",
    ),
    "objective": Register(
        directory="registers/objectives",
        prefix="OBJ",
        template="templates/registers/objective.md",
        owner="AI Officer",
        fields=(
            Field("title", "short name of the objective"),
            Field("goal", "goal or principle of the AI policy that it serves"),
            Field("area", "what it concerns", OBJECTIVE_AREAS),
            Field(
                "ai_systems",
                "IDs of the AI systems it concerns, separated by commas; empty if none or all",
                is_list=True,
                required=False,
                reference="ai-system",
            ),
            Field("due", "date by which it is to be achieved (YYYY-MM-DD)", is_date=True),
            Field("responsible", "function that works on the objective"),
            Field("progress", "progress of the objective", PROGRESS, asked=False),
            Field(
                "approvers",
                "role that approves it",
                ("Top management",),
                is_list=True,
                max_items=1,
                asked=False,
            ),
        ),
        approval="yes",
        not_past="due",
    ),
    "risk": Register(
        directory="registers/risks",
        prefix="RISK",
        template="templates/registers/risk.md",
        owner="Risk owner",
        fields=(
            Field("title", "short name of the risk"),
            Field("concerns", "what the risk concerns", CONCERNS),
            Field(
                "ai_systems",
                "IDs of the AI systems it concerns, separated by commas; empty for the AIMS",
                is_list=True,
                required=False,
                reference="ai-system",
            ),
            Field(
                "objectives",
                "IDs of the AI objectives it endangers, separated by commas",
                is_list=True,
                required=False,
                reference="objective",
            ),
            Field("probability", "probability from 1 (low) to 3 (high)", NUMBERS),
            Field("damage", "potential damage from 1 (low) to 3 (high)", NUMBERS),
            Field("risk_class", "class derived from probability and damage", asked=False),
            Field("handling", "how the risk is handled", HANDLINGS),
            Field(
                "controls",
                "IDs of the related controls (statement of applicability), separated by commas",
                is_list=True,
                required=False,
            ),
            Field(
                "activities",
                "IDs of the issues with the mitigation activities, separated by commas",
                is_list=True,
                required=False,
                reference="issue",
            ),
            Field("responsible", "function that is the risk owner"),
            Field("approvers", "roles that approve it", is_list=True, asked=False),
        ),
        approval="yes",
        derive=derived_values,
        check=concerns_errors,
    ),
    "impact-assessment": Register(
        directory="registers/ai-systems",
        subdirectory="impact-assessments",
        prefix="IMP",
        template="templates/registers/ai-system/impact-assessments/impact-assessment.md",
        owner="AI system owner",
        fields=(
            Field("title", "occasion of the assessment, e.g. First assessment"),
            Field("ai_system", "ID of the AI system", reference="ai-system"),
            Field(
                "approvers",
                "role that approves it; Top management if the AI Officer is the AI system owner",
                ("AI Officer", "Top management"),
                is_list=True,
                max_items=1,
            ),
            Field("rating", "highest damage", NUMBERS, required=False, asked=False),
            Field("result", "result", RESULTS, required=False, asked=False),
            Field(
                "risks",
                "IDs of the risks it has led to",
                is_list=True,
                required=False,
                reference="risk",
                asked=False,
            ),
        ),
        approval="yes",
    ),
}


def split_name(register: Register, path: Path) -> tuple[str, str]:
    """Return the ID and the short name in the file name PATH; both are empty if it is invalid."""
    match = re.fullmatch(rf"({register.prefix}-\d{{4,}})(?:-([a-z0-9-]+))?\.md", path.name)
    return (match[1], match[2] or "") if match else ("", "")


def entry_path(register: Register, name: str, system: str = "") -> str:
    """Return the path of the entry NAME, i.e. <ID>-<short name>, relative to the AIMS.

    SYSTEM is the name of the directory of the AI system to which the entry belongs.
    """
    if register.subdirectory:
        return f"{register.directory}/{system}/{register.subdirectory}/{name}.md"
    parent = f"{register.directory}/{name}" if register.own_directory else register.directory
    return f"{parent}/{name}.md"


def entry_files(aims_dir: Path, register: Register) -> list[Path]:
    """Return the files of all entries of REGISTER, also of those in a wrong place.

    With OWN_DIRECTORY, files in the subdirectories of an entry are records and no entries.
    """
    directory = aims_dir / register.directory
    if register.subdirectory:
        return sorted(directory.glob(f"*/{register.subdirectory}/**/*.md"))
    if register.own_directory:
        return sorted([*directory.glob("*.md"), *directory.glob("*/*.md")])
    return sorted(directory.rglob("*.md"))


def place_error(aims_dir: Path, register: Register, path: Path, title: str) -> str:
    """Return what is wrong with the place or the short name of the entry PATH with TITLE."""
    entry_id, short_name = split_name(register, path)
    if not entry_id:
        return f"the name is not {register.prefix}-<NNNN>-<short name>.md"
    reasons = []
    if not short_name and (short_name := slug(title)):
        reasons.append("the short name is missing")
    if register.own_directory and path.parent == aims_dir / register.directory:
        reasons.append("the entry has no directory of its own")
    elif register.own_directory and path.parent.name != path.stem:
        reasons.append(f"the name of the directory '{path.parent.name}' is not that of the entry")
    system = path.relative_to(aims_dir / register.directory).parts[0]
    if register.subdirectory and path.parent.parent.name != system:
        reasons.append(f"the entry is not directly in {register.subdirectory}/")
    if not reasons:
        return ""
    expected = entry_path(register, "-".join(filter(None, (entry_id, short_name))), system)
    return f"{' and '.join(reasons)}; expected path: {expected}"


def directory_errors(aims_dir: Path, register: Register) -> list[str]:
    """Return the directories of a register with OWN_DIRECTORY that contain no entry."""
    if not register.own_directory:
        return []
    return [
        f"{path.relative_to(aims_dir).as_posix()}: the directory contains no entry"
        for path in sorted((aims_dir / register.directory).glob("*/"))
        if not any(path.glob("*.md"))
    ]


def system_directory(aims_dir: Path, system_id: str) -> str:
    """Return the name of the directory of the AI system SYSTEM_ID."""
    register = REGISTERS["ai-system"]
    for path in entry_files(aims_dir, register):
        if split_name(register, path)[0] == system_id:
            if path.parent != aims_dir / register.directory:
                return path.parent.name
            raise RegisterError(f"the AI system {system_id} has no directory of its own")
    raise RegisterError(f"the AI system {system_id} does not exist")


def entries_by_id(aims_dir: Path, entry_type: str) -> dict[str, dict[str, Value]]:
    """Return the front matter of the readable entries of ENTRY_TYPE by the ID in the file name."""
    register = REGISTERS[entry_type]
    entries = {}
    for path in entry_files(aims_dir, register):
        try:
            entries[split_name(register, path)[0]] = read(path)[0]
        except FrontMatterError:
            continue  # reported as an error of this entry
    return entries


def assessment_errors(aims_dir: Path) -> list[str]:
    """Return what is wrong between the impact assessments, the AI systems and the risks."""
    register = REGISTERS["impact-assessment"]
    systems, risks = entries_by_id(aims_dir, "ai-system"), entries_by_id(aims_dir, "risk")
    findings, active = [], []
    for path in entry_files(aims_dir, register):
        source = path.relative_to(aims_dir).as_posix()
        try:
            data, body = read(path)
        except FrontMatterError:
            continue  # reported as an error of this entry
        system = str(data.get("ai_system"))
        directory = path.relative_to(aims_dir / register.directory).parts[0]
        if system in systems and not re.match(rf"{system}(-|$)", directory):
            findings.append(f"{source}: 'ai_system' is {system}, but it is in {directory}/")
        if data.get("status") == "withdrawn":
            continue  # only evidence; the AI system and the risks may have changed since
        named = data.get("risks")
        findings += [
            f"{source}: the risk {risk} does not concern {system}"
            for risk in (named if isinstance(named, list) else [])
            if risk in risks and system not in (risks[risk].get("ai_systems") or [])
        ]
        if data.get("status") != "active":
            continue
        active.append(system)
        if systems.get(system, {}).get("life_cycle_state") == "retired":
            findings.append(f"{source}: {system} is retired, but the assessment is still active")
        if not data.get("result"):
            findings.append(f"{source}: 'result' is missing")
        try:
            assessment = assess(body)
        except AssessmentError as error:
            findings.append(f"{source}: {error}")
            continue
        for key, value in (("rating", assessment.rating), ("risks", assessment.risks)):
            if data.get(key) != value:
                findings.append(
                    f"{source}: '{key}' is not '{as_text(value)}' as in the negative consequences"
                )
    findings += [
        f"{register.directory}: {system} has {count} active impact assessments"
        for system, count in Counter(active).items()
        if count > 1
    ]
    return findings


def directory_of(entry_type: str) -> str:
    """Return the directory of the entries of ENTRY_TYPE, which can also be "issue"."""
    return ISSUES if entry_type == "issue" else REGISTERS[entry_type].directory


def entry_ids(aims_dir: Path, entry_type: str) -> set[str]:
    """Return the IDs of all entries of ENTRY_TYPE, also of the withdrawn ones."""
    if entry_type == "issue":
        return {issue_id for path in issue_files(aims_dir) if (issue_id := file_id(path))}
    register = REGISTERS[entry_type]
    paths = entry_files(aims_dir, register)
    return {entry_id for path in paths if (entry_id := split_name(register, path)[0])}


def value_error(aims_dir: Path, field: Field, value: Value | None) -> str:
    """Return what is wrong with VALUE for FIELD, or an empty string."""
    if not value:
        return f"'{field.key}' is missing" if field.required else ""
    if isinstance(value, list) != field.is_list:
        return f"'{field.key}' must be {'a list' if field.is_list else 'a single value'}"
    items = value if isinstance(value, list) else [value]
    if field.max_items and len(items) > field.max_items:
        return f"'{field.key}' has more than {field.max_items} value(s): {', '.join(items)}"
    known = entry_ids(aims_dir, field.reference) if field.reference else set()
    for item in items:
        if field.choices and item not in field.choices:
            return f"'{field.key}': '{item}' is not one of: {', '.join(field.choices)}"
        if field.reference and item not in known:
            return f"'{field.key}': '{item}' is not in {directory_of(field.reference)}/"
        if field.is_date and not valid_date(item):
            return f"'{field.key}': not a valid date (YYYY-MM-DD): {item}"
    return ""


def as_text(value: Value) -> str:
    """Return VALUE for a message; the items of a list are separated by commas."""
    return ", ".join(value) if isinstance(value, list) else value


def valid_date(value: Value | None) -> date | None:
    """Return the date VALUE, or None if it is not a date of the form YYYY-MM-DD."""
    try:
        return to_date(value) if isinstance(value, str) else None
    except ReviewError:
        return None


def period_errors(data: dict[str, Value]) -> list[str]:
    """Return what is wrong with the order of the dates of an entry with a period."""
    start, end = valid_date(data.get("start")), valid_date(data.get("end"))
    if not end:
        return []  # reported as an error of the field
    errors = []
    if start and end < start:
        errors.append(f"'end' ({end}) is before 'start' ({start})")
    if value := data.get("next_review"):
        next_review = valid_date(value)
        if not next_review:
            errors.append(f"'next_review': not a valid date (YYYY-MM-DD): {value}")
        elif next_review > end:
            errors.append(f"'next_review' ({next_review}) is after 'end' ({end})")
    return errors


def control_errors(aims_dir: Path, data: dict[str, Value]) -> list[str]:
    """Return the controls of a risk that the statement of applicability excludes or lacks."""
    named = data.get("controls")
    if not isinstance(named, list) or not named or data.get("status") == "withdrawn":
        return []
    known = decisions(aims_dir)
    return [
        f"'controls': {control} is excluded in {STATEMENT}"
        if control in known
        else f"'controls': '{control}' is not in {STATEMENT}"
        for control in named
        if known.get(control, EXCLUDED) == EXCLUDED
    ]


def entry_errors(aims_dir: Path, register: Register, data: dict[str, Value]) -> list[str]:
    """Return what is wrong with the values of an entry of REGISTER."""
    errors = [e for f in register.fields if (e := value_error(aims_dir, f, data.get(f.key)))]
    errors += register.check(data) + control_errors(aims_dir, data)
    return errors + (period_errors(data) if register.has_period else [])


def next_id(aims_dir: Path, register: Register) -> str:
    """Return the highest ID of the register plus one; withdrawn entries count, too."""
    paths = entry_files(aims_dir, register)
    ids = (split_name(register, path)[0] for path in paths)
    highest = max((int(i.removeprefix(f"{register.prefix}-")) for i in ids if i), default=0)
    return f"{register.prefix}-{highest + 1:04d}"


def new_entry(aims_dir: Path, entry_type: str, values: dict[str, Value], today: date) -> Path:
    """Create an entry with VALUES in the register of ENTRY_TYPE and return its path."""
    register = REGISTERS[entry_type]
    asked = replace(register, fields=tuple(field for field in register.fields if field.asked))
    errors = entry_errors(aims_dir, asked, values)
    if (day := valid_date(values.get(register.not_past))) and day < today:
        errors.append(f"'{register.not_past}' is in the past: {day}")
    if errors:
        raise RegisterError("; ".join(errors))

    entry_id = next_id(aims_dir, register)
    meta = {"id": entry_id, **values, **register.derive(values)}
    text = INSTRUCTION.sub("", (aims_dir / register.template).read_text(encoding="utf-8"))
    for key, value in meta.items():
        line = f"{key}: [{', '.join(value)}]" if isinstance(value, list) else f"{key}: {value}"
        # The function keeps backslashes in the value.
        text, count = re.subn(rf"^{key}:.*$", lambda _, new=line: new, text, count=1, flags=re.M)
        if not count:
            raise RegisterError(f"{register.template} has no key '{key}'")
    text = HEADING.sub(lambda _: f"# {values['title']}", text, count=1)
    # Reading the entry back finds values that the front matter cannot hold.
    try:
        data, _ = parse(text, entry_id)
    except FrontMatterError as error:
        raise RegisterError(f"invalid value: {error}") from error
    for key, value in meta.items():
        if data[key] != value:
            raise RegisterError(f"'{key}' cannot be stored in the front matter: {value}")

    name = "-".join(filter(None, (entry_id, slug(str(values["title"])))))
    system = system_directory(aims_dir, str(values["ai_system"])) if register.subdirectory else ""
    path = aims_dir / entry_path(register, name, system)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as file:
        file.write(text)
    return path


def check_entries(aims_dir: Path) -> list[str]:
    """Return the errors of all entries of all registers."""
    findings = []
    for entry_type, register in REGISTERS.items():
        ids = []
        findings += directory_errors(aims_dir, register)
        for path in entry_files(aims_dir, register):
            source = path.relative_to(aims_dir).as_posix()
            entry_id, _ = split_name(register, path)
            try:
                data, _ = parse(path.read_text(encoding="utf-8"), source)
            except FrontMatterError as error:
                findings.append(str(error))
                continue
            ids.append(data.get("id"))
            if error := place_error(aims_dir, register, path, str(data.get("title", ""))):
                findings.append(f"{source}: {error}")
            expected: dict[str, Value] = {"type": entry_type, "owner": register.owner}
            if entry_id:
                expected["id"] = entry_id
            if register.approval:
                expected["approval"] = register.approval
            expected |= register.derive(data)
            findings += [
                f"{source}: '{key}' is not '{as_text(value)}'"
                for key, value in expected.items()
                if data.get(key) != value
            ]
            findings += [f"{source}: {e}" for e in entry_errors(aims_dir, register, data)]
        findings += [
            f"{register.directory}: the ID '{entry_id}' is used {count} times"
            for entry_id, count in Counter(map(str, ids)).items()
            if count > 1
        ]
    return findings + assessment_errors(aims_dir)


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="python3 scripts/registers.py",
        description="Create and check the entries of the registers of the AIMS.",
    )
    commands = result.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="check all entries; exit with 1 if one has errors")
    new = commands.add_parser("new", help="create an entry with the next free ID")
    types = new.add_subparsers(dest="type", required=True)
    for entry_type, register in REGISTERS.items():
        entry = types.add_parser(entry_type, help=f"new entry in {register.directory}/")
        for field in (field for field in register.fields if field.asked):
            choices = f": {', '.join(field.choices)}" if field.choices else ""
            entry.add_argument(
                f"--{field.key.replace('_', '-')}", dest=field.key, help=field.help + choices
            )
    return result


def main(
    argv: list[str] | None = None, aims_dir: Path = AIMS_DIR, today: date | None = None
) -> int:
    for stream in (sys.stdout, sys.stderr):
        # Windows consoles may use another encoding; tests replace the streams.
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parser().parse_args(argv)
    if args.command == "check":
        findings = check_entries(aims_dir)
        for finding in findings:
            print(finding, file=sys.stderr)
        return 1 if findings else 0
    values: dict[str, Value] = {}
    for field in (field for field in REGISTERS[args.type].fields if field.asked):
        value = (getattr(args, field.key) or "").strip()
        items = [item.strip() for item in value.split(",") if item.strip()]
        values[field.key] = items if field.is_list else value
    try:
        path = new_entry(aims_dir, args.type, values, today or date.today())
    except RegisterError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(path.relative_to(aims_dir).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main())
