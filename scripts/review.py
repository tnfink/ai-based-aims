#!/usr/bin/env python3
"""Lists the documents due for review and records reviews in their front matter.

Usage (from any directory of the AIMS repository):

    python3 scripts/review.py due                  List all documents due for review today
    python3 scripts/review.py done FILE...         Record that these documents were reviewed today
        [--date YYYY-MM-DD]                        ... or on this earlier date
        [--next-review YYYY-MM-DD]                 ... with an earlier next review than calculated

"done" sets `status: active`, `reviewed` and `next_review`. The next review is calculated from the
review interval, the key `review_interval_months` in the front matter of the policy
policy/control-of-documented-information.md. A document with the key `end`, e.g. an exception,
applies only until this date: its next review is at the latest on it, and after it, no review is
recorded. The next review of a document with the key `due`, e.g. an AI objective, is at the latest
on this date; from this date on, the review interval applies again. If one file or date is invalid,
nothing is changed. Risks and impact assessments are evaluated with scripts/risks.py and
scripts/impacts.py instead, which record the result. The statement of applicability is refused as
long as a control is undecided.

The script does not approve anything: a document with `approval: yes` still needs the approval of
a person (section 5 of the policy; skill review-aims-documents).
"""

from __future__ import annotations

import argparse
import calendar
import re
import sys
from datetime import date
from pathlib import Path

from controls import STATEMENT, statement_errors
from frontmatter import FrontMatterError, read
from impact_criteria import INTERVAL_KEY as ASSESSMENT_KEY
from impact_criteria import PROCESS as ASSESSMENT_PROCESS
from reports import DATE, Document, ReportError, cell, read_documents
from risk_criteria import CLASSES, PROCESS, interval_key

AIMS_DIR = Path(__file__).resolve().parent.parent
POLICY = "policy/control-of-documented-information.md"
INTERVAL_KEY = "review_interval_months"
INTERVAL = re.compile(r"[1-9]\d{0,2}")
# Entries that are evaluated with a script of their own, by the type of the entry.
EVALUATED = {"risk": "scripts/risks.py", "impact-assessment": "scripts/impacts.py"}
REVIEWED_STATUS = "active"


class ReviewError(Exception):
    """A review cannot be recorded; nothing was changed."""


def to_date(text: str) -> date:
    """Return the date TEXT, which must have the form YYYY-MM-DD."""
    try:
        if DATE.match(text):
            return date.fromisoformat(text)
    except ValueError:
        pass
    raise ReviewError(f"not a valid date (YYYY-MM-DD): {text}")


def add_months(start: date, months: int) -> date:
    """Return the same day MONTHS later, or the last day of that month if it is shorter."""
    years, month = divmod(start.month - 1 + months, 12)
    year, month = start.year + years, month + 1
    return date(year, month, min(start.day, calendar.monthrange(year, month)[1]))


def interval(aims_dir: Path, name: str = POLICY, key: str = INTERVAL_KEY) -> int:
    """Return the number of months in KEY of the document NAME, by default the review interval."""
    value = read(aims_dir / name)[0].get(key)
    if not isinstance(value, str) or not INTERVAL.fullmatch(value):
        raise ReviewError(f"{name}: '{key}' is not a whole number of months: {value}")
    return int(value)


def evaluation_interval(aims_dir: Path, document: Document) -> int:
    """Return the number of months until the next evaluation of a risk or an assessment."""
    if document.meta.get("type") == "impact-assessment":
        return interval(aims_dir, ASSESSMENT_PROCESS, ASSESSMENT_KEY)
    class_name = str(document.meta.get("risk_class"))
    if class_name not in CLASSES:
        raise ReviewError(f"{document.path}: 'risk_class' is invalid: {class_name}")
    return interval(aims_dir, PROCESS, interval_key(class_name))


def documents(aims_dir: Path) -> list[Document]:
    """Return all documents that are reviewed: those with the key `next_review`."""
    return [d for d in read_documents(aims_dir, "**/*.md") if "next_review" in d.meta]


def due_documents(aims_dir: Path, today: date) -> list[Document]:
    """Return the documents whose first or next review is due on TODAY, without withdrawn ones."""
    due = []
    for document in documents(aims_dir):
        next_review = str(document.meta["next_review"])
        if document.meta.get("status") != "withdrawn" and (
            not next_review or to_date(next_review) <= today
        ):
            due.append(document)
    return due


def due_table(due: list[Document]) -> str:
    """Return a Markdown table of the documents DUE with everything needed for their review."""
    lines = [
        "| Document | Title | Status | Owner | Approval | Approvers | Next review |",
        "|----------|-------|--------|-------|----------|-----------|-------------|",
    ]
    keys = ("title", "status", "owner", "approval", "approvers", "next_review")
    for document in due:
        cells = [document.path, *(cell(document.meta.get(key)) for key in keys)]
        lines.append(f"| {' | '.join(cells)} |")
    return "\n".join(lines)


def reviewed_text(path: Path, name: str, values: dict[str, str]) -> str:
    """Return the text of the document PATH with VALUES in its front matter."""
    text = path.read_text(encoding="utf-8")
    for key, value in values.items():
        # The front matter comes first, so the first match is the key and not the body.
        text, count = re.subn(rf"^{key}:.*$", f"{key}: {value}", text, count=1, flags=re.M)
        if not count:
            raise ReviewError(f"{name}: the key '{key}' is missing")
    return text


def record_review(
    aims_dir: Path,
    files: list[Path],
    reviewed: date,
    today: date,
    next_review: date | None = None,
    evaluation: bool = False,
) -> dict[str, date]:
    """Record the review of FILES on the date REVIEWED and return the next review of each.

    The types in EVALUATED are only accepted with EVALUATION, i.e. from their scripts.
    """
    if reviewed > today:
        raise ReviewError(f"the date of the review is in the future: {reviewed}")
    latest = add_months(reviewed, interval(aims_dir))
    next_review = next_review or latest
    if not reviewed < next_review <= latest:
        raise ReviewError(
            f"the next review must be after {reviewed} and at the latest on {latest} "
            f"(review interval of the policy): {next_review}"
        )
    known = {(aims_dir / document.path).resolve(): document for document in documents(aims_dir)}
    changed = {}
    result = {}
    for file in files:
        document = known.get(file.resolve())
        if document is None:
            raise ReviewError(f"not a document of the AIMS that is reviewed: {file}")
        if document.meta.get("status") not in ("draft", "active"):
            raise ReviewError(
                f"{document.path}: only drafts and active documents are reviewed, "
                f"not '{document.meta.get('status')}'"
            )
        if (last := str(document.meta.get("reviewed", ""))) and to_date(last) > reviewed:
            raise ReviewError(f"{document.path}: the last review was later, on {last}")
        end = to_date(str(document.meta["end"])) if "end" in document.meta else None
        if end and end < today:
            raise ReviewError(f"{document.path}: has ended on {end}; it is not reviewed any more")
        due = to_date(str(document.meta["due"])) if "due" in document.meta else None
        limits = [limit for limit in (end, due if due and reviewed < due else None) if limit]
        if document.path == STATEMENT and (errors := statement_errors(aims_dir, complete=True)):
            raise ReviewError("\n".join(["the statement is not complete:", *errors]))
        entry_type = str(document.meta.get("type"))
        if entry_type in EVALUATED:
            if not evaluation:
                raise ReviewError(f"{document.path}: evaluate it with {EVALUATED[entry_type]}")
            limits.append(add_months(reviewed, evaluation_interval(aims_dir, document)))
        result[document.path] = min([next_review, *limits])
        values = {
            "status": REVIEWED_STATUS,
            "reviewed": reviewed.isoformat(),
            "next_review": result[document.path].isoformat(),
        }
        path = aims_dir / document.path
        changed[path] = reviewed_text(path, document.path, values)
    for path, text in changed.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    return result


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="python3 scripts/review.py",
        description="List the documents due for review and record reviews.",
    )
    commands = result.add_subparsers(dest="command", required=True)
    commands.add_parser("due", help="list all documents due for review today")
    done = commands.add_parser("done", help="record the review of documents")
    done.add_argument("files", nargs="+", type=Path, metavar="FILE", help="reviewed document")
    done.add_argument("--date", help="date of the review (default: today)")
    done.add_argument("--next-review", help="next review, if earlier than calculated")
    return result


def main(
    argv: list[str] | None = None, aims_dir: Path = AIMS_DIR, today: date | None = None
) -> int:
    for stream in (sys.stdout, sys.stderr):
        # Windows consoles may use another encoding; tests replace the streams.
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parser().parse_args(argv)
    today = today or date.today()
    try:
        if args.command == "due":
            due = due_documents(aims_dir, today)
            print(due_table(due) if due else "No document is due for review.")
            return 0
        reviewed = to_date(args.date) if args.date else today
        chosen = to_date(args.next_review) if args.next_review else None
        recorded = record_review(aims_dir, args.files, reviewed, today, chosen)
    except (ReviewError, ReportError, FrontMatterError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"Recorded the review of {len(recorded)} document(s):")
    for path, next_review in recorded.items():
        print(f"{path}: next review: {next_review}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
