#!/usr/bin/env python3
"""Set up the AIMS: go through the setup tasks and make the changes they need.

The setup skill (setup/skills/setup-aims/SKILL.md) calls this script. Usage, from the root of
the repository:

    python3 setup/scripts/setup_aims.py next              show the next open setup task
    python3 setup/scripts/setup_aims.py done SETUP-01     mark this setup task as done
    python3 setup/scripts/setup_aims.py set KEY VALUE     fill in the placeholder
                                                          TO-BE-SET(KEY) in all files
    python3 setup/scripts/setup_aims.py set KEY --file FILE
                                                          the same with the lines of FILE, e.g.
                                                          the rows of a table
    python3 setup/scripts/setup_aims.py set-iso-source SOURCE | --none
                                                          set or leave out the path or URL of
                                                          the ISO/IEC 42001 text
    python3 setup/scripts/setup_aims.py no-git-server     replace the texts on the Git server by
                                                          those of setup/no-git-server.md
    python3 setup/scripts/setup_aims.py finish [--check]  finish the setup, or only check
                                                          whether it can be finished

"next" switches the state from "initialized" to "in-setup"; all other commands need the state
"in-setup". "finish" sets the state "operational" and DELETES setup/ and the sections that
refer to it. The script makes no commits.

Exits with 0 on success and with 1 on an error; then nothing was changed, unless "finish"
reports that its last check failed.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import check_state

# Importing check_state puts scripts/ on the module search path.
from frontmatter import FrontMatterError, parse
from init_aims import InitError, git, remove_tree, use_utf8

REPO_DIR = Path(__file__).resolve().parent.parent.parent
AGENTS_MD = REPO_DIR / "AGENTS.md"
NO_GIT_SERVER = REPO_DIR / "setup" / "no-git-server.md"
TEXT_BLOCK = re.compile(r"^```text\n(.*?)\n```$", re.M | re.S)
TABLE_SEPARATOR = re.compile(r"^\|[ :|-]+\|$")
CELL_BORDER = re.compile(r"(?<!\\)\|")
SETUP_SECTION = re.compile(r"^## Setup of the AIMS\n.*?(?=^## |\Z)", re.M | re.S)


class SetupError(Exception):
    """A command cannot be executed; nothing was changed."""


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8", newline="\n")


def current_state() -> str:
    """Return the state of the AIMS; raise a SetupError if its checks fail."""
    state, findings = check_state.check(REPO_DIR)
    if findings:
        raise SetupError("the setup is not in order:\n  " + "\n  ".join(findings))
    return state


def require_in_setup() -> None:
    state = current_state()
    if state != "in-setup":
        raise SetupError(f"the state is '{state}', but must be 'in-setup' (see: next)")


def with_state(text: str, state: str) -> str:
    """Return the TEXT of AGENTS.md with the new STATE."""
    return re.sub(r"^aims_state: .*$", f"aims_state: {state}", text, count=1, flags=re.M)


def check_value(key: str, value: str) -> str:
    """Return VALUE without surrounding spaces if a document can store it unchanged.

    It must fit into one line of the front matter and into a table cell.
    """
    value = value.strip()
    if not value:
        raise SetupError(f"the value of '{key}' is empty")
    if not value.isprintable():
        raise SetupError(f"the value of '{key}' contains a line break or control character")
    try:
        stored = parse(f"---\n{key}: {value}\n---\n")[0].get(key)
    except FrontMatterError as error:
        raise SetupError(f"the value of '{key}' cannot be stored: {error}") from error
    if stored != value or "|" in value or check_state.PLACEHOLDER.search(value):
        raise SetupError(f"the value of '{key}' cannot be stored unchanged: {value}")
    return value


def check_url(url: str) -> str:
    """Return URL if it is a valid http(s) URL."""
    try:
        parts = urlsplit(url)
        valid = parts.scheme in ("http", "https") and bool(parts.hostname)
    except ValueError:
        valid = False
    if not valid or re.search(r"[\s<>]", url):
        raise SetupError(f"not a valid http(s) URL: {url}")
    return url


def read_lines(key: str, file: Path) -> list[str]:
    """Return the lines of FILE without empty lines at the start and the end."""
    try:
        text = file.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as error:
        raise SetupError(f"{file} is not a UTF-8 text file") from error
    lines = [line.rstrip() for line in text.strip().split("\n")]
    if lines == [""]:
        raise SetupError(f"the value of '{key}' is empty: {file}")
    for line in lines:
        if not line.isprintable():
            raise SetupError(f"the value of '{key}' contains a control character: {line!r}")
        if check_state.PLACEHOLDER.search(line):
            raise SetupError(f"the value of '{key}' contains a placeholder: {line}")
    return lines


def check_row(key: str, row: str, columns: int) -> None:
    """Check that ROW is a table row with COLUMNS cells."""
    cells = CELL_BORDER.split(row)
    if len(cells) < 3 or cells[0].strip() or cells[-1].strip():
        raise SetupError(
            f"'{key}' is a table and needs --file with rows like '| a | b |', not: {row}"
        )
    if len(cells) - 2 != columns:
        raise SetupError(f"'{key}' needs rows with {columns} cells, not {len(cells) - 2}: {row}")


def fill_in(text: str, key: str, lines: list[str]) -> str:
    """Return TEXT with LINES in place of the placeholder of KEY, if they fit there."""
    placeholder = f"TO-BE-SET({key})"
    result: list[str] = []
    for line in text.split("\n"):
        if placeholder not in line:
            result.append(line)
        elif line != placeholder:  # within a sentence, a table cell or the front matter
            if len(lines) > 1:
                raise SetupError(f"'{key}' can only be filled in with one line: {line}")
            result.append(line.replace(placeholder, check_value(key, lines[0])))
        else:
            if result and TABLE_SEPARATOR.match(result[-1]):
                columns = len(CELL_BORDER.split(result[-1])) - 2
                for row in lines:
                    check_row(key, row, columns)
            result += lines
    return "\n".join(result)


def command_next(_args: argparse.Namespace) -> None:
    state = current_state()
    if state == "initialized":
        write(AGENTS_MD, with_state(AGENTS_MD.read_text(encoding="utf-8"), "in-setup"))
        print("The state is now 'in-setup'.")
    elif state != "in-setup":
        raise SetupError(
            f"the state is '{state}'; run setup/scripts/init_aims.py in a clone of the template"
        )
    tasks = check_state.setup_tasks(REPO_DIR)
    task = next((task for task in tasks if task.status == "open"), None)
    if task is None:
        raise SetupError("no setup task is open, not even the final one")
    done = sum(task.status == "done" for task in tasks)
    print(f"Next setup task ({done} of {len(tasks)} done): {task.id} {task.title}")
    print(f"File: {task.path.relative_to(REPO_DIR).as_posix()}\n")
    print(task.path.read_text(encoding="utf-8"), end="")


def command_done(args: argparse.Namespace) -> None:
    require_in_setup()
    tasks = check_state.setup_tasks(REPO_DIR)
    ids = [task.id for task in tasks]
    if args.id not in ids:
        raise SetupError(f"unknown setup task '{args.id}' (known: {', '.join(ids)})")
    task = tasks[ids.index(args.id)]
    if task.slug == check_state.FINAL_TASK:
        raise SetupError(f"{task.id} is the final setup task; it is completed by: finish")
    if task.status == "done":
        raise SetupError(f"{task.id} is already done")
    if earlier := [other.id for other in tasks if other.id < task.id and other.status == "open"]:
        raise SetupError(f"earlier setup tasks are still open: {', '.join(earlier)}")
    text = task.path.read_text(encoding="utf-8")
    write(
        task.path, re.sub(r"^(\| \*\*Status\*\* *\| *)open\b", r"\1done", text, count=1, flags=re.M)
    )
    print(f"{task.id}: open -> done")


def command_set(args: argparse.Namespace) -> None:
    require_in_setup()
    texts = {
        name: (REPO_DIR / name).read_text(encoding="utf-8")
        for name in check_state.files_with_placeholders(REPO_DIR)
    }
    open_keys = {key for text in texts.values() for key in check_state.PLACEHOLDER.findall(text)}
    if args.key not in open_keys:
        raise SetupError(
            f"no value to fill in for '{args.key}' (open: {', '.join(sorted(open_keys)) or 'none'})"
            "; to correct a value before the commit, restore the changed files with "
            "'git checkout -- <file>' and fill in all their values again"
        )
    if args.file is None:
        lines = [check_value(args.key, args.value)]
    else:
        lines = read_lines(args.key, args.file)
    if args.key.endswith("_url"):
        check_url(lines[0])
    if args.key.endswith("_months") and not re.fullmatch(r"[1-9]\d{0,2}", lines[0]):
        raise SetupError(f"not a whole number of months from 1 to 999: {lines[0]}")
    placeholder = f"TO-BE-SET({args.key})"
    # Fill in all texts before the first one is written: an error must change nothing.
    changed = {
        name: fill_in(text, args.key, lines) for name, text in texts.items() if placeholder in text
    }
    for name, text in changed.items():
        write(REPO_DIR / name, text)
    value = lines[0] if len(lines) == 1 else f"{len(lines)} lines"
    print(f"Filled in {args.key} = {value} in: {', '.join(changed)}")


def checked_source(source: str) -> str:
    """Return the URL or the absolute path of SOURCE."""
    source = check_value("iso_source", source)
    if "://" in source:
        return check_url(source)
    path = Path(source).expanduser()
    if not path.exists():
        raise SetupError(f"the path does not exist: {source}")
    path = path.resolve()
    if path.is_relative_to(REPO_DIR):
        raise SetupError("the ISO/IEC 42001 text must be outside this repository")
    return check_value("iso_source", str(path))


def command_set_iso_source(args: argparse.Namespace) -> None:
    require_in_setup()
    source = None if args.none else checked_source(args.source)
    text = AGENTS_MD.read_text(encoding="utf-8")
    head, delimiter, body = text.partition("\n---\n")
    lines = [line for line in head.split("\n") if not line.startswith("iso_source:")]
    if source:
        lines.append(f"iso_source: {source}")
    write(AGENTS_MD, "\n".join(lines) + delimiter + body)
    print(f"iso_source: {source}" if source else "No common source of ISO/IEC 42001 configured.")


def replacements() -> dict[str, list[tuple[str, str]]]:
    """Return the pairs of passage and replacement of setup/no-git-server.md, per file."""
    _, *sections = re.split(r"^## ", NO_GIT_SERVER.read_text(encoding="utf-8"), flags=re.M)
    result = {}
    for section in sections:
        name, _, text = section.partition("\n")
        blocks = TEXT_BLOCK.findall(text)
        if not blocks or len(blocks) % 2:
            raise SetupError(f"setup/no-git-server.md: {name} needs pairs of text blocks")
        result[name] = list(zip(blocks[::2], blocks[1::2], strict=True))
    return result


def command_no_git_server(_args: argparse.Namespace) -> None:
    require_in_setup()
    # Replace all passages before the first file is written: an error must change nothing.
    changed = {}
    for name, pairs in replacements().items():
        text = (REPO_DIR / name).read_text(encoding="utf-8")
        for passage, replacement in pairs:
            if text.count(passage) != 1:
                raise SetupError(
                    f"{name} does not contain this passage of setup/no-git-server.md exactly "
                    f"once; it was changed, or the texts were already replaced:\n{passage}"
                )
            text = text.replace(passage, replacement)
        changed[name] = text
    for name, text in changed.items():
        write(REPO_DIR / name, text)
    print(f"Replaced the texts on the Git server in: {', '.join(changed)}")


def finish_findings() -> list[str]:
    """Return everything that prevents finishing the setup."""
    findings = []
    if git("status", "--porcelain"):
        findings.append("the working tree has uncommitted changes; commit them first")
    findings += [
        f"{task.id} is still open: {task.title}"
        for task in check_state.setup_tasks(REPO_DIR)
        if task.slug != check_state.FINAL_TASK and task.status != "done"
    ]
    findings += check_state.check_no_placeholders(REPO_DIR)
    findings += check_state.check_requirements_map(REPO_DIR)
    return findings


def command_finish(args: argparse.Namespace) -> None:
    require_in_setup()
    if findings := finish_findings():
        raise SetupError("the setup cannot be finished yet:\n  " + "\n  ".join(findings))
    if args.check:
        print("All checks passed; the setup can be finished with: finish")
        return
    for name in check_state.FILES_WITH_SETUP_SECTION:
        path = REPO_DIR / name
        if path.is_file():
            write(path, SETUP_SECTION.sub("", path.read_text(encoding="utf-8")).rstrip() + "\n")
    write(AGENTS_MD, with_state(AGENTS_MD.read_text(encoding="utf-8"), "operational"))
    _, findings = check_state.check(REPO_DIR)
    if findings:
        files = " ".join(check_state.FILES_WITH_SETUP_SECTION)
        raise SetupError(
            "the check of the state 'operational' failed; setup/ was kept:\n  "
            + "\n  ".join(findings)
            + f"\nUndo the changes with 'git checkout -- {files}', correct the findings, commit "
            "them and run the command again"
        )
    remove_tree(REPO_DIR / "setup")
    print("The setup is finished: the AIMS is operational, and setup/ is removed.")
    print("Run aims-development/scripts/check.sh and commit the result.")
    print(
        "The AIMS documents are still drafts. To put them into effect, ask your AI coding "
        'assistant to "start the first approval of the AIMS documents" '
        "(skill review-aims-documents)."
    )


def parser() -> argparse.ArgumentParser:
    main_parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    commands = main_parser.add_subparsers(required=True, metavar="COMMAND")
    commands.add_parser("next").set_defaults(run=command_next)
    done = commands.add_parser("done")
    done.add_argument("id", metavar="ID")
    done.set_defaults(run=command_done)
    set_value = commands.add_parser("set")
    set_value.add_argument("key", metavar="KEY")
    content = set_value.add_mutually_exclusive_group(required=True)
    content.add_argument("value", metavar="VALUE", nargs="?")
    content.add_argument("--file", metavar="FILE", type=Path)
    set_value.set_defaults(run=command_set)
    set_source = commands.add_parser("set-iso-source")
    choice = set_source.add_mutually_exclusive_group(required=True)
    choice.add_argument("source", metavar="SOURCE", nargs="?")
    choice.add_argument("--none", action="store_true")
    set_source.set_defaults(run=command_set_iso_source)
    commands.add_parser("no-git-server").set_defaults(run=command_no_git_server)
    finish = commands.add_parser("finish")
    finish.add_argument("--check", action="store_true")
    finish.set_defaults(run=command_finish)
    return main_parser


def main() -> int:
    use_utf8()
    args = parser().parse_args()
    try:
        args.run(args)
    except (SetupError, InitError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
