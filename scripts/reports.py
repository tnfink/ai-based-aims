#!/usr/bin/env python3
"""Creates the generated reports of the AIMS (e.g. reports/reviews.md).

Usage (from any directory of the AIMS repository):

    python3 scripts/reports.py            Create or update all reports
    python3 scripts/reports.py --check    Write nothing; exit with 1 if a report is outdated

All reports are created by this one script: the list REPORTS names each report with its
output file, its input files and the function that builds it. Every run builds all reports,
but writes a report file only if its content changed. The pre-commit hook in .githooks/ runs
this script and adds the reports to every commit.

To add a report, write a build function that returns the content of the report and add an
entry to REPORTS. Directories without AIMS documents (the generated reports and the
development material: tasks, documentation, setup files, tests) are listed in EXCLUDED_DIRS
and are never inputs of a report.
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import re
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from frontmatter import FrontMatterError, Value, parse

AIMS_DIR = Path(__file__).resolve().parent.parent
# Directories (relative to the AIMS) whose files are never inputs of a report: the generated
# reports, the setup files and the development material, which contain no AIMS documents.
EXCLUDED_DIRS = ("aitasks", "doc", "reports", "setup", "tests")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ReportError(Exception):
    """An error in the documents that prevents creating a report."""


@dataclass(frozen=True)
class Document:
    """An AIMS document: its path relative to the AIMS and its front matter."""

    path: str
    meta: dict[str, Value]


@dataclass(frozen=True)
class Report:
    """A generated report: OUTPUT is built by BUILD from the documents matching INPUTS."""

    output: str
    inputs: str
    build: Callable[[str, list[Document]], str]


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
            meta, _ = parse(text, path)
        except FrontMatterError as error:
            raise ReportError(str(error)) from error
        documents.append(Document(path, meta))
    return documents


def cell(value: Value | None) -> str:
    """Return VALUE as the content of a Markdown table cell."""
    if isinstance(value, list):
        value = ", ".join(value)
    return (value or "").replace("|", "\\|")


def link(output: str, document: Document) -> str:
    """Return a link from the report OUTPUT to DOCUMENT with its title and ID."""
    target = os.path.relpath(document.path, Path(output).parent.as_posix()).replace(os.sep, "/")
    title = cell(document.meta.get("title")) or document.path
    return f"[{title}]({target}) ({cell(document.meta.get('id'))})"


def build_reviews(output: str, documents: list[Document]) -> str:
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
        "---",
        "id: REP-0001",
        "type: report",
        "title: Documents due for review",
        "iso: [7.5]",
        "owner: AI Officer",
        "status: active",
        "approval: no",
        "reviewed:",
        "next_review:",
        "---",
        "# Documents due for review",
        "",
        "> Generated by `scripts/reports.py` from the front matter of the AIMS documents; do not",
        "> edit this file by hand. It is updated with every commit (see `AGENTS.md`).",
        "",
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
            f"| {next_review} | {link(output, document)} | {cell(meta.get('owner'))} "
            f"| {cell(meta.get('reviewed'))} |"
        )
    if not due:
        lines.append("| | No document needs a review. | | |")
    return "\n".join(lines) + "\n"


REPORTS = [
    Report(output="reports/reviews.md", inputs="**/*.md", build=build_reviews),
]


def outdated_reports(aims_dir: Path) -> dict[str, str]:
    """Return the new content of every report whose file is missing or differs."""
    outdated = {}
    for report in REPORTS:
        content = report.build(report.output, read_documents(aims_dir, report.inputs))
        path = aims_dir / report.output
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            outdated[report.output] = content
    return outdated


def main(argv: list[str] | None = None, aims_dir: Path = AIMS_DIR) -> int:
    parser = argparse.ArgumentParser(
        prog="python3 scripts/reports.py", description="Create the generated reports of the AIMS."
    )
    parser.add_argument(
        "--check", action="store_true", help="write nothing; exit with 1 if a report is outdated"
    )
    args = parser.parse_args(argv)
    try:
        outdated = outdated_reports(aims_dir)
    except ReportError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.check:
        for output in outdated:
            print(f"outdated: {output}", file=sys.stderr)
        return 1 if outdated else 0
    for output, content in outdated.items():
        path = aims_dir / output
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"updated: {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
