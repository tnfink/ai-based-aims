#!/usr/bin/env python3
"""Creates, lists and checks the issues of the AIMS, one file per issue in issues/.

Usage (from any directory of the AIMS repository):

    python3 scripts/issues.py list [STATE]     List all issues, or only those with this state
    python3 scripts/issues.py new TITLE --body FILE [--responsible FUNCTION] [--link URL]
        [--deps IDS] [--due YYYY-MM-DD]        Create an issue with the next free ID
    python3 scripts/issues.py status ID STATE [COMMENT]
                                               Change the state and record it in the History
    python3 scripts/issues.py check            Check all issues; exit with 1 if one has errors

STATE is one of: open, in-work, waiting, done, aborted. COMMENT is the reason; it is required for
waiting and aborted. FILE (or - for the standard input) contains the sections "## Description" and
"## Acceptance criteria" with at least one "- [ ] ..."; the script adds everything else.

Example:

    python3 scripts/issues.py new "Applicants are not told about the use of AI" \\
        --responsible "Head of Human Resources" --body issue.md
    python3 scripts/issues.py status ISSUE-0001 waiting "Waiting for the works council"
    python3 scripts/issues.py list waiting

An issue is about the operation of the AIMS. Changes of the AIMS itself are development tasks in
aims-development/aitasks/. Do not write confidential information or names of persons into an
issue: the Git history keeps them permanently. If the input is invalid, nothing is changed.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path

from file_names import slug
from frontmatter import Value, parse, read

AIMS_DIR = Path(__file__).resolve().parent.parent
DIRECTORY = "issues"
STATES = ("open", "in-work", "waiting", "done", "aborted")
STATES_WITH_REASON = ("waiting", "aborted")
# The keys every issue has; the key `due` is optional.
KEYS = ("id", "type", "title", "state", "responsible", "link", "dependencies")
SECTIONS = ("Description", "Acceptance criteria", "History")
FILE_NAME = re.compile(r"(ISSUE-\d{4,})(-[a-z0-9-]+)?\.md")
ISSUE_ID = re.compile(r"(?:ISSUE-)?(\d+)")
FENCE = re.compile(r"\s*(```|~~~)")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
CRITERION = re.compile(r"- \[ \] *\S")
ISSUE = """\
---
id: {id}
type: issue
title: {title}
state: open
responsible: {responsible}
link: {link}
dependencies: [{dependencies}]
due: {due}
---
# {id}: {title}

{body}

## History

| Timestamp             | State | Comment       |
|-----------------------|-------|---------------|
| {timestamp} | open  | Issue created |
"""


class IssueError(Exception):
    """The command cannot be carried out; nothing was changed."""


def issue_files(aims_dir: Path) -> list[Path]:
    """Return the files of all issues, sorted by name."""
    return sorted((aims_dir / DIRECTORY).glob("*.md"))


def file_id(path: Path) -> str:
    """Return the ID in the name of the issue file PATH, or an empty string."""
    match = FILE_NAME.fullmatch(path.name)
    return match.group(1) if match else ""


def find_issue(aims_dir: Path, text: str) -> tuple[str, Path]:
    """Return the ID and the file of the issue TEXT, e.g. ISSUE-0003 or 3."""
    match = ISSUE_ID.fullmatch(text)
    if not match:
        raise IssueError(f"invalid issue ID '{text}' (expected e.g. ISSUE-0003)")
    issue_id = f"ISSUE-{int(match.group(1)):04d}"
    files = [path for path in issue_files(aims_dir) if file_id(path) == issue_id]
    if not files:
        raise IssueError(f"issue {issue_id} not found in {DIRECTORY}/")
    if len(files) > 1:
        raise IssueError(f"the ID {issue_id} is used by: {', '.join(p.name for p in files)}")
    return issue_id, files[0]


def next_id(aims_dir: Path) -> str:
    """Return the highest existing ID plus one."""
    numbers = (
        int(name.removeprefix("ISSUE-")) for p in issue_files(aims_dir) if (name := file_id(p))
    )
    return f"ISSUE-{max(numbers, default=0) + 1:04d}"


def one_line(name: str, value: str) -> str:
    """Return VALUE without surrounding spaces; it must not contain line breaks."""
    value = value.strip()
    if len(value.splitlines()) > 1:
        raise IssueError(f"{name} must not contain line breaks")
    return value


def is_date(value: Value) -> bool:
    """Return whether VALUE is a date of the form YYYY-MM-DD."""
    try:
        return bool(isinstance(value, str) and DATE.fullmatch(value) and date.fromisoformat(value))
    except ValueError:
        return False


def headings(lines: list[str]) -> list[tuple[int, str]]:
    """Return the line index and the text of every "## " heading outside of code blocks."""
    found, fence = [], ""
    for index, line in enumerate(lines):
        if match := FENCE.match(line):
            if not fence:
                fence = match.group(1)
            elif fence == match.group(1):
                fence = ""
        elif not fence and line.startswith("## "):
            found.append((index, line[3:].strip()))
    if fence:
        raise IssueError("a code block is not closed")
    return found


def check_body(body: str) -> None:
    """Raise an IssueError if BODY cannot be the sections of a new issue."""
    lines = body.splitlines()
    found = headings(lines)
    names = [name for _, name in found]
    if "".join(lines[: found[0][0]] if found else lines).strip():
        raise IssueError('the body contains text before the first section ("## ...")')
    if "History" in names:
        raise IssueError('the section "History" is added by the script')
    for name in SECTIONS[:2]:
        if name not in names:
            raise IssueError(f'the section "## {name}" is missing')
    ends = [index for index, _ in found[1:]] + [len(lines)]
    for (start, name), end in zip(found, ends, strict=True):
        content = lines[start + 1 : end]
        if names.count(name) > 1:
            raise IssueError(f'the section "{name}" exists more than once')
        if not "".join(content).strip():
            raise IssueError(f'the section "{name}" is empty')
        if name == "Acceptance criteria" and not any(map(CRITERION.match, content)):
            raise IssueError('there is no acceptance criterion ("- [ ] ...")')


def timestamp() -> str:
    """Return the current local time, e.g. 2026-12-28T12:37+0100."""
    return datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M%z")


def new_issue(
    aims_dir: Path, title: str, body: str, responsible: str, link: str, deps: str, due: str = ""
) -> Path:
    """Create an issue and return its path."""
    values: dict[str, Value] = {
        "title": one_line("the title", title),
        "responsible": one_line("--responsible", responsible),
        "link": one_line("--link", link),
        "dependencies": [find_issue(aims_dir, d.strip())[0] for d in deps.split(",") if d.strip()],
        "due": due.strip(),
    }
    if values["due"] and not is_date(values["due"]):
        raise IssueError(f"--due is not a valid date (YYYY-MM-DD): {due}")
    if not values["title"]:
        raise IssueError("the title is missing")
    check_body(body)

    issue_id = next_id(aims_dir)
    fields = values | {"dependencies": ", ".join(values["dependencies"])}
    text = ISSUE.format(id=issue_id, body=body.strip(), timestamp=timestamp(), **fields)
    # An empty value leaves a space at the end of the line.
    text = re.sub(r"^(responsible|link|due): $", r"\1:", text, count=3, flags=re.M)
    # Reading the issue back finds values that the front matter cannot hold.
    try:
        data, _ = parse(text, "the new issue")
    except ValueError as error:
        raise IssueError(f"invalid value: {error}") from error
    for key, value in values.items():
        if data[key] != value:
            raise IssueError(f"'{key}' cannot be stored in the front matter: {value}")

    name = "-".join(filter(None, (issue_id, slug(title))))
    path = aims_dir / DIRECTORY / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="\n") as file:
        file.write(text)
    return path


def change_state(aims_dir: Path, issue: str, state: str, comment: str) -> str:
    """Set the state of ISSUE, record it in its History and return what was changed."""
    issue_id, path = find_issue(aims_dir, issue)
    comment = one_line("COMMENT", comment)
    if "|" in comment:
        raise IssueError("COMMENT must not contain '|'")
    if state in STATES_WITH_REASON and not comment:
        raise IssueError(f"a COMMENT with the reason is required for '{state}'")
    try:
        old = read(path)[0].get("state")
    except ValueError as error:
        raise IssueError(str(error)) from error
    if old == state:
        raise IssueError(f"{issue_id} already has the state '{state}'")

    # The front matter comes first, so the first match is the key and not the body.
    text, count = re.subn(
        r"^state:.*$", f"state: {state}", path.read_text(encoding="utf-8"), count=1, flags=re.M
    )
    if old is None or not count:
        raise IssueError(f"{path.name}: the key 'state' is missing")
    lines = text.splitlines()
    try:
        found = headings(lines)
    except IssueError as error:
        raise IssueError(f"{path.name}: {error}") from error
    start = next((index for index, name in found if name == "History"), len(lines))
    end = next((index for index, _ in found if index > start), len(lines))
    rows = [index for index in range(start, end) if lines[index].startswith("|")]
    if not rows:
        raise IssueError(f"{path.name}: no table in the section History")
    lines.insert(rows[-1] + 1, f"| {timestamp()} | {state} | {comment} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return f"{issue_id}: {old} -> {state}"


def list_issues(aims_dir: Path, state: str | None) -> list[str]:
    """Return a table of the issues, optionally only those with STATE."""
    rows = [("ID", "STATE", "RESPONSIBLE", "SHORT DESCRIPTION")]
    for path in issue_files(aims_dir):
        try:
            data, _ = read(path)
        except ValueError as error:
            raise IssueError(str(error)) from error
        if state in (None, data.get("state")):
            cells = (str(data.get(key) or "-") for key in ("id", "state", "responsible", "title"))
            rows.append(tuple(cells))
    if len(rows) == 1:
        return [f"No issue has the state '{state}'." if state else "There are no issues."]
    widths = [max(map(len, column)) for column in zip(*rows, strict=True)]
    return ["   ".join(map(str.ljust, row, widths)).rstrip() for row in rows]


def issue_errors(path: Path, known_ids: set[str]) -> list[str]:
    """Return what is not well-formed in the issue PATH."""
    try:
        data, body = read(path)
        found = [name for _, name in headings(body.splitlines())]
    except IssueError as error:
        return [str(error)]
    except ValueError as error:
        return [f"cannot be read: {error}"]
    errors = [f"the key '{key}' is missing" for key in KEYS if key not in data]
    issue_id = file_id(path)
    if not issue_id:
        errors.append("the file name is not ISSUE-<NNNN>-<slug>.md")
    elif data.get("id", issue_id) != issue_id:
        errors.append(f"the ID '{data['id']}' does not match the file name")
    if data.get("type", "issue") != "issue":
        errors.append("'type' is not 'issue'")
    if not data.get("title", True):
        errors.append("the title is empty")
    if f"# {data.get('id')}: {data.get('title')}" not in body.splitlines():
        errors.append("the heading is not '# <id>: <title>' with the values of the front matter")
    if data.get("state", STATES[0]) not in STATES:
        errors.append(f"'state': '{data['state']}' is not one of: {', '.join(STATES)}")
    if (due := data.get("due")) and not is_date(due):
        errors.append(f"'due' is not a valid date (YYYY-MM-DD): {due}")
    dependencies = data.get("dependencies", [])
    if not isinstance(dependencies, list):
        errors.append("'dependencies' must be a list, e.g. [ISSUE-0001]")
    else:
        errors += [
            f"the dependency '{d}' does not exist" for d in dependencies if d not in known_ids
        ]
    errors += [f'the section "{name}" is missing' for name in SECTIONS if name not in found]
    return errors


def check_issues(aims_dir: Path) -> list[str]:
    """Return the errors of all issues."""
    files = issue_files(aims_dir)
    counts = Counter(filter(None, map(file_id, files)))
    findings = [
        f"{DIRECTORY}/{path.name}: {error}"
        for path in files
        for error in issue_errors(path, set(counts))
    ]
    findings += [
        f"{DIRECTORY}: the ID '{issue_id}' is used {count} times"
        for issue_id, count in counts.items()
        if count > 1
    ]
    return findings


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="python3 scripts/issues.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    commands = result.add_subparsers(dest="command", required=True, metavar="COMMAND")
    listing = commands.add_parser("list", help="list the issues")
    listing.add_argument(
        "state", nargs="?", choices=STATES, metavar="STATE", help="only this state"
    )
    new = commands.add_parser("new", help="create an issue with the next free ID")
    new.add_argument("title", metavar="TITLE", help="short description")
    new.add_argument("--body", required=True, metavar="FILE", help="file with the sections, or -")
    new.add_argument("--responsible", default="", metavar="FUNCTION", help="function or role")
    new.add_argument("--link", default="", metavar="URL", help="ticket in another system")
    new.add_argument("--deps", default="", metavar="IDS", help="issues to be solved first")
    new.add_argument("--due", default="", metavar="DATE", help="date by which it is to be solved")
    status = commands.add_parser("status", help="change the state of an issue")
    status.add_argument("id", metavar="ID", help="e.g. ISSUE-0003 or 3")
    status.add_argument("state", choices=STATES, metavar="STATE", help=", ".join(STATES))
    status.add_argument("comment", nargs="?", default="", metavar="COMMENT", help="the reason")
    commands.add_parser("check", help="check all issues")
    return result


def main(argv: list[str] | None = None, aims_dir: Path = AIMS_DIR) -> int:
    args = parser().parse_args(argv)
    try:
        if args.command == "list":
            print("\n".join(list_issues(aims_dir, args.state)))
        elif args.command == "new":
            if args.body == "-":
                body = sys.stdin.read()
            else:
                body = Path(args.body).read_text(encoding="utf-8")
            options = (args.responsible, args.link, args.deps, args.due)
            path = new_issue(aims_dir, args.title, body, *options)
            print(path.relative_to(aims_dir).as_posix())
        elif args.command == "status":
            print(change_state(aims_dir, args.id, args.state, args.comment))
        else:
            findings = check_issues(aims_dir)
            for finding in findings:
                print(finding, file=sys.stderr)
            return 1 if findings else 0
    except (IssueError, OSError, UnicodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    # Otherwise Windows uses its own encoding for pipes.
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())
