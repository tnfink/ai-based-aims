#!/usr/bin/env python3
"""Creates the generated reports of the AIMS (e.g. reports/reviews.md).

Usage (from any directory of the AIMS repository):

    python3 scripts/reports.py            Create or update all reports
    python3 scripts/reports.py --check    Write nothing; exit with 1 if a report is outdated
    python3 scripts/reports.py --help     List all reports and explain the exit codes

All reports are created by this one script: the list REPORTS names each report with its
output file, title, description, input files and the function that builds it. Every run builds
all reports, but writes a report file only if its content changed. The pre-commit hook in
.githooks/ runs this script and adds the reports to every commit.

To add a report, write a build function that returns the content of the report and add an
entry with its title and description to REPORTS; the output and the help text then contain it,
too. Directories without AIMS documents (the generated reports, the issues, the
development files, the setup files and the templates) are listed in EXCLUDED_DIRS and are never
inputs of a report.
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import posixpath
import re
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from controls import EXCLUDED, INCLUDED, MAP, STATEMENT, UNDECIDED, controls
from frontmatter import FrontMatterError, Value, parse
from impact_criteria import NOT_ACCEPTABLE
from issues import issue_files
from risk_criteria import score

AIMS_DIR = Path(__file__).resolve().parent.parent
# Directories (relative to the AIMS) whose files are never inputs of a report: the generated
# reports, the issues, the setup files, the templates and the development material, which contain
# no AIMS documents.
EXCLUDED_DIRS = ("aims-development", "issues", "reports", "setup", "templates")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
COMMAND = "python3 scripts/reports.py"
EXIT_CODES = """\
exit codes:
  0  all reports are up to date, or were updated
  1  only with --check: at least one report is outdated
  2  an error in a document or a wrong option; no report was written"""


class ReportError(Exception):
    """An error in the documents that prevents creating a report."""


@dataclass(frozen=True)
class Document:
    """An AIMS document: its path relative to the AIMS, its front matter and its body."""

    path: str
    meta: dict[str, Value]
    body: str = ""


@dataclass(frozen=True)
class Report:
    """A generated report: OUTPUT is built by BUILD from the documents matching INPUTS.

    TITLE is the title in the report and in the messages to the user; DESCRIPTION is one sentence
    on the content for the help text. WITH_ISSUES adds the issues to the documents.
    """

    output: str
    title: str
    description: str
    inputs: str
    build: Callable[[Report, list[Document]], str]
    with_issues: bool = False


def input_files(aims_dir: Path, pattern: str) -> list[str]:
    """Return the files of AIMS_DIR matching PATTERN, as sorted paths relative to it.

    Hidden directories (e.g. .git, .claude) and EXCLUDED_DIRS are skipped; symbolic links to
    directories are not followed.
    """
    files = []
    for root, dirs, names in os.walk(aims_dir):
        relative_root = Path(root).relative_to(aims_dir)
        dirs[:] = [
            name
            for name in dirs
            if not name.startswith(".") and (relative_root / name).as_posix() not in EXCLUDED_DIRS
        ]
        for name in names:
            path = (relative_root / name).as_posix()
            if fnmatch.fnmatch(path, pattern) or fnmatch.fnmatch(path, pattern.removeprefix("**/")):
                files.append(path)
    return sorted(files)


def read_documents(aims_dir: Path, pattern: str) -> list[Document]:
    """Return the documents matching PATTERN that start with a front matter."""
    documents = []
    for path in input_files(aims_dir, pattern):
        text = (aims_dir / path).read_text(encoding="utf-8")
        if not text.startswith("---"):
            continue
        try:
            meta, body = parse(text, path)
        except FrontMatterError as error:
            raise ReportError(str(error)) from error
        documents.append(Document(path, meta, body))
    return documents


def cell(value: Value | None) -> str:
    """Return VALUE as the content of a Markdown table cell."""
    if isinstance(value, list):
        value = ", ".join(value)
    return (value or "").replace("|", "\\|")


def target(output: str, document: Document) -> str:
    """Return the relative path from the report OUTPUT to DOCUMENT."""
    return os.path.relpath(document.path, Path(output).parent.as_posix()).replace(os.sep, "/")


def link(output: str, document: Document) -> str:
    """Return a link from the report OUTPUT to DOCUMENT with its title and ID."""
    title = cell(document.meta.get("title")) or document.path
    return f"[{title}]({target(output, document)}) ({cell(document.meta.get('id'))})"


def header(report_id: str, title: str, iso: str) -> list[str]:
    """Return the first lines of a report: front matter, title and the note on its origin."""
    return [
        "---",
        f"id: {report_id}",
        "type: report",
        f"title: {title}",
        f"iso: [{iso}]",
        "owner: AI Officer",
        "status: active",
        "approval: no",
        "reviewed:",
        "next_review:",
        "---",
        f"# {title}",
        "",
        "> Generated by `scripts/reports.py` from the front matter of the AIMS documents; do not",
        "> edit this file by hand. It is updated with every commit (see `AGENTS.md`).",
        "",
    ]


def build_reviews(report: Report, documents: list[Document]) -> str:
    """Build the report of all documents that need a review, sorted by the next review."""
    due = []
    for document in documents:
        meta = document.meta
        if "next_review" not in meta or meta.get("status") == "withdrawn":
            continue
        for key in ("next_review", "reviewed"):
            value = meta.get(key, "")
            if value and (not isinstance(value, str) or not DATE.match(value)):
                raise ReportError(f"{document.path}: '{key}' is not a date (YYYY-MM-DD): {value}")
        due.append(document)
    # Documents without a next review (first review due) first, then by date, then by path.
    due.sort(key=lambda d: (d.meta["next_review"] != "", d.meta["next_review"], d.path))

    lines = [
        *header("REP-0001", report.title, "7.5"),
        "All documents of the AIMS that need a review, sorted by the date of their next review,",
        "earliest first. Documents without a date are due for their first review and come",
        "first. Withdrawn documents are not listed. Compare the dates with today's date to see",
        "which reviews are due.",
        "",
        "| Next review | Document | Owner | Last review |",
        "|-------------|----------|-------|-------------|",
    ]
    for document in due:
        meta = document.meta
        next_review = cell(meta["next_review"]) or "first review due"
        lines.append(
            f"| {next_review} | {link(report.output, document)} | {cell(meta.get('owner'))} "
            f"| {cell(meta.get('reviewed'))} |"
        )
    if not due:
        lines.append("| | No document needs a review. | | |")
    return "\n".join(lines) + "\n"


def build_ai_systems(report: Report, documents: list[Document]) -> str:
    """Build the overview of all AI systems of the register, sorted by their ID."""
    lines = [
        *header("REP-0002", report.title, "4.1, A.4.2"),
        "All AI systems that the organization plans, develops, provides or uses, or has used, from",
        "the register `registers/ai-systems/`. Withdrawn entries are not listed. The roles are",
        "those of the organization itself for the AI system; they are described in the",
        "[role catalog](../policy/roles.md).",
        "",
        "| ID | Name | Purpose | Roles of the organization | Life cycle state | Responsible |",
        "|----|------|---------|---------------------------|------------------|-------------|",
    ]
    keys = ("title", "purpose", "organization_roles", "life_cycle_state", "responsible")
    # The pattern also matches the other records in the directories of the AI systems.
    listed = [
        document
        for document in documents
        if document.meta.get("type") == "ai-system" and document.meta.get("status") != "withdrawn"
    ]
    for document in listed:
        cells = [f"[{cell(document.meta.get('id'))}]({target(report.output, document)})"]
        cells += [cell(document.meta.get(key)) for key in keys]
        lines.append(f"| {' | '.join(cells)} |")
    if not listed:
        lines.append("| | No AI system is registered. | | | | |")
    return "\n".join(lines) + "\n"


def build_exceptions(report: Report, documents: list[Document]) -> str:
    """Build the overview of all exceptions, also the withdrawn ones, the latest end first."""
    lines = [
        *header("REP-0003", report.title, "A.2.2"),
        "All exceptions from the AI policy and the other rules of the AIMS, from the register",
        "`registers/exceptions/`, the latest end first. An exception applies from its start to its",
        "end, both days included, and only if its status is `active`. After its end, it is set to",
        "`withdrawn` and stays here as evidence. Compare the dates with today's date to see which",
        "exceptions apply.",
        "",
        "| ID | Exception | Rule | Applies to | AI systems | Start | End | Responsible | Status |",
        "|----|-----------|------|------------|------------|-------|-----|-------------|--------|",
    ]
    keys = ("title", "rule", "applies_to", "ai_systems", "start", "end", "responsible", "status")
    # The sorting is stable: exceptions with the same end stay sorted by path.
    for document in sorted(documents, key=lambda d: cell(d.meta.get("end")), reverse=True):
        cells = [f"[{cell(document.meta.get('id'))}]({target(report.output, document)})"]
        cells += [cell(document.meta.get(key)) for key in keys]
        lines.append(f"| {' | '.join(cells)} |")
    if not documents:
        lines.append("| | No exception is registered. | | | | | | | |")
    return "\n".join(lines) + "\n"


def build_objectives(report: Report, documents: list[Document]) -> str:
    """Build the overview of all AI objectives: the open ones first, then by their due date."""
    lines = [
        *header("REP-0004", report.title, "6.2, A.6.1.2, A.9.3"),
        "All AI objectives of the organization, from the register `registers/objectives/`, the",
        "open ones first and then by their due date. An objective is in force only if its status",
        "is `active`. Objectives that are achieved, not achieved or dropped are `withdrawn` and",
        "stay here as evidence. Compare the due dates with today's date to see which are overdue.",
        "",
        "| ID | Objective | Goal or principle | Area | AI systems | Due | Responsible | Progress "
        "| Status |",
        "|----|-----------|-------------------|------|------------|-----|-------------|----------"
        "|--------|",
    ]
    keys = ("title", "goal", "area", "ai_systems", "due", "responsible", "progress", "status")
    # The sorting is stable: objectives with the same due date stay sorted by path.
    for document in sorted(
        documents, key=lambda d: (d.meta.get("progress") != "open", cell(d.meta.get("due")))
    ):
        cells = [f"[{cell(document.meta.get('id'))}]({target(report.output, document)})"]
        cells += [cell(document.meta.get(key)) for key in keys]
        lines.append(f"| {' | '.join(cells)} |")
    if not documents:
        lines.append("| | No AI objective is registered. | | | | | | | |")
    return "\n".join(lines) + "\n"


def read_issues(aims_dir: Path) -> list[Document]:
    """Return the issues; they are no documents and therefore excluded from read_documents."""
    issues = []
    for path in issue_files(aims_dir):
        source = path.relative_to(aims_dir).as_posix()
        try:
            meta, _ = parse(path.read_text(encoding="utf-8"), source)
        except FrontMatterError as error:
            raise ReportError(str(error)) from error
        issues.append(Document(source, meta))
    return issues


def build_risks(report: Report, documents: list[Document]) -> str:
    """Build the overview of all risks, the highest class first and the withdrawn ones last."""
    lines = [
        *header("REP-0005", report.title, "6.1.2, 6.1.3, 8.2, 8.3"),
        "All risks of the AI systems and of the AIMS itself, from the register `registers/risks/`,",
        "the highest class first and the withdrawn ones last. The classes are defined in the",
        "process [AI risk management](../processes/ai-risk-management/ai-risk-management.md). The",
        "open activities are the issues of the risk in `issues/` that are not finished, with their",
        "due date.",
        "",
        "| ID | Risk | Concerns | Class | Probability | Damage | Handling | Risk owner "
        "| Open activities | Next evaluation | Status |",
        "|----|------|----------|-------|-------------|--------|----------|------------"
        "|-----------------|-----------------|--------|",
    ]
    open_issues = {
        str(d.meta.get("id")): f"{d.meta.get('id')}" + (f" (due {due})" if due else "")
        for d in documents
        if d.meta.get("type") == "issue" and d.meta.get("state") not in ("done", "aborted")
        for due in [cell(d.meta.get("due"))]
    }
    risks = [document for document in documents if document.meta.get("type") == "risk"]

    def order(document: Document) -> tuple[bool, int]:
        meta = document.meta
        number = score(meta.get("probability"), meta.get("damage"))
        return meta.get("status") == "withdrawn", -number

    # The sorting is stable: risks with the same numbers stay sorted by path.
    for document in sorted(risks, key=order):
        meta = document.meta
        activities = meta.get("activities") or []
        concerns = meta.get("ai_systems") or meta.get("concerns")
        cells = [
            f"[{cell(meta.get('id'))}]({target(report.output, document)})",
            cell(meta.get("title")),
            cell(concerns),
            *(cell(meta.get(k)) for k in ("risk_class", "probability", "damage", "handling")),
            cell(meta.get("responsible")),
            ", ".join(open_issues[a] for a in activities if a in open_issues),
            cell(meta.get("next_review")),
            cell(meta.get("status")),
        ]
        lines.append(f"| {' | '.join(cells)} |")
    if not risks:
        lines.append("| | No risk is registered. | | | | | | | | | |")
    return "\n".join(lines) + "\n"


def build_impact_assessments(report: Report, documents: list[Document]) -> str:
    """Build the overview of the AI systems with their valid impact assessment."""
    lines = [
        *header("REP-0006", report.title, "6.1.4, 8.4, A.5.2, A.5.3, A.5.4, A.5.5"),
        "All AI systems that are not retired, with their valid impact assessment: first those that",
        "are not acceptable, then those without a valid assessment. The rating is the highest",
        "damage of a negative consequence, from 1 (low) to 3 (high). The process",
        "[AI impact assessment](../processes/ai-impact-assessment/ai-impact-assessment.md) defines",
        "the rules.",
        "",
        "| AI system | Name | Life cycle state | Assessment | Rating | Result | Risks "
        "| AI system owner | Next assessment |",
        "|-----------|------|------------------|------------|--------|--------|-------"
        "|-----------------|-----------------|",
    ]
    valid = {
        document.meta.get("ai_system"): document
        for document in documents
        if document.meta.get("type") == "impact-assessment"
        and document.meta.get("status") == "active"
    }
    systems = [
        document
        for document in documents
        if document.meta.get("type") == "ai-system"
        and document.meta.get("status") != "withdrawn"
        and document.meta.get("life_cycle_state") != "retired"
    ]

    def order(system: Document) -> int:
        assessment = valid.get(system.meta.get("id"))
        if not assessment:
            return 1
        return 0 if assessment.meta.get("result") == NOT_ACCEPTABLE else 2

    # The sorting is stable: AI systems with the same order stay sorted by path.
    for system in sorted(systems, key=order):
        assessment = valid.get(system.meta.get("id"))
        meta = assessment.meta if assessment else {}
        cells = [
            f"[{cell(system.meta.get('id'))}]({target(report.output, system)})",
            cell(system.meta.get("title")),
            cell(system.meta.get("life_cycle_state")),
            f"[{cell(meta.get('id'))}]({target(report.output, assessment)})"
            if assessment
            else "**no valid assessment**",
            *(cell(meta.get(key)) for key in ("rating", "result", "risks")),
            cell(system.meta.get("responsible")),
            cell(meta.get("next_review")),
        ]
        lines.append(f"| {' | '.join(cells)} |")
    if not systems:
        lines.append("| | No AI system is registered. | | | | | | | |")
    return "\n".join(lines) + "\n"


def moved_links(text: str, source: str, output: str) -> str:
    """Return TEXT of the file SOURCE with its relative links adapted to the report OUTPUT."""

    def moved(match: re.Match[str]) -> str:
        path, hash_sign, anchor = match[1].partition("#")
        if "://" in match[1] or match[1].startswith("mailto:"):
            return match[0]
        path = posixpath.join(posixpath.dirname(source), path) if path else source
        relative = posixpath.relpath(path, posixpath.dirname(output))
        return f"]({relative}{'/' if path.endswith('/') else ''}{hash_sign}{anchor})"

    return re.sub(r"\]\(([^)\s]+)\)", moved, text)


def build_statement(report: Report, documents: list[Document]) -> str:
    """Build the statement of applicability from the decisions, the map and the risks."""
    files = {document.path: document for document in documents}
    statement, requirements = files.get(STATEMENT), files.get(MAP)
    rows = controls(statement.body) if statement else []
    implementation = {row.id: row for row in controls(requirements.body)} if requirements else {}
    risks: dict[str, list[str]] = {}
    for document in documents:
        if document.meta.get("type") == "risk" and document.meta.get("status") != "withdrawn":
            for control in document.meta.get("controls") or []:
                link_to_risk = f"[{document.meta.get('id')}]({target(report.output, document)})"
                risks.setdefault(control, []).append(link_to_risk)
    numbers = [f"{sum(r.first == d for r in rows)} {d}" for d in (INCLUDED, EXCLUDED, UNDECIDED)]
    lines = [
        *header("REP-0007", report.title, "6.1.3"),
        "All controls of Annex A of ISO/IEC 42001 and the additional controls of the organization.",
        "The decisions and reasons come from the",
        "[statement of applicability](../policy/statement-of-applicability.md), the status and the",
        "implementation from the [requirements map](../iso42001-map.md), and the risks from the",
        "register `registers/risks/`, without the withdrawn ones. An excluded control has no",
        "status, because it need not be implemented.",
        "",
        f"Status of the statement: **{cell(statement.meta.get('status')) if statement else '-'}**; "
        f"controls: {', '.join(numbers)}.",
        "",
        "| Control | Decision | Reason | Status | Implementation | Risks |",
        "|---------|----------|--------|--------|----------------|-------|",
    ]
    for row in rows:
        mapped = implementation.get(row.id)
        cells = [
            f"{row.id} {row.topic}",
            row.first,
            moved_links(row.second, STATEMENT, report.output),
            mapped.first if mapped and row.first != EXCLUDED else "",
            moved_links(mapped.second, MAP, report.output) if mapped else "",
            ", ".join(risks.get(row.id, [])),
        ]
        lines.append(f"| {' | '.join(cells)} |")
    if not rows:
        lines.append("| There is no statement of applicability. | | | | | |")
    return "\n".join(lines) + "\n"


REPORTS = [
    Report(
        output="reports/reviews.md",
        title="Documents due for review",
        description="All documents that need a review, sorted by the date of their next review.",
        inputs="**/*.md",
        build=build_reviews,
    ),
    Report(
        output="reports/ai-systems.md",
        title="AI systems",
        description="All AI systems of the register with their purpose and life cycle state.",
        inputs="registers/ai-systems/*.md",
        build=build_ai_systems,
    ),
    Report(
        output="reports/exceptions.md",
        title="Exceptions",
        description="All exceptions from the rules of the AIMS, also the withdrawn ones.",
        inputs="registers/exceptions/*.md",
        build=build_exceptions,
    ),
    Report(
        output="reports/objectives.md",
        title="AI objectives",
        description="All AI objectives with their due date and progress, the open ones first.",
        inputs="registers/objectives/*.md",
        build=build_objectives,
    ),
    Report(
        output="reports/risks.md",
        title="AI risks",
        description="All risks with their class, handling and activities, highest class first.",
        inputs="registers/risks/*.md",
        build=build_risks,
        with_issues=True,
    ),
    Report(
        output="reports/impact-assessments.md",
        title="AI impact assessments",
        description="All AI systems that are not retired with their valid impact assessment.",
        inputs="registers/ai-systems/*.md",
        build=build_impact_assessments,
    ),
    Report(
        output="reports/statement-of-applicability.md",
        title="Statement of applicability",
        description="All controls with decision, reason, status, implementation and risks.",
        inputs="**/*.md",
        build=build_statement,
    ),
]


def outdated_reports(aims_dir: Path) -> dict[str, str]:
    """Return the new content of every report whose file is missing or differs."""
    outdated = {}
    for report in REPORTS:
        documents = read_documents(aims_dir, report.inputs)
        if report.with_issues:
            documents += read_issues(aims_dir)
        content = report.build(report, documents)
        path = aims_dir / report.output
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            outdated[report.output] = content
    return outdated


def help_epilog() -> str:
    """Return the end of the help text: all reports and the exit codes."""
    lines = ["reports:"]
    for report in REPORTS:
        lines += [f"  {report.output}", f"      {report.description}"]
    return "\n".join([*lines, "", EXIT_CODES])


def print_results(outdated: dict[str, str], check: bool) -> None:
    """Print the result of every report and a summary; outdated ones to the standard error."""
    changed, same = ("outdated", "up to date") if check else ("updated", "unchanged")
    for report in REPORTS:
        is_changed = report.output in outdated
        print(
            f"{changed if is_changed else same}: {report.output} ({report.title})",
            file=sys.stderr if check and is_changed else sys.stdout,
            flush=True,
        )
    count = len(outdated)
    print(
        f"{len(REPORTS)} reports: {count} {changed}, {len(REPORTS) - count} {same}",
        flush=True,
    )
    if check and outdated:
        print(f"To update them, run: {COMMAND}", file=sys.stderr)


def main(argv: list[str] | None = None, aims_dir: Path = AIMS_DIR) -> int:
    for stream in (sys.stdout, sys.stderr):
        # Windows consoles may use another encoding; tests replace the streams.
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        prog=COMMAND,
        description="Create or update all generated reports of the AIMS from the front matter of\n"
        "its documents. A report is written only if its content has changed.",
        epilog=help_epilog(),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--check", action="store_true", help="write nothing; exit with 1 if a report is outdated"
    )
    args = parser.parse_args(argv)
    try:
        outdated = outdated_reports(aims_dir)
    except ReportError as error:
        print(f"error: {error}\nNo report was written.", file=sys.stderr)
        return 2
    if not args.check:
        for output, content in outdated.items():
            path = aims_dir / output
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print_results(outdated, args.check)
    return 1 if args.check and outdated else 0


if __name__ == "__main__":
    sys.exit(main())
