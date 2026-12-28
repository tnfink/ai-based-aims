"""Forms the short names in the file names of the register entries and the issues.

Such a file is called <ID>-<short name>.md. The ID identifies the file; the short name only helps
people to recognize it and does not change when the title is changed later.
"""

from __future__ import annotations

import re
import unicodedata

SLUG_LENGTH = 40
# Letters that Unicode does not split into a letter and an accent, and the German umlauts.
LETTERS = str.maketrans(
    {
        **{"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss", "æ": "ae", "œ": "oe", "þ": "th"},
        **{"ø": "o", "ł": "l", "đ": "d", "ð": "d", "ħ": "h", "ı": "i"},
    }
)


def slug(title: str) -> str:
    """Return TITLE as a part of a file name, cut at a word; empty if no letter or digit is left."""
    # NFC joins umlauts that are stored as two characters, so that LETTERS finds them.
    text = unicodedata.normalize("NFC", title.lower()).translate(LETTERS)
    letters = (c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))
    text = re.sub(r"[^a-z0-9]+", "-", "".join(letters)).strip("-")
    if len(text) <= SLUG_LENGTH:
        return text
    head, _, _ = text[: SLUG_LENGTH + 1].rpartition("-")
    return head or text[:SLUG_LENGTH]
