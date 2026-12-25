"""Reader for the front matter subset used by the AIMS documents of aica-ai-ms.

A document starts with a front matter between two lines containing only ``---``. Inside, only
these lines are allowed (see aims-development/doc/architecture.md, topic 3):

- ``key: value``: a flat string value (may be empty),
- ``key: [a, b]``: a list of strings,
- empty lines.

Everything else (indentation, nested structures, quotes spanning lines, duplicate keys) is
rejected with a FrontMatterError.
"""

from __future__ import annotations

import re
from pathlib import Path

DELIMITER = "---"
KEY_PATTERN = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")

Value = str | list[str]


class FrontMatterError(ValueError):
    """The front matter is missing or outside the allowed subset."""


def parse(text: str, source: str = "<text>") -> tuple[dict[str, Value], str]:
    """Split TEXT into its front matter (as a dict) and the remaining body."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != DELIMITER:
        raise FrontMatterError(f"{source}: missing front matter (first line must be '---')")

    data: dict[str, Value] = {}
    for number, raw in enumerate(lines[1:], start=2):
        line = raw.rstrip("\r\n")
        if line == DELIMITER:
            return data, "".join(lines[number:])
        if not line.strip():
            continue
        key, value = _parse_line(line, source, number)
        if key in data:
            raise FrontMatterError(f"{source}:{number}: duplicate key '{key}'")
        data[key] = value

    raise FrontMatterError(f"{source}: front matter is not closed by a '---' line")


def read(path: Path) -> tuple[dict[str, Value], str]:
    """Read the file PATH and return its front matter and body."""
    return parse(path.read_text(encoding="utf-8"), str(path))


def _parse_line(line: str, source: str, number: int) -> tuple[str, Value]:
    if line[0].isspace():
        raise FrontMatterError(f"{source}:{number}: indentation is not allowed: '{line}'")
    key, separator, rest = line.partition(":")
    if not separator or not KEY_PATTERN.match(key):
        raise FrontMatterError(f"{source}:{number}: expected 'key: value': '{line}'")
    if rest and not rest.startswith(" "):
        raise FrontMatterError(f"{source}:{number}: expected a space after ':': '{line}'")
    value = rest.strip()
    if value.startswith("["):
        return key, _parse_list(value, source, number)
    if value[:1] in ("{", "|", ">", "&", "*", "!"):
        raise FrontMatterError(f"{source}:{number}: value outside the allowed subset: '{line}'")
    return key, value


def _parse_list(value: str, source: str, number: int) -> list[str]:
    if not value.endswith("]"):
        raise FrontMatterError(f"{source}:{number}: list must end with ']': '{value}'")
    inner = value[1:-1].strip()
    if not inner:
        return []
    items = [item.strip() for item in inner.split(",")]
    for item in items:
        if not item or any(char in item for char in "[]{}"):
            raise FrontMatterError(f"{source}:{number}: invalid list item in '{value}'")
    return items
