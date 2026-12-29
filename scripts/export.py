#!/usr/bin/env python3
"""Exports documents of the AIMS, or the whole AIMS, to one HTML file.

The file is for people without access to the repository, e.g. an auditor or an approver. It contains
everything, including the diagrams, and can be read offline in every browser. It is a copy for
information only. To create a PDF, open the file in a browser and print it to a PDF.

Usage (from any directory of the AIMS repository):

    python3 scripts/export.py --all
        The whole AIMS: the requirements map, policies, processes, registers and reports, without
        withdrawn documents
    python3 scripts/export.py --all --withdrawn
        The same with withdrawn documents
    python3 scripts/export.py policy/ai-policy.md policy/roles.md -o policies.html
        Only these documents, in this order, to the file policies.html

Without -o, the file is export/aims.html in the AIMS; Git ignores this directory.

Needs Pandoc, and mermaidx if a document contains a diagram
(aims-development/doc/developerInfrastructure.md).

Exit codes: 0 the file was written, 2 an error; an existing file is then unchanged.
"""

from __future__ import annotations

import argparse
import base64
import mimetypes
import os
import posixpath
import shutil
import subprocess
import sys
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from frontmatter import FrontMatterError, Value, read

AIMS_DIR = Path(__file__).resolve().parent.parent
# What belongs to the export of the whole AIMS, in this order.
MAP = "iso42001-map.md"
DIRECTORIES = ("policy", "processes", "registers", "reports")
DEFAULT_OUTPUT = "export/aims.html"
PANDOC = ("pandoc",)
MERMAIDX = ("mermaidx",)
INSTALL = {
    "pandoc": "e.g. with `brew install pandoc`, or see https://pandoc.org/installing.html",
    "mermaidx": "e.g. with `pipx install mermaidx`",
}
# mermaidx ends with a traceback; its last part starts with this text.
ERROR_START = "Mermaid rendering failed: "
TIMEOUT = 120  # seconds per document or diagram
PARALLEL = 4

VOID_TAGS = {"br", "col", "hr", "img", "input", "wbr"}
# Elements that are left out together with their content.
DROPPED_TAGS = {"iframe", "object", "script", "style"}
# Pandoc sets the widths of columns by the source text; the browser chooses better ones.
IGNORED_TAGS = {"col", "colgroup"}
# All other attributes are left out, so that nothing can be loaded from the internet.
KEPT_ATTRIBUTES = {
    *("alt", "checked", "class", "colspan", "disabled", "id", "rowspan", "start", "style"),
    *("title", "type"),
}
STYLE = """\
body { font: 16px/1.5 system-ui, sans-serif; color: #222; max-width: 60rem; margin: 2rem auto;
  padding: 0 1rem; }
h1, h2, h3, h4 { line-height: 1.25; break-after: avoid; }
table { border-collapse: collapse; margin: 1rem 0; }
th, td { border: 1px solid #bbb; padding: 0.3rem 0.6rem; text-align: left; vertical-align: top;
  overflow-wrap: break-word; }
th { background: #f0f0f0; }
tr, img { break-inside: avoid; }
img { max-width: 100%; }
pre { background: #f6f6f6; padding: 0.8rem; white-space: pre-wrap; }
blockquote { border-left: 4px solid #bbb; margin-left: 0; padding-left: 1rem; }
.meta { font-size: 0.85rem; }
.note { border: 1px solid #bbb; padding: 0.5rem 1rem; }
.document { border-top: 3px solid #222; margin-top: 4rem; }
@media print {
  body { font-size: 10.5pt; max-width: none; margin: 0; padding: 0; }
  .document { break-before: page; border-top: none; margin-top: 0; }
  img { max-height: 22cm; }
}
"""


class ExportError(Exception):
    """The export is not possible."""


@dataclass
class Document:
    """A document of the export: its path in the AIMS, its position and its content."""

    path: str
    anchor: str
    meta: dict[str, Value]
    body: str
    html: str = ""
    ids: set[str] = field(default_factory=set)

    @property
    def title(self) -> str:
        return shown(self.meta.get("title")) or self.path


def shown(value: Value | None) -> str:
    return ", ".join(value) if isinstance(value, list) else value or ""


def exportable(aims_dir: Path) -> list[str]:
    """Return the paths of all documents that can be exported, in the order of the export."""
    paths = [MAP] if (aims_dir / MAP).is_file() else []
    for directory in DIRECTORIES:
        files = (path for path in (aims_dir / directory).rglob("*.md") if path.is_file())
        paths += sorted(path.relative_to(aims_dir).as_posix() for path in files)
    return paths


def selected(aims_dir: Path, names: Sequence[str]) -> list[str]:
    """Return the paths in the AIMS of the files NAMES, each only once."""
    allowed = set(exportable(aims_dir))
    paths = []
    for name in names:
        file = Path(name).resolve()
        if not file.is_file():
            raise ExportError(f"{name} does not exist")
        path = file.relative_to(aims_dir).as_posix() if file.is_relative_to(aims_dir) else ""
        if path not in allowed:
            raise ExportError(
                f"{name} cannot be exported; only {MAP} and the Markdown files in "
                f"{', '.join(f'{directory}/' for directory in DIRECTORIES)} can"
            )
        paths.append(path)
    return list(dict.fromkeys(paths))


def read_documents(aims_dir: Path, paths: Sequence[str], withdrawn: bool) -> list[Document]:
    """Read the documents PATHS; leave out withdrawn ones unless WITHDRAWN is set."""
    documents = []
    for path in paths:
        try:
            meta, body = read(aims_dir / path)
        except FrontMatterError as error:
            raise ExportError(str(error)) from error
        if withdrawn or meta.get("status") != "withdrawn":
            documents.append(Document(path, f"doc{len(documents) + 1}", meta, body))
    return documents


def run_tool(command: Sequence[str], options: Sequence[str], text: str, path: str) -> bytes:
    """Run COMMAND with TEXT, a part of the document PATH, as its input and return the output."""
    tool = Path(command[0]).name
    if shutil.which(command[0]) is None:
        raise ExportError(f"{tool} is missing. Install it, {INSTALL.get(tool, '')}")
    try:
        # S603: a fixed command without a shell; the text is its standard input.
        result = subprocess.run(  # noqa: S603
            [*command, *options], input=text.encode("utf-8"), capture_output=True, timeout=TIMEOUT
        )
    except subprocess.TimeoutExpired as error:
        raise ExportError(f"{path}: {tool} did not finish within {TIMEOUT} seconds") from error
    if result.returncode != 0:
        output = result.stderr.decode("utf-8", errors="replace").replace("\r\n", "\n").strip()
        message = output.rpartition(ERROR_START)[2] or f"exit code {result.returncode}"
        raise ExportError(f"{path}: {tool} reports an error:\n{message}")
    return result.stdout


def data_uri(mime_type: str, content: bytes) -> str:
    return f"data:{mime_type};base64,{base64.b64encode(content).decode('ascii')}"


class IdCollector(HTMLParser):
    """Collects the IDs in the HTML of a document, the targets of links."""

    def __init__(self, html: str) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.feed(html)
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.ids |= {value for name, value in attrs if name == "id" and value}


class Converter(HTMLParser):
    """Adapts the HTML that Pandoc created from a document to the common file.

    IDs get the anchor of the document as a prefix, links are adapted, diagrams and pictures are
    embedded, and everything that could load something from the internet is left out.
    """

    def __init__(
        self,
        aims_dir: Path,
        document: Document,
        documents: dict[str, Document],
        mermaidx: Sequence[str],
    ) -> None:
        super().__init__(convert_charrefs=False)
        self.aims_dir, self.document, self.documents = aims_dir, document, documents
        self.mermaidx = mermaidx
        self.output: list[str] = []
        self.links: list[bool] = []  # for every open <a>, whether it is kept
        self.dropped = ""  # the element that is being left out
        self.diagram: list[str] | None = None  # the source of the current diagram
        self.heading: list[str] | None = None  # the text of the current heading of level 2
        self.sections: list[tuple[str, str]] = []  # ID and escaped text of these headings
        self.feed(document.html)
        self.close()

    @property
    def html(self) -> str:
        return "".join(self.output)

    def add(self, text: str) -> None:
        if self.diagram is not None:
            self.diagram.append(unescape(text))
        elif not self.dropped:
            self.output.append(text)
            if self.heading is not None:
                self.heading.append(text)

    def handle_data(self, data: str) -> None:
        self.add(data)

    def handle_entityref(self, name: str) -> None:
        self.add(f"&{name};")

    def handle_charref(self, name: str) -> None:
        self.add(f"&#{name};")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self.dropped or self.diagram is not None:
            return
        if tag in IGNORED_TAGS:
            return
        values = {name: value or "" for name, value in attrs}
        if tag in DROPPED_TAGS:
            self.dropped = tag
        elif tag == "pre" and "mermaid" in values.get("class", "").split():
            self.diagram = []
        elif tag == "img":
            self.add_picture(values)
        else:
            kept = {name: value for name, value in values.items() if name in KEPT_ATTRIBUTES}
            if "url(" in kept.get("style", "").lower():
                del kept["style"]
            if "id" in kept:
                kept["id"] = f"{self.document.anchor}-{kept['id']}"
            if tag == "a" and "href" in values:
                href = self.link_target(values["href"])
                self.links.append(href is not None)
                if href is None:
                    return
                kept["href"] = href
            elif tag == "a":
                self.links.append(True)
            self.output.append(start_tag(tag, kept))
            if tag == "h2" and "id" in kept:
                self.heading = []
                self.sections.append((kept["id"], ""))

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if self.dropped:
            if tag == self.dropped:
                self.dropped = ""
        elif self.diagram is not None:
            if tag == "pre":
                source, self.diagram = "".join(self.diagram), None
                options = ("-i", "-", "-f", "svg")
                picture = run_tool(self.mermaidx, options, source, self.document.path)
                self.add_embedded(data_uri("image/svg+xml", picture), "Diagram")
        elif tag == "a":
            if self.links and self.links.pop():
                self.output.append("</a>")
        elif tag not in VOID_TAGS | IGNORED_TAGS:
            if tag == "h2" and self.heading is not None:
                self.sections[-1] = self.sections[-1][0], "".join(self.heading)
                self.heading = None
            self.output.append(f"</{tag}>")

    def link_target(self, href: str) -> str | None:
        """Return the address for a link to HREF in the export, or None if it has no target."""
        try:
            parts = urlsplit(href)
        except ValueError:
            return None
        if parts.scheme or parts.netloc:
            return href if parts.scheme in ("", "http", "https", "mailto") else None
        target = self.document
        if parts.path:
            path = self.local_path(parts.path)
            if path not in self.documents:
                return None
            target = self.documents[path]
        section = unquote(parts.fragment)
        # A link to a section that does not exist leads to the start of the document.
        return f"#{target.anchor}-{section}" if section in target.ids else f"#{target.anchor}"

    def local_path(self, path: str) -> str:
        """Return PATH, relative to the document, as a path in the AIMS."""
        return posixpath.normpath(
            posixpath.join(posixpath.dirname(self.document.path), unquote(path))
        )

    def add_picture(self, values: dict[str, str]) -> None:
        source, text = values.get("src", ""), values.get("alt", "")
        parts = urlsplit(source)
        file = (self.aims_dir / self.local_path(parts.path)).resolve()
        if parts.scheme == "data":
            self.add_embedded(source, text)
        elif parts.scheme in ("http", "https") or parts.netloc:
            label = escape(text or source)
            in_link = any(self.links)
            self.output.append(
                label if in_link else f"{start_tag('a', {'href': source})}{label}</a>"
            )
        elif file.is_relative_to(self.aims_dir) and file.is_file():
            mime_type = mimetypes.guess_type(file.name)[0] or "application/octet-stream"
            self.add_embedded(data_uri(mime_type, file.read_bytes()), text)
        else:
            self.add(escape(text))

    def add_embedded(self, source: str, text: str) -> None:
        self.output.append(start_tag("img", {"src": source, "alt": text}))


def start_tag(tag: str, attributes: dict[str, str]) -> str:
    return f"<{tag}{''.join(f' {name}="{escape(v)}"' for name, v in attributes.items())}>"


def git(aims_dir: Path, *args: str) -> str:
    try:
        # S603, S607: a fixed command without a shell; git is found via PATH on purpose.
        result = subprocess.run(  # noqa: S603
            ["git", *args],  # noqa: S607
            cwd=aims_dir,
            capture_output=True,
            encoding="utf-8",
        )
    except OSError as error:
        raise ExportError(f"Git cannot be started: {error}") from error
    if result.returncode != 0:
        raise ExportError(f"Git reports an error: {result.stderr.strip()}")
    return result.stdout


def introduction(aims_dir: Path, documents: Sequence[Document]) -> tuple[str, str]:
    """Return the title of the file and the HTML of its start."""
    try:
        organization = shown(read(aims_dir / "AGENTS.md")[0].get("organization"))
    except FrontMatterError as error:
        raise ExportError(str(error)) from error
    if not organization:
        raise ExportError("AGENTS.md: the key 'organization' is missing in the front matter")
    title = f"AI management system of {organization}"
    commit = git(aims_dir, "log", "-1", "--format=%h (%cs)").strip()
    status = git(aims_dir, "status", "--porcelain", "-z", "--no-renames", "--untracked-files=all")
    changed = {entry[3:] for entry in status.split("\0")}
    names = [escape(document.path) for document in documents if document.path in changed]
    lines = [
        f"<h1>{escape(title)}</h1>",
        '<div class="note">',
        "<p><strong>Copy for information only.</strong> Only the main branch of the AIMS "
        "repository is valid.</p>",
        f"<p>Exported on {date.today().isoformat()} from the commit {escape(commit)}.</p>",
    ]
    if names:
        lines.append(
            f"<p><strong>Not committed:</strong> these documents contain changes that are not part "
            f"of this commit: {', '.join(names)}.</p>"
        )
    return title, "\n".join([*lines, "</div>"])


def meta_table(document: Document) -> str:
    rows = [
        f"<tr><th>{escape(key)}</th><td>{escape(shown(value))}</td></tr>"
        for key, value in document.meta.items()
    ]
    return "\n".join(['<table class="meta">', *rows, "</table>"])


def contents_entry(document: Document, sections: Sequence[tuple[str, str]]) -> str:
    """Return the entry of DOCUMENT in the table of contents.

    The sections of the entries of a register are left out, because they are always the same.
    """
    name = f"{document.title} ({shown(document.meta.get('id'))})"
    entry = f'<li><a href="#{document.anchor}">{escape(name)}</a>'
    if sections and not document.path.startswith("registers/"):
        links = [f'<li><a href="#{escape(anchor)}">{text}</a></li>' for anchor, text in sections]
        entry += "\n".join(["<ul>", *links, "</ul>"])
    return f"{entry}</li>"


def build(
    aims_dir: Path, documents: Sequence[Document], pandoc: Sequence[str], mermaidx: Sequence[str]
) -> str:
    """Return the HTML file with DOCUMENTS."""
    title, start = introduction(aims_dir, documents)

    def convert(document: Document) -> None:
        html = run_tool(pandoc, ("-f", "gfm", "-t", "html5"), document.body, document.path)
        document.html = html.decode("utf-8").replace("\r\n", "\n")
        document.ids = IdCollector(document.html).ids

    by_path = {document.path: document for document in documents}
    with ThreadPoolExecutor(PARALLEL) as pool:
        list(pool.map(convert, documents))
        converted = list(
            pool.map(lambda document: Converter(aims_dir, document, by_path, mermaidx), documents)
        )
    contents, parts = [], []
    for document, result in zip(documents, converted, strict=True):
        contents.append(contents_entry(document, result.sections))
        # The meta information follows the title of the document.
        heading, end, text = result.html.partition("</h1>")
        if not end:
            heading, text = "", result.html
        parts.append(
            f'<section class="document" id="{document.anchor}">\n'
            f"{heading}{end}\n{meta_table(document)}\n{text}</section>"
        )
    return "\n".join(
        [
            "<!DOCTYPE html>",
            '<html lang="en">',
            "<head>",
            '<meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width, initial-scale=1">',
            f"<title>{escape(title)}</title>",
            f"<style>\n{STYLE}</style>",
            "</head>",
            "<body>",
            start,
            "<h2>Contents</h2>",
            "<ul>",
            *contents,
            "</ul>",
            *parts,
            "</body>",
            "</html>",
            "",
        ]
    )


def write(output: Path, text: str) -> None:
    """Write OUTPUT completely or, after an error, not at all."""
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(f"{output.name}.tmp")
    try:
        temporary.write_text(text, encoding="utf-8", newline="\n")
        os.replace(temporary, output)
    finally:
        temporary.unlink(missing_ok=True)


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        prog="python3 scripts/export.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    result.add_argument("documents", nargs="*", metavar="FILE", help="a document to export")
    result.add_argument("--all", action="store_true", help="export the whole AIMS")
    result.add_argument(
        "--withdrawn", action="store_true", help="with --all: include withdrawn documents"
    )
    result.add_argument(
        "-o", "--output", metavar="FILE", help=f"the HTML file (default: {DEFAULT_OUTPUT})"
    )
    return result


def main(
    argv: list[str] | None = None,
    aims_dir: Path = AIMS_DIR,
    pandoc: Sequence[str] = PANDOC,
    mermaidx: Sequence[str] = MERMAIDX,
) -> int:
    options = parser()
    args = options.parse_args(argv)
    if args.all == bool(args.documents):
        options.error("name the documents to export, or use --all for the whole AIMS")
    if args.withdrawn and not args.all:
        options.error("--withdrawn needs --all; a document that is named is always exported")
    output = Path(args.output) if args.output else aims_dir / DEFAULT_OUTPUT
    if output.suffix.lower() not in (".html", ".htm"):
        options.error("the name of the output file must end with .html")
    try:
        paths = exportable(aims_dir) if args.all else selected(aims_dir, args.documents)
        documents = read_documents(aims_dir, paths, args.withdrawn or not args.all)
        write(output, build(aims_dir, documents, pandoc, mermaidx))
    except (ExportError, OSError, UnicodeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(f"{len(documents)} documents exported to {output}")
    return 0


if __name__ == "__main__":
    # Otherwise Windows uses its own encoding for pipes.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())
