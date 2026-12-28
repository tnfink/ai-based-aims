#!/usr/bin/env python3
"""Checks the syntax of all Mermaid diagrams in the Markdown files of the repository (QA-16).

Usage (from any directory of the repository):

    python3 aims-development/scripts/check_diagrams.py

Checks every fenced `mermaid` block in the Markdown files that Git tracks or would add. A block
that is shown as an example inside another code block is not checked. For every diagram with an
error, it prints the file, the line where the block starts and the message of Mermaid. The line
named in this message can be wrong, e.g. if a bracket is not closed.

The diagrams are drawn with mermaidx (aims-development/doc/developerInfrastructure.md), which has
no command that only checks; the pictures are discarded.

Exit codes: 0 all diagrams are correct, 1 a diagram has an error, 2 the check is not possible,
e.g. because mermaidx is missing.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
MERMAIDX = ("mermaidx",)
# mermaidx ends with a traceback; its last part starts with this text.
ERROR_START = "Mermaid rendering failed: "
TIMEOUT = 120  # seconds per diagram
PARALLEL = 4
FENCE = re.compile(r"^(?P<indent>\s*)(?P<fence>`{3,}|~{3,})(?P<info>.*)$")


class CheckError(Exception):
    """The diagrams cannot be checked."""


@dataclass(frozen=True)
class Diagram:
    """A Mermaid diagram: its file, the line where its block starts and its source."""

    path: str
    line: int
    source: str


def diagrams_in(path: str, text: str) -> list[Diagram]:
    """Return the diagrams in TEXT, the content of the Markdown file PATH."""
    found = []
    opening = None  # the opening fence of the current code block
    start, source = 0, []
    for number, line in enumerate(text.splitlines(), start=1):
        match = FENCE.match(line)
        if opening is None:
            # The info text after backticks contains no backticks; otherwise it is inline code.
            if match and not (match["fence"][0] == "`" and "`" in match["info"]):
                opening, start, source = match, number, []
        elif (
            match
            and match["fence"].startswith(opening["fence"])  # same character, at least as long
            and not match["info"].strip()
        ):
            if is_mermaid(opening):
                found.append(Diagram(path, start, "\n".join(source) + "\n"))
            opening = None
        else:
            source.append(line.removeprefix(opening["indent"]))
    if opening is not None and is_mermaid(opening):  # a block that is not closed ends with the file
        found.append(Diagram(path, start, "\n".join(source) + "\n"))
    return found


def is_mermaid(opening: re.Match[str]) -> bool:
    return opening["info"].split()[:1] == ["mermaid"]


def markdown_files(repo_dir: Path) -> list[str]:
    """Return the Markdown files that Git tracks or would add, sorted, relative to REPO_DIR."""
    command = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    try:
        # S603: a fixed command without a shell.
        result = subprocess.run(  # noqa: S603
            [*command, "--", "*.md"], cwd=repo_dir, capture_output=True, encoding="utf-8"
        )
    except OSError as error:
        raise CheckError(f"Git cannot be started: {error}") from error
    if result.returncode != 0:
        raise CheckError(f"Git cannot list the files: {result.stderr.strip()}")
    names = {name for name in result.stdout.split("\0") if name}
    # Git also lists deleted files; symbolic links lead to files that are listed themselves.
    return sorted(n for n in names if (repo_dir / n).is_file() and not (repo_dir / n).is_symlink())


def error_of(diagram: Diagram, command: Sequence[str]) -> str | None:
    """Draw DIAGRAM with COMMAND and return the error message, or None if it is correct."""
    try:
        # S603: a fixed command without a shell; the diagram is its standard input.
        result = subprocess.run(  # noqa: S603
            [*command, "-i", "-", "-f", "svg"],
            input=diagram.source.encode("utf-8"),
            capture_output=True,
            timeout=TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        return f"mermaidx did not finish within {TIMEOUT} seconds"
    except OSError as error:
        raise CheckError(f"mermaidx cannot be started: {error}") from error
    if result.returncode == 0:
        return None
    output = result.stderr.decode("utf-8", errors="replace").replace("\r\n", "\n").strip()
    _, found, message = output.rpartition(ERROR_START)
    # Without the known text, e.g. in a later version, the complete output is better than nothing.
    return message if found else output or f"mermaidx failed with exit code {result.returncode}"


def main(repo_dir: Path = REPO_DIR, command: Sequence[str] = MERMAIDX) -> int:
    for stream in (sys.stdout, sys.stderr):
        # Windows consoles may use another encoding; tests replace the streams.
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        diagrams = [
            diagram
            for name in markdown_files(repo_dir)
            for diagram in diagrams_in(name, (repo_dir / name).read_text(encoding="utf-8"))
        ]
        if diagrams and shutil.which(command[0]) is None:
            raise CheckError(
                "mermaidx is missing. Install it, e.g. with `pipx install mermaidx==<version>`;\n"
                "the version is in aims-development/doc/developerInfrastructure.md."
            )
        with ThreadPoolExecutor(PARALLEL) as pool:
            errors = list(pool.map(lambda diagram: error_of(diagram, command), diagrams))
    except CheckError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    for diagram, message in zip(diagrams, errors, strict=True):
        if message is not None:
            text = message.replace("\n", "\n    ")
            print(f"{diagram.path}:{diagram.line}: error in the diagram:\n    {text}")
    failed = sum(message is not None for message in errors)
    print(f"{len(diagrams)} diagrams checked, {failed} with errors.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
