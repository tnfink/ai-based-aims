#!/usr/bin/env python3
"""Creates and checks the entries of the registers of the AIMS.

Usage (from any directory of the AIMS repository):

    python3 scripts/registers.py new ai-system --title NAME --purpose SENTENCE \\
        --organization-roles "AI customer, AI producer" --life-cycle-state operation \\
        --responsible FUNCTION
    python3 scripts/registers.py new exception --title NAME --rule "POL-0004, section Principles" \\
        --applies-to DEPARTMENT --ai-systems "AIS-0002" --start YYYY-MM-DD --end YYYY-MM-DD \\
        --responsible FUNCTION --approvers "AI Officer"
    python3 scripts/registers.py check        Check all entries; exit with 1 if one has errors

A register is a directory with one file per entry. "new" creates an entry with the next free ID
from the template of the register, fills in the front matter and the heading, removes the
instructions of the template (HTML comments) and prints the path of the entry. If a value is
missing or invalid, nothing is created. The body is completed by hand afterwards.

To add a register, add its template to templates/registers/ and an entry to REGISTERS.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from frontmatter import FrontMatterError, Value, parse
from review import ReviewError, to_date

AIMS_DIR = Path(__file__).resolve().parent.parent
INSTRUCTION = re.compile(r"<!--.*?-->\n*", re.S)
HEADING = re.compile(r"^# .*$", re.M)


class RegisterError(Exception):
    """An entry cannot be created; nothing was changed."""


@dataclass(frozen=True)
class Field:
    """A front matter key of an entry; CHOICES are its valid values, if limited.

    REFERENCE is the type of the entries whose IDs are the valid values. MAX_ITEMS limits the length
    of a list; 0 means no limit.
    """

    key: str
    help: str
    choices: tuple[str, ...] = ()
    is_list: bool = False
    is_date: bool = False
    required: bool = True
    reference: str = ""
    max_items: int = 0


@dataclass(frozen=True)
class Register:
    """A register: its entries are DIRECTORY/PREFIX-<NNNN>.md, created from TEMPLATE.

    APPROVAL is the value that the key `approval` must have, if it is fixed. With HAS_PERIOD, an
    entry applies from the date in `start` to the date in `end`, and is approved before it starts.
    """

    directory: str
    prefix: str
    template: str
    owner: str
    fields: tuple[Field, ...]
    approval: str = ""
    has_period: bool = False


# The roles the organization itself can have for an AI system (policy/roles.md).
ORGANIZATION_ROLES = ("AI provider", "AI producer", "AI customer", "AI partner")
LIFE_CYCLE_STATES = ("planned", "development", "operation", "retired")
# The registers by the type of their entries (front matter key `type`).
REGISTERS = {
    "ai-system": Register(
        directory="registers/ai-systems",
        prefix="AIS",
        template="templates/registers/ai-system.md",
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
    ),
}


def entry_ids(aims_dir: Path, entry_type: str) -> set[str]:
    """Return the IDs of all entries of ENTRY_TYPE, also of the withdrawn ones."""
    register = REGISTERS[entry_type]
    return {path.stem for path in (aims_dir / register.directory).glob(f"{register.prefix}-*.md")}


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
            return f"'{field.key}': '{item}' is not in {REGISTERS[field.reference].directory}/"
        if field.is_date and not valid_date(item):
            return f"'{field.key}': not a valid date (YYYY-MM-DD): {item}"
    return ""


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


def entry_errors(aims_dir: Path, register: Register, data: dict[str, Value]) -> list[str]:
    """Return what is wrong with the values of an entry of REGISTER."""
    errors = [e for f in register.fields if (e := value_error(aims_dir, f, data.get(f.key)))]
    return errors + (period_errors(data) if register.has_period else [])


def next_id(aims_dir: Path, register: Register) -> str:
    """Return the highest ID of the register plus one; withdrawn entries count, too."""
    name = re.compile(rf"{register.prefix}-(\d+)\.md")
    matches = (name.fullmatch(path.name) for path in (aims_dir / register.directory).glob("*.md"))
    return f"{register.prefix}-{max((int(m.group(1)) for m in matches if m), default=0) + 1:04d}"


def new_entry(aims_dir: Path, entry_type: str, values: dict[str, Value], today: date) -> Path:
    """Create an entry with VALUES in the register of ENTRY_TYPE and return its path."""
    register = REGISTERS[entry_type]
    errors = entry_errors(aims_dir, register, values)
    if register.has_period and (start := valid_date(values.get("start"))) and start < today:
        errors.append(f"'start' is in the past, but the entry is approved in advance: {start}")
    if errors:
        raise RegisterError("; ".join(errors))

    entry_id = next_id(aims_dir, register)
    meta = {"id": entry_id, **values}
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

    path = aims_dir / register.directory / f"{entry_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as file:
        file.write(text)
    return path


def check_entries(aims_dir: Path) -> list[str]:
    """Return the errors of all entries of all registers."""
    findings = []
    for entry_type, register in REGISTERS.items():
        name = re.compile(rf"{register.prefix}-\d{{4,}}\.md")
        ids = []
        for path in sorted((aims_dir / register.directory).rglob("*.md")):
            source = path.relative_to(aims_dir).as_posix()
            if not name.fullmatch(path.name):
                findings.append(f"{source}: the name is not {register.prefix}-<NNNN>.md")
            try:
                data, _ = parse(path.read_text(encoding="utf-8"), source)
            except FrontMatterError as error:
                findings.append(str(error))
                continue
            ids.append(data.get("id"))
            expected = {"id": path.stem, "type": entry_type, "owner": register.owner}
            if register.approval:
                expected["approval"] = register.approval
            findings += [
                f"{source}: '{key}' is not '{value}'"
                for key, value in expected.items()
                if data.get(key) != value
            ]
            findings += [f"{source}: {e}" for e in entry_errors(aims_dir, register, data)]
        findings += [
            f"{register.directory}: the ID '{entry_id}' is used {count} times"
            for entry_id, count in Counter(map(str, ids)).items()
            if count > 1
        ]
    return findings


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
        for field in register.fields:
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
    for field in REGISTERS[args.type].fields:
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
