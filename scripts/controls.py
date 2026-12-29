#!/usr/bin/env python3
"""Checks the statement of applicability and compares it with the requirements map.

Usage (from any directory of the AIMS repository):

    python3 scripts/controls.py check    Check both files; exit with 1 if there are errors

The statement (policy/statement-of-applicability.md) contains the decision and the reason for every
control, the map (iso42001-map.md) its status and implementation. Both must contain the controls of
Annex A of ISO/IEC 42001 and the same additional controls (ORG.<number>), each of them once and with
the same topic. Every decision needs a reason. A control can only be undecided in a draft.

"python3 scripts/registers.py check" compares the controls that the risks name with the statement.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from frontmatter import FrontMatterError, read

AIMS_DIR = Path(__file__).resolve().parent.parent
STATEMENT = "policy/statement-of-applicability.md"
MAP = "iso42001-map.md"
UNDECIDED, INCLUDED, EXCLUDED = "undecided", "included", "excluded"
# The numbers of the controls of Annex A: the group and its last number; the first one is 2.
GROUPS = (
    ("A.2", 4),
    ("A.3", 3),
    ("A.4", 6),
    ("A.5", 5),
    ("A.6.1", 3),
    ("A.6.2", 8),
    ("A.7", 6),
    ("A.8", 5),
    ("A.9", 4),
    ("A.10", 4),
)
ANNEX_A = tuple(f"{group}.{number}" for group, last in GROUPS for number in range(2, last + 1))
ADDITIONAL = re.compile(r"ORG\.[1-9]\d*")
CHAPTER = re.compile(r"\d+(\.\d+)+")
CELLS = re.compile(r"(?<!\\)\|")


@dataclass(frozen=True)
class Control:
    """A row of the statement (decision and reason) or of the map (status and implementation)."""

    id: str
    topic: str
    first: str
    second: str


def controls(body: str) -> list[Control]:
    """Return the rows of all tables in BODY that have three columns and list controls.

    These are the tables whose first column is called "Control" or "Requirement". The rows of the
    map for the chapters of the standard are left out.
    """
    rows, in_table = [], False
    for line in body.splitlines():
        cells = [cell.strip() for cell in CELLS.split(line.strip())[1:-1]]
        if not line.startswith("|") or len(cells) != 3:
            in_table = False
        elif cells[0] in ("Control", "Requirement"):
            in_table = True
        elif in_table and not cells[0].startswith("---"):
            name, _, topic = cells[0].partition(" ")
            if not CHAPTER.fullmatch(name):
                rows.append(Control(name, topic.strip(), cells[1], cells[2]))
    return rows


def decisions(aims_dir: Path) -> dict[str, str]:
    """Return the decision for every control of the statement by its ID."""
    path = aims_dir / STATEMENT
    if not path.is_file():
        return {}
    return {control.id: control.first for control in controls(read(path)[1])}


def table_errors(name: str, rows: list[Control]) -> list[str]:
    """Return the controls that are missing, listed twice or unknown in ROWS of the file NAME."""
    counts = Counter(row.id for row in rows)
    return [
        *(f"{name}: {control} is missing" for control in ANNEX_A if control not in counts),
        *(f"{name}: {control} is listed {n} times" for control, n in counts.items() if n > 1),
        *(
            f"{name}: '{control}' is no control of Annex A and not of the form ORG.<number>"
            for control in counts
            if control not in ANNEX_A and not ADDITIONAL.fullmatch(control)
        ),
    ]


def decision_errors(rows: list[Control], complete: bool) -> list[str]:
    """Return what is wrong with the decisions in ROWS; if COMPLETE, none may be undecided."""
    errors = []
    for row in rows:
        if row.first not in (UNDECIDED, INCLUDED, EXCLUDED):
            errors.append(f"{STATEMENT}: {row.id}: invalid decision '{row.first}'")
        elif row.first == UNDECIDED and complete:
            errors.append(f"{STATEMENT}: {row.id} is undecided")
        elif row.first != UNDECIDED and not row.second:
            errors.append(f"{STATEMENT}: {row.id}: the reason is missing")
    return errors


def statement_errors(aims_dir: Path, complete: bool = False) -> list[str]:
    """Return the errors of the statement and the map.

    With COMPLETE, a draft is checked like a statement that is in force.
    """
    findings, tables = [], {}
    for name in (STATEMENT, MAP):
        try:
            data, body = read(aims_dir / name)
        except (OSError, FrontMatterError) as error:
            return [f"{name}: cannot be read: {error}"]
        tables[name] = controls(body)
        findings += table_errors(name, tables[name])
        if name == STATEMENT:
            findings += decision_errors(tables[name], complete or data.get("status") != "draft")

    topics = {name: {row.id: row.topic for row in rows} for name, rows in tables.items()}
    for name, other in ((STATEMENT, MAP), (MAP, STATEMENT)):
        findings += [
            f"{name}: {control} is missing, but it is in {other}"
            for control in topics[other]
            if ADDITIONAL.fullmatch(control) and control not in topics[name]
        ]
    findings += [
        f"{STATEMENT}: {control}: the topic '{topic}' is not that of the map"
        for control, topic in topics[STATEMENT].items()
        if topics[MAP].get(control, topic) != topic
    ]
    return findings


def main(argv: list[str] | None = None, aims_dir: Path = AIMS_DIR) -> int:
    for stream in (sys.stdout, sys.stderr):
        # Windows consoles may use another encoding; tests replace the streams.
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        prog="python3 scripts/controls.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")
    commands.add_parser("check", help="check the statement and the map")
    parser.parse_args(argv)
    findings = statement_errors(aims_dir)
    for finding in findings:
        print(finding, file=sys.stderr)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
