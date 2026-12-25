#!/usr/bin/env python3
"""Set up the AIMS: go through the setup tasks and make the changes they need.

The setup skill (setup/skills/setup-aims/SKILL.md) calls this script. Usage, from the root of
the repository:

    python3 setup/scripts/setup_aims.py next              show the next open setup task
    python3 setup/scripts/setup_aims.py done SETUP-01     mark this setup task as done
    python3 setup/scripts/setup_aims.py set KEY VALUE     fill in the placeholder
                                                          TO-BE-SET(KEY) in all files
    python3 setup/scripts/setup_aims.py set-iso-source SOURCE | --none
                                                          set or leave out the path or URL of
                                                          the ISO/IEC 42001 text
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
    value = check_value(args.key, args.value)
    if args.key.endswith("_url"):
        check_url(value)
    placeholder = f"TO-BE-SET({args.key})"
    changed = [name for name, text in texts.items() if placeholder in text]
    for name in changed:
        write(REPO_DIR / name, texts[name].replace(placeholder, value))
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
    print("Run scripts/check.sh and commit the result.")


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
    set_value.add_argument("value", metavar="VALUE")
    set_value.set_defaults(run=command_set)
    set_source = commands.add_parser("set-iso-source")
    choice = set_source.add_mutually_exclusive_group(required=True)
    choice.add_argument("source", metavar="SOURCE", nargs="?")
    choice.add_argument("--none", action="store_true")
    set_source.set_defaults(run=command_set_iso_source)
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
