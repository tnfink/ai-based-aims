"""Functions that the scripts for evaluations share: risks.py and impacts.py."""

from __future__ import annotations

import re
from pathlib import Path

from registers import REGISTERS, directory_of, entry_files, split_name

SECTION = re.compile(r"^## Evaluations$.*?(?=^## |\Z)", re.M | re.S)


class EvaluationError(Exception):
    """The evaluation cannot be recorded; nothing was changed."""


def find_entry(aims_dir: Path, entry_type: str, entry_id: str) -> Path:
    """Return the file of the entry ENTRY_ID in the register of ENTRY_TYPE."""
    register = REGISTERS[entry_type]
    paths = entry_files(aims_dir, register)
    found = [path for path in paths if split_name(register, path)[0] == entry_id]
    if len(found) != 1:
        raise EvaluationError(
            f"{len(found)} entries with the ID '{entry_id}' in {directory_of(entry_type)}/"
        )
    return found[0]


def one_line(conclusion: str) -> str:
    """Return CONCLUSION without surrounding spaces; it must fit into a table cell."""
    conclusion = conclusion.strip()
    if not conclusion or "|" in conclusion or len(conclusion.splitlines()) > 1:
        raise EvaluationError("the conclusion must be one line without '|'")
    return conclusion


def add_row(text: str, cells: tuple[object, ...], name: str) -> str:
    """Return TEXT with a row of CELLS at the end of the table in the section "Evaluations"."""
    section = SECTION.search(text)
    rows = list(re.finditer(r"^\|.*$", section[0], re.M)) if section else []
    if not section or not rows:
        raise EvaluationError(f'{name}: no table in the section "Evaluations"')
    position = section.start() + rows[-1].end()
    return f"{text[:position]}\n| {' | '.join(map(str, cells))} |{text[position:]}"
