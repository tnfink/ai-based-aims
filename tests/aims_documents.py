"""Helpers of the tests that check the AIMS documents in the main directory of the repository."""

from pathlib import Path

import reports

REPO_DIR = Path(__file__).resolve().parent.parent
# Git-ignored files with front matter that belong to a developer, not to the AIMS.
LOCAL_FILES = {"local-settings.md"}


def aims_documents() -> list[Path]:
    """Return all Markdown files of the AIMS: the same files the report runner reads.

    The development material (EXCLUDED_DIRS of scripts/reports.py, e.g. aitasks/, doc/,
    setup/, tests/) and the developer's local files are not part of the AIMS.
    """
    return [
        REPO_DIR / path
        for path in reports.input_files(REPO_DIR, "**/*.md")
        if path not in LOCAL_FILES
    ]
