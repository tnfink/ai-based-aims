"""Sets up the AIMS of an organization: the setup script of doc/architecture.md, topics 1 and 9.

Usage:
    python3 -m generator init-input --name NAME --project PROJECT [--dir DIR]
    python3 -m generator generate --input DIR [--output DIR] [--iso-source PATH_OR_URL]

``init-input`` creates the input repository of an organization, the *named project*: a new
Git repository with an ``organization.md`` that contains the organization's name and the
project's name, and an initial commit. ``generate``
generates a new AIMS repository from an input repository. Without ``--dir`` or ``--output``,
the repositories are created next to the generator, i.e. in the parent directory of the
generator repository, as ``<slug>-aims-input`` and ``<slug>-aims``, where ``<slug>`` is derived
from the organization's name (e.g. ``Demo GmbH`` -> ``demo-gmbh``). The skill ``setup-aims``
calls these commands.

The input directory must contain ``organization.md`` with the keys ``name`` (the organization's
name) and ``project`` (the project's name) in its front matter. The output directory must not
exist yet or must be empty. The generator copies ``aims-template/`` into it, fills in the
organization name and the generator version, and initializes it as a new Git repository with
an initial commit. Before the commit, it activates the Git hooks of the AIMS (``.githooks/``),
so that the pre-commit hook creates the generated reports (``scripts/reports.py``) and the
initial commit contains them.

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
import unicodedata
from pathlib import Path

from frontmatter import FrontMatterError, parse, read

from generator import __version__

GENERATOR_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = GENERATOR_ROOT / "aims-template"
# The default locations of the input repository and the AIMS are "next to the generator"
# (doc/architecture.md, topic 9); the tests replace this directory.
DEFAULT_PARENT_DIR = GENERATOR_ROOT.parent
INPUT_SUFFIX = "-aims-input"
AIMS_SUFFIX = "-aims"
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


def read_organization(input_dir: Path) -> tuple[str, str]:
    """Return the organization's name and the project's name from the input repository INPUT_DIR.

    The input repository is the named project (doc/architecture.md, topic 1): both names are
    required.
    """
    if not input_dir.is_dir():
        raise GeneratorError(f"input directory not found: {input_dir}")
    path = input_dir / ORGANIZATION_FILE
    if not path.is_file():
        raise GeneratorError(f"{ORGANIZATION_FILE} not found in the input directory {input_dir}")
    try:
        data, _ = read(path)
    except FrontMatterError as error:
        raise GeneratorError(str(error)) from error
    values = []
    for key in ("name", "project"):
        value = data.get(key)
        if not isinstance(value, str) or not value:
            raise GeneratorError(f"{path}: the front matter has no '{key}'")
        values.append(value)
    name, project = values
    return name, project


def check_output_dir(output_dir: Path) -> None:
    """Fail unless OUTPUT_DIR does not exist yet or is an empty directory."""
    if output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir())):
        raise GeneratorError(f"directory exists and is not empty: {output_dir}")


def slug(name: str) -> str:
    """Return the directory name part derived from the organization NAME, e.g. 'demo-gmbh'."""
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode("ascii")
    result = re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")
    if not result:
        raise GeneratorError(
            f"cannot derive a directory name from the organization name '{name}'; "
            "give the directory explicitly"
        )
    return result


def default_input_dir(name: str) -> Path:
    """Return the default location of the input repository of the organization NAME."""
    return DEFAULT_PARENT_DIR / f"{slug(name)}{INPUT_SUFFIX}"


def default_output_dir(name: str) -> Path:
    """Return the default location of the AIMS repository of the organization NAME."""
    return DEFAULT_PARENT_DIR / f"{slug(name)}{AIMS_SUFFIX}"


def check_front_matter_value(label: str, key: str, value: str) -> None:
    """Fail unless VALUE can be stored as the flat front matter value of KEY.

    The front matter subset is defined in doc/architecture.md, topic 3; the check reads the
    value back. LABEL names the value in the error message, e.g. 'organization name'.
    """
    if not value or "\n" in value or "\r" in value:
        raise GeneratorError(f"the {label} must be a single, non-empty line")
    try:
        data, _ = parse(f"---\n{key}: {value}\n---\n", ORGANIZATION_FILE)
    except FrontMatterError as error:
        raise GeneratorError(
            f"the {label} '{value}' cannot be stored in the front matter: {error}"
        ) from error
    if data.get(key) != value:
        raise GeneratorError(
            f"the {label} '{value}' cannot be stored in the front matter "
            "(it must not start with '[')"
        )


def organization_text(name: str, project: str) -> str:
    """Return the content of organization.md for the organization NAME and the PROJECT."""
    check_front_matter_value("organization name", "name", name)
    check_front_matter_value("project name", "project", project)
    return f"---\nid: ORG\nname: {name}\nproject: {project}\n---\n\n# {name}\n"


def init_input(name: str, project: str, input_dir: Path | None = None) -> Path:
    """Create the input repository of the organization NAME for PROJECT; return its directory.

    Without INPUT_DIR, the repository is created at the default location next to the
    generator. The directory must not exist yet or must be empty.
    """
    name = name.strip()
    project = project.strip()
    text = organization_text(name, project)
    if input_dir is None:
        input_dir = default_input_dir(name)
    check_output_dir(input_dir)
    input_dir.mkdir(parents=True, exist_ok=True)
    (input_dir / ORGANIZATION_FILE).write_text(text, encoding="utf-8")
    init_git(
        input_dir,
        f"Input repository of {name}, project {project}, created by aica-ai-ms {__version__}",
    )
    return input_dir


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


def init_git(output_dir: Path, message: str, hooks_dir: str | None = None) -> None:
    """Initialize OUTPUT_DIR as a Git repository and commit all files.

    HOOKS_DIR optionally names the directory of the repository's Git hooks; they are activated
    before the commit.
    """
    commands = [["init", "-q"]]
    if hooks_dir is not None:
        commands.append(["config", "core.hooksPath", hooks_dir])
    commands += [["add", "-A"], ["commit", "-q", "-m", message]]
    for command in commands:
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


def generate(
    input_dir: Path, output_dir: Path | None = None, iso_source: str | None = None
) -> Path:
    """Generate the AIMS in OUTPUT_DIR from the input repository INPUT_DIR; return OUTPUT_DIR.

    Without OUTPUT_DIR, the AIMS is created at the default location next to the generator.
    ISO_SOURCE optionally names an external source of the ISO/IEC 42001 text.
    """
    name, project = read_organization(input_dir)
    if output_dir is None:
        output_dir = default_output_dir(name)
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
    init_git(
        output_dir,
        f"Initial AIMS of {name}, project {project}, generated by aica-ai-ms {__version__}",
        hooks_dir=AIMS_HOOKS_DIR,
    )
    return output_dir


def run_init_input(args: argparse.Namespace) -> None:
    input_dir = init_input(args.name, args.project, args.dir).resolve()
    print(
        f"Created the input repository of {args.name.strip()}, project "
        f"{args.project.strip()}, in {input_dir}"
    )
    print("Next steps:")
    print("  1. Complete the input data (the setup skill setup-aims asks for it).")
    print(f"  2. Generate the AIMS: python3 -m generator generate --input {input_dir}")


def run_generate(args: argparse.Namespace) -> None:
    output_dir = generate(args.input, args.output, args.iso_source).resolve()
    input_dir = args.input.resolve()
    print(f"Generated the AIMS in {output_dir}")
    print("Next steps: push both repositories to your organization's Git server, e.g.")
    for directory in (input_dir, output_dir):
        print(f"  git -C {directory} remote add origin <URL of the repository>")
        print(f"  git -C {directory} push -u origin HEAD")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python3 -m generator",
        description="Set up the AIMS of an organization: create its input repository and "
        "generate the AIMS repository from it.",
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    init = commands.add_parser(
        "init-input",
        help="create the input repository of an organization",
        description="Create the input repository of an organization: a new Git repository "
        "with organization.md and an initial commit.",
    )
    init.add_argument("--name", required=True, help="name of the organization")
    init.add_argument("--project", required=True, help="name of the project")
    init.add_argument(
        "--dir",
        type=Path,
        help=f"input repository (default: next to the generator, <slug>{INPUT_SUFFIX})",
    )
    init.set_defaults(run=run_init_input)

    gen = commands.add_parser(
        "generate",
        help="generate the AIMS repository from an input repository",
        description="Generate a new AIMS repository from the input repository of an organization.",
    )
    gen.add_argument("--input", required=True, type=Path, help="input repository")
    gen.add_argument(
        "--output",
        type=Path,
        help=f"new AIMS repository (default: next to the generator, <slug>{AIMS_SUFFIX})",
    )
    gen.add_argument(
        "--iso-source",
        metavar="PATH_OR_URL",
        help="optional external source of the ISO/IEC 42001 text (local path or URL)",
    )
    gen.set_defaults(run=run_generate)

    args = parser.parse_args(argv)
    try:
        args.run(args)
    except GeneratorError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
