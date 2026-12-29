#!/usr/bin/env python3
"""Records the evaluation of an impact assessment of an AI system.

Usage (from any directory of the AIMS repository):

    python3 scripts/impacts.py evaluate IMP-0001 --result "acceptable with measures" \\
        --conclusion "Answers are checked by a person" [--next-review YYYY-MM-DD]

"evaluate" checks that the assessment is complete, derives the rating and the risks from its table
"Negative consequences", adds a row to the table "Evaluations", and sets `status: active`,
`reviewed` and `next_review` (interval in the front matter of the process AI impact assessment; a
shorter review interval of the AIMS applies instead).

- A draft becomes the valid assessment: the assessment of the same AI system that was valid before
  gets the status `withdrawn`. This needs an approval.
- A valid assessment is confirmed without an approval. This is refused if the rating or the result
  has changed, or if there are more negative consequences with 2 or 3: create a new assessment.

If something is invalid, nothing is changed. The script does not approve anything. New assessments
are created with "python3 scripts/registers.py new impact-assessment".
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from evaluations import EvaluationError, add_row, find_entry, one_line
from frontmatter import FrontMatterError, read
from impact_criteria import RESULTS, Assessment, AssessmentError, assess, table
from registers import REGISTERS, check_entries, entry_files
from reports import ReportError
from review import ReviewError, record_review, reviewed_text, to_date

AIMS_DIR = Path(__file__).resolve().parent.parent


def refuse_changes(path: Path, assessment: Assessment, result: str) -> None:
    """Raise an EvaluationError if the valid assessment PATH must be replaced by a new one."""
    data, body = read(path)
    evaluations = table(body, "Evaluations")
    severe = int(evaluations[-1][2]) if evaluations and evaluations[-1][2].isdigit() else 0
    reasons = []
    if data.get("rating") != assessment.rating:
        reasons.append(f"the rating changes from {data.get('rating')} to {assessment.rating}")
    if data.get("result") != result:
        reasons.append(f"the result changes from '{data.get('result')}' to '{result}'")
    if assessment.severe > severe:
        reasons.append("there is a new negative consequence with 2 or 3")
    if reasons:
        raise EvaluationError(
            f"{path.name}: {' and '.join(reasons)}; undo the changes of this file and create a new "
            "assessment, which needs an approval"
        )


def valid_assessments(aims_dir: Path, system: str) -> list[Path]:
    """Return the files of the active assessments of the AI system SYSTEM."""
    found = []
    for path in entry_files(aims_dir, REGISTERS["impact-assessment"]):
        data, _ = read(path)
        if data.get("ai_system") == system and data.get("status") == "active":
            found.append(path)
    return found


def evaluate(
    aims_dir: Path,
    assessment_id: str,
    result: str,
    conclusion: str,
    today: date,
    next_review: date | None = None,
) -> list[str]:
    """Record an evaluation of the assessment ASSESSMENT_ID with RESULT."""
    conclusion = one_line(conclusion)
    path = find_entry(aims_dir, "impact-assessment", assessment_id)
    data, body = read(path)
    try:
        assessment = assess(body)
        is_new = data.get("status") == "draft"
        if data.get("status") == "active":
            refuse_changes(path, assessment, result)
    except AssessmentError as error:
        raise EvaluationError(f"{path.name}: {error}") from error
    replaced = valid_assessments(aims_dir, str(data.get("ai_system"))) if is_new else []

    values = {
        "rating": assessment.rating,
        "result": result,
        "risks": f"[{', '.join(assessment.risks)}]",
    }
    cells = (today, assessment.rating, assessment.severe, result, conclusion)
    changed = {path: add_row(reviewed_text(path, path.name, values), cells, path.name)}
    changed |= {p: reviewed_text(p, p.name, {"status": "withdrawn"}) for p in replaced}
    originals = {p: p.read_text(encoding="utf-8") for p in changed}
    try:
        for file, text in changed.items():
            file.write_text(text, encoding="utf-8", newline="\n")
        dates = record_review(aims_dir, [path], today, today, next_review, evaluation=True)
        source = path.relative_to(aims_dir).as_posix()
        if errors := [e for e in check_entries(aims_dir) if e.startswith(f"{source}: ")]:
            raise EvaluationError("\n".join(errors))
    except Exception:
        for file, text in originals.items():
            file.write_text(text, encoding="utf-8", newline="\n")
        raise

    return [
        f"{assessment_id}: rating {assessment.rating}, {result}, "
        f"next assessment: {next(iter(dates.values()))}",
        *(f"Withdrawn, because it is replaced: {file.name}" for file in replaced),
        f"Approval needed by: {', '.join(data['approvers'])}"
        if is_new
        else "No approval needed: the rating and the result have not changed.",
    ]


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="python3 scripts/impacts.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    commands = result.add_subparsers(dest="command", required=True, metavar="COMMAND")
    command = commands.add_parser("evaluate", help="record the evaluation of an assessment")
    command.add_argument("id", metavar="ID", help="e.g. IMP-0001")
    command.add_argument("--result", required=True, choices=RESULTS, help="result")
    command.add_argument("--conclusion", required=True, help="reason and what follows, one line")
    command.add_argument("--next-review", help="next assessment, if earlier than calculated")
    return result


def main(
    argv: list[str] | None = None, aims_dir: Path = AIMS_DIR, today: date | None = None
) -> int:
    for stream in (sys.stdout, sys.stderr):
        # Windows consoles may use another encoding; tests replace the streams.
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parser().parse_args(argv)
    try:
        chosen = to_date(args.next_review) if args.next_review else None
        lines = evaluate(
            aims_dir, args.id, args.result, args.conclusion, today or date.today(), chosen
        )
    except (EvaluationError, ReviewError, ReportError, FrontMatterError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
