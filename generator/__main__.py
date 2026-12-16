"""Generates a new AIMS repository from the input repository of an organization.

Usage:
    python3 -m generator --input DIR --output DIR [--iso-source PATH_OR_URL]

The input directory must contain ``organization.md`` with the key ``name`` in its front
matter. The output directory must not exist yet or must be empty. The generator copies
``aims-template/`` into it, fills in the organization name and the generator version, and
initializes it as a new Git repository with an initial commit. Before the commit, it activates
the Git hooks of the AIMS (``.githooks/``), so that the pre-commit hook creates the generated
reports (``scripts/reports.py``) and the initial commit contains them.

``--iso-source`` optionally names an external source of the ISO/IEC 42001 text (a local path
or a URL, see doc/architecture.md, topic 11). It is stored as ``iso_source`` in the front
matter of the AIMS ``AGENTS.md``, together with the instructions for using it; without it,
these instructions are removed.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

from frontmatter import FrontMatterError, read

from generator import __version__

TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "aims-template"
ORGANIZATION_FILE = "organization.md"
PLACEHOLDER_FILES = ("AGENTS.md",)
AIMS_INDEX_FILE = "AGENTS.md"
AIMS_HOOKS_DIR = ".githooks"
ISO_SOURCE_KEY = "iso_source"
ISO_SOURCE_BLOCK = re.compile(
    r"<!-- iso-source:begin -->\n(?P<content>.*?)<!-- iso-source:end -->\n\n?", re.DOTALL
)
URL_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://\S+$")


class GeneratorError(Exception):
    """An error that is reported to the user without a traceback."""


def read_organization_name(input_dir: Path) -> str:
    """Return the organization name from the input repository INPUT_DIR."""
    if not input_dir.is_dir():
        raise GeneratorError(f"input directory not found: {input_dir}")
    path = input_dir / ORGANIZATION_FILE
    if not path.is_file():
        raise GeneratorError(f"{ORGANIZATION_FILE} not found in the input directory {input_dir}")
    try:
        data, _ = read(path)
    except FrontMatterError as error:
        raise GeneratorError(str(error)) from error
    name = data.get("name")
    if not isinstance(name, str) or not name:
        raise GeneratorError(f"{path}: the front matter has no 'name'")
    return name


def check_output_dir(output_dir: Path) -> None:
    """Fail unless OUTPUT_DIR does not exist yet or is an empty directory."""
    if output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir())):
        raise GeneratorError(f"output directory exists and is not empty: {output_dir}")


def fill_placeholders(output_dir: Path, values: dict[str, str]) -> None:
    """Replace the {{key}} placeholders in the files that contain them."""
    for name in PLACEHOLDER_FILES:
        path = output_dir / name
        text = path.read_text(encoding="utf-8")
        for key, value in values.items():
            text = text.replace("{{" + key + "}}", value)
        path.write_text(text, encoding="utf-8")


def normalize_iso_source(value: str) -> str:
    """Return the ISO/IEC 42001 source VALUE as it is stored in the AIMS.

    A URL is kept as it is; a local path must exist and is made absolute. Both fit into a
    front matter value, because they start with a letter or a path separator.
    """
    value = value.strip()
    if not value or "\n" in value or "\r" in value:
        raise GeneratorError("--iso-source must be a single, non-empty line")
    if not URL_PATTERN.match(value):
        path = Path(value).expanduser()
        if not path.exists():
            raise GeneratorError(f"--iso-source: path not found: {value}")
        value = str(path.resolve())
    return value


def apply_iso_source(output_dir: Path, iso_source: str | None) -> None:
    """Store ISO_SOURCE in the AIMS index file, or remove its instructions if it is None."""
    path = output_dir / AIMS_INDEX_FILE
    text = path.read_text(encoding="utf-8")
    if iso_source is None:
        text = ISO_SOURCE_BLOCK.sub("", text)
    else:
        text = ISO_SOURCE_BLOCK.sub(lambda match: match.group("content"), text)
        # Insert the key as the last line of the front matter (before the closing '---').
        end = text.index("\n---\n", 3)
        text = f"{text[:end]}\n{ISO_SOURCE_KEY}: {iso_source}{text[end:]}"
    path.write_text(text, encoding="utf-8")


def init_git(output_dir: Path, message: str) -> None:
    """Initialize OUTPUT_DIR as a Git repository, activate its hooks and commit all files."""
    for command in (
        ["init", "-q"],
        ["config", "core.hooksPath", AIMS_HOOKS_DIR],
        ["add", "-A"],
        ["commit", "-q", "-m", message],
    ):
        try:
            # S603, S607: git is called with fixed subcommands and without a shell; it is found
            # via PATH on purpose, so that the user's Git installation is used.
            subprocess.run(  # noqa: S603
                ["git", *command],  # noqa: S607
                cwd=output_dir,
                check=True,
                capture_output=True,
                text=True,
            )
        except FileNotFoundError as error:
            raise GeneratorError("git is not installed") from error
        except subprocess.CalledProcessError as error:
            raise GeneratorError(
                f"'git {command[0]}' failed: {error.stderr.strip()}\n"
                "(for commits, configure git user.name and user.email)"
            ) from error


def generate(input_dir: Path, output_dir: Path, iso_source: str | None = None) -> None:
    """Generate the AIMS in OUTPUT_DIR from the input repository INPUT_DIR.

    ISO_SOURCE optionally names an external source of the ISO/IEC 42001 text.
    """
    name = read_organization_name(input_dir)
    if iso_source is not None:
        iso_source = normalize_iso_source(iso_source)
    check_output_dir(output_dir)
    shutil.copytree(
        TEMPLATE_DIR,
        output_dir,
        symlinks=True,
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    fill_placeholders(output_dir, {"organization_name": name, "generator_version": __version__})
    apply_iso_source(output_dir, iso_source)
    init_git(output_dir, f"Initial AIMS of {name}, generated by aica-ai-ms {__version__}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python3 -m generator",
        description="Generate a new AIMS repository from the input repository of an organization.",
    )
    parser.add_argument("--input", required=True, type=Path, help="input repository")
    parser.add_argument("--output", required=True, type=Path, help="new AIMS repository")
    parser.add_argument(
        "--iso-source",
        metavar="PATH_OR_URL",
        help="optional external source of the ISO/IEC 42001 text (local path or URL)",
    )
    args = parser.parse_args(argv)
    try:
        generate(args.input, args.output, args.iso_source)
    except GeneratorError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"Generated the AIMS in {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
