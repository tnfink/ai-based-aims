#!/usr/bin/env python3
"""Records the evaluation of a risk in its entry in registers/risks/.

Usage (from any directory of the AIMS repository):

    python3 scripts/risks.py evaluate RISK-0001 --probability 1 --damage 3 \\
        --conclusion "All answers are now checked by a person" [--handling mitigate] \\
        [--next-review YYYY-MM-DD]

"evaluate" sets the probability and the damage, derives the risk class and the approving roles from
them, adds a row to the table "Evaluations", and sets `status: active`, `reviewed` and
`next_review`. The next evaluation depends on the class (front matter of the process AI risk
management); a shorter review interval of the AIMS applies instead. Without --handling, the handling
stays the same. If a value is invalid, nothing is changed.

The script does not approve anything: it prints whether the evaluation needs an approval. New risks
are created with "python3 scripts/registers.py new risk".
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

from frontmatter import FrontMatterError, Value, read
from registers import REGISTERS, split_name
from reports import ReportError
from review import ReviewError, record_review, reviewed_text, to_date
from risk_criteria import HANDLINGS, NUMBERS, derived_values

AIMS_DIR = Path(__file__).resolve().parent.parent
SECTION = re.compile(r"^## Evaluations$.*?(?=^## |\Z)", re.M | re.S)


class RiskError(Exception):
    """The evaluation cannot be recorded; nothing was changed."""


def find_risk(aims_dir: Path, risk_id: str) -> Path:
    """Return the file of the risk RISK_ID."""
    register = REGISTERS["risk"]
    paths = sorted((aims_dir / register.directory).glob("*.md"))
    found = [path for path in paths if split_name(register, path)[0] == risk_id]
    if len(found) != 1:
        raise RiskError(f"{len(found)} risks with the ID '{risk_id}' in {register.directory}/")
    return found[0]


def add_row(text: str, row: str, name: str) -> str:
    """Return TEXT with ROW at the end of the table in the section "Evaluations"."""
    section = SECTION.search(text)
    rows = list(re.finditer(r"^\|.*$", section[0], re.M)) if section else []
    if not section or not rows:
        raise RiskError(f'{name}: no table in the section "Evaluations"')
    position = section.start() + rows[-1].end()
    return f"{text[:position]}\n{row}{text[position:]}"


def evaluate(
    aims_dir: Path,
    risk_id: str,
    values: dict[str, str],
    conclusion: str,
    today: date,
    next_review: date | None = None,
) -> list[str]:
    """Record an evaluation with the VALUES of probability, damage and handling."""
    conclusion = conclusion.strip()
    if not conclusion or "|" in conclusion or len(conclusion.splitlines()) > 1:
        raise RiskError("the conclusion must be one line without '|'")
    path = find_risk(aims_dir, risk_id)
    original = path.read_text(encoding="utf-8")
    old, _ = read(path)
    new: dict[str, Value] = {**old, **values}
    if new.get("handling") not in HANDLINGS:
        raise RiskError(f"'handling' is not one of: {', '.join(HANDLINGS)}")
    derived = derived_values(new)
    changed = {**values, "risk_class": str(derived["risk_class"])}
    changed["approvers"] = f"[{', '.join(derived['approvers'])}]"
    text = reviewed_text(path, path.name, changed)
    cells = (today, new["probability"], new["damage"], derived["risk_class"], new["handling"])
    text = add_row(text, f"| {' | '.join(map(str, cells))} | {conclusion} |", path.name)
    path.write_text(text, encoding="utf-8", newline="\n")
    try:
        dates = record_review(aims_dir, [path], today, today, next_review, evaluation=True)
    except Exception:
        path.write_text(original, encoding="utf-8", newline="\n")
        raise

    before, after = old.get("risk_class"), derived["risk_class"]
    is_new = old.get("status") == "draft"
    needs_approval = is_new or before != after or old.get("handling") != new["handling"]
    return [
        f"{risk_id}: class {after if is_new or before == after else f'{before} -> {after}'}, "
        f"handling {new['handling']}, next evaluation: {next(iter(dates.values()))}",
        f"Approval needed by: {' and '.join(derived['approvers'])}"
        if needs_approval
        else "No approval needed: neither the class nor the handling has changed.",
    ]


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="python3 scripts/risks.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    commands = result.add_subparsers(dest="command", required=True, metavar="COMMAND")
    command = commands.add_parser("evaluate", help="record the evaluation of a risk")
    command.add_argument("id", metavar="ID", help="e.g. RISK-0001")
    command.add_argument("--probability", required=True, choices=NUMBERS, help="1 (low) to 3")
    command.add_argument("--damage", required=True, choices=NUMBERS, help="1 (low) to 3 (high)")
    command.add_argument("--handling", choices=HANDLINGS, help="default: unchanged")
    command.add_argument("--conclusion", required=True, help="reason and what follows, one line")
    command.add_argument("--next-review", help="next evaluation, if earlier than calculated")
    return result


def main(
    argv: list[str] | None = None, aims_dir: Path = AIMS_DIR, today: date | None = None
) -> int:
    for stream in (sys.stdout, sys.stderr):
        # Windows consoles may use another encoding; tests replace the streams.
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parser().parse_args(argv)
    values = {"probability": args.probability, "damage": args.damage}
    if args.handling:
        values["handling"] = args.handling
    try:
        chosen = to_date(args.next_review) if args.next_review else None
        lines = evaluate(aims_dir, args.id, values, args.conclusion, today or date.today(), chosen)
    except (RiskError, ReviewError, ReportError, FrontMatterError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
