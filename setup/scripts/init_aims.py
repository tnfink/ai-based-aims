#!/usr/bin/env python3
"""Turn a fresh clone of the AIMS template into the AIMS of an organization.

Usage, from the root of the clone:
    python3 setup/scripts/init_aims.py

The script has no options (see aims-development/doc/architecture.md, topics 1 and 9). It

1. refuses to run unless the state is "template-development", the working tree has no
   uncommitted changes, and a Git name and email are set outside this repository;
2. asks for a confirmation, read from standard input: only "yes" continues;
3. removes the template-only files or replaces them by their starter versions in
   setup/starter/, and rewrites README.md and "About this project" in AGENTS.md;
4. sets the state to "initialized";
5. DELETES the complete Git history and all remotes, and makes one initial commit in a new
   repository with active Git hooks; its message names the commit of the template;
6. prints the next steps.

Exits with 0 on success and with 1 if it refused, was aborted or failed.
"""

from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_DIR / "scripts"))

from frontmatter import FrontMatterError, read  # noqa: E402 (needs the path set above)

# Files needed only to develop the AIMS template, as glob patterns relative to the repository.
# Those that are also in STARTER_FILES are replaced, all others are removed.
TEMPLATE_ONLY_FILES = (
    "aims-development/aitasks/TASK-*.md",
    "LICENSE",
    "aims-development/doc/architecture.md",
    "aims-development/doc/context.md",
    "aims-development/doc/qualityobjectives.md",
    "aims-development/tests/template_copy.py",
    "aims-development/tests/test_check_state.py",
    "aims-development/tests/test_init_aims.py",
    "aims-development/tests/test_setup_aims.py",
    "aims-development/tests/test_template_content.py",
)
STARTER_DIR = "setup/starter"
# Files the AIMS starts with; the versions in STARTER_DIR replace those of the template.
STARTER_FILES = (
    "README.md",
    "aims-development/doc/architecture.md",
    "aims-development/doc/context.md",
    "aims-development/doc/qualityobjectives.md",
)
STATE_BEFORE = "template-development"
STATE_AFTER = "initialized"
OLD_GIT_DIR = ".git-old"
ABOUT = """\
## About this project

This repository is the AI management system (AIMS) of the organization named in the title of
this file. It was created from the AIMS template aica-ai-ms and evolves on its own. All AIMS
documents are Markdown files in Git, and the AI coding assistant implements the AIMS processes
with skills and scripts. The context and constraints of the AIMS are described in
`aims-development/doc/context.md`.

**Tech stack:** Python 3.12 or later with the standard library only (AIMS scripts), Markdown
with a front matter subset for all AIMS documents, Git; `unittest` for the tests, Ruff for
the static quality check and mermaidx for the syntax check of the diagrams. There is no build
step. The commands to test and check are in
[`aims-development/doc/buildAndTest.md`](aims-development/doc/buildAndTest.md).

Keep this section and `README.md` up to date.

"""


class InitError(Exception):
    """The AIMS cannot be initialized."""


def use_utf8() -> None:
    """Print UTF-8 on every system; otherwise Windows uses its own encoding for pipes."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")


def git(*args: str, check: bool = True) -> str:
    """Run git in the repository and return its output."""
    # S603, S607: fixed arguments, no shell; git is found via PATH on purpose.
    result = subprocess.run(  # noqa: S603
        ["git", *args],  # noqa: S607
        cwd=REPO_DIR,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and result.returncode != 0:
        raise InitError(f"git {args[0]} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def has_identity(key: str) -> bool:
    """Return whether KEY (name or email) is set outside the repository's configuration."""
    variables = (f"GIT_AUTHOR_{key.upper()}", f"GIT_COMMITTER_{key.upper()}")
    if all(os.environ.get(variable) for variable in variables):
        return True
    return any(
        git("config", "--includes", scope, "--get", f"user.{key}", check=False)
        for scope in ("--global", "--system")
    )


def check_preconditions() -> None:
    """Raise an InitError if the AIMS must not be initialized; change nothing."""
    try:
        state = read(REPO_DIR / "AGENTS.md")[0].get("aims_state")
    except (OSError, FrontMatterError) as error:
        raise InitError(f"cannot read the state of the AIMS: {error}") from error
    if state != STATE_BEFORE:
        raise InitError(f"the state is '{state}', but must be '{STATE_BEFORE}'")
    if not (REPO_DIR / ".git").is_dir():
        raise InitError(f"{REPO_DIR} is not the root of a Git clone")
    if (REPO_DIR / OLD_GIT_DIR).exists():
        raise InitError(f"{OLD_GIT_DIR} exists; is it left from an interrupted run?")
    if git("status", "--porcelain"):
        raise InitError("the working tree has uncommitted changes; commit or remove them first")
    for key in ("name", "email"):
        if not has_identity(key):
            raise InitError(
                f"no Git {key} is set outside this repository; run: "
                f'git config --global user.{key} "..."'
            )
    for name in STARTER_FILES:
        if not (REPO_DIR / STARTER_DIR / name).is_file():
            raise InitError(f"{STARTER_DIR}/{name} is missing")


def confirm() -> bool:
    """Show what will happen and return whether the user answers "yes"."""
    commits = git("rev-list", "--all", "--count")
    remotes = ", ".join(git("remote").split()) or "none"
    print(f"This turns {REPO_DIR} into the AIMS of your organization:")
    print("  - remove the files needed only to develop the AIMS template (e.g. its tasks)")
    print("  - replace README.md and documents in aims-development/doc/ by starter versions")
    print(f"  - DELETE the complete Git history ({commits} commits) and all remotes ({remotes})")
    print("  - create a new Git repository with one initial commit")
    print("This cannot be undone. Type 'yes' to continue: ", end="", flush=True)
    answer = sys.stdin.readline().strip()
    print()
    return answer == "yes"


def template_only_files() -> list[Path]:
    """Return the existing template-only files."""
    return sorted(path for pattern in TEMPLATE_ONLY_FILES for path in REPO_DIR.glob(pattern))


def replace_files() -> None:
    """Remove the template-only files and put the starter versions in place."""
    for path in template_only_files():
        path.unlink()
    for name in STARTER_FILES:
        shutil.copyfile(REPO_DIR / STARTER_DIR / name, REPO_DIR / name)
    left = {path.relative_to(REPO_DIR).as_posix() for path in template_only_files()}
    if left - set(STARTER_FILES):
        raise InitError(f"not removed: {', '.join(sorted(left - set(STARTER_FILES)))}")


def rewrite_agents_md() -> None:
    """Rewrite the section "About this project" of AGENTS.md and set the new state."""
    path = REPO_DIR / "AGENTS.md"
    text = path.read_text(encoding="utf-8")
    text, sections = re.subn(
        r"^## About this project\n.*?(?=^## )", lambda _: ABOUT, text, flags=re.M | re.S
    )
    text, states = re.subn(
        rf"^aims_state: {STATE_BEFORE}$", f"aims_state: {STATE_AFTER}", text, count=1, flags=re.M
    )
    if sections != 1 or states != 1:
        raise InitError("AGENTS.md has no section 'About this project' or no state to replace")
    path.write_text(text, encoding="utf-8", newline="\n")


def remove_tree(path: Path) -> None:
    """Delete the directory PATH, including read-only files (Git objects on Windows)."""

    def retry(function, name, _error):
        os.chmod(name, stat.S_IWRITE)
        function(name)

    shutil.rmtree(path, onexc=retry)


def new_repository() -> None:
    """Replace the Git repository by a new one with one commit.

    The old one is deleted only after the commit, and put back if anything fails. The message of
    the commit names the commit of the template, which is lost with the old repository.
    """
    template = git("log", "-1", "--no-show-signature", "--format=commit %h, %cs")
    message = f"Initial commit of the AIMS (created from aica-ai-ms, {template})"
    git_dir, old = REPO_DIR / ".git", REPO_DIR / OLD_GIT_DIR
    git_dir.rename(old)
    try:
        git("init", "-q")
        git("symbolic-ref", "HEAD", "refs/heads/main")
        git("config", "core.hooksPath", ".githooks")
        git("add", "-A", "--", ".", f":(exclude){OLD_GIT_DIR}")
        git("commit", "-q", "-m", message)
    except BaseException:
        if git_dir.exists():
            remove_tree(git_dir)
        old.rename(git_dir)
        raise
    remove_tree(old)


def main() -> int:
    use_utf8()
    if len(sys.argv) > 1:
        print(__doc__)
        return 0 if sys.argv[1:] in (["-h"], ["--help"]) else 1
    try:
        check_preconditions()
        if not confirm():
            print("Aborted, nothing was changed.")
            return 1
    except InitError as error:
        print(f"Error: {error}. Nothing was changed.", file=sys.stderr)
        return 1
    try:
        replace_files()
        rewrite_agents_md()
        new_repository()
    except (InitError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        if (REPO_DIR / OLD_GIT_DIR).exists():
            print(f"The old Git history may still be in {OLD_GIT_DIR}.", file=sys.stderr)
        else:
            print(
                "The Git history is unchanged; restore the files with: git reset --hard",
                file=sys.stderr,
            )
        return 1
    print("The AIMS is initialized. Next steps:")
    print("  1. If your organization uses a Git server, add its repository and push:")
    print("       git remote add origin <URL>")
    print("       git push -u origin main")
    print('  2. Start your AI coding assistant here and ask it to "start the setup".')
    return 0


if __name__ == "__main__":
    sys.exit(main())
