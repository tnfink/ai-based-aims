"""Criteria of the process AI impact assessment: what is derived from the text of an assessment.

The rules are described in PROCESS. scripts/registers.py creates and checks the assessments,
scripts/impacts.py records their evaluation.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

PROCESS = "processes/ai-impact-assessment/ai-impact-assessment.md"
INTERVAL_KEY = "assessment_months"
NOT_ACCEPTABLE = "not acceptable"
RESULTS = ("acceptable", "acceptable with measures", NOT_ACCEPTABLE)
QUESTIONS = "Short questions"
CONSEQUENCES = "Negative consequences"
# The texts of the template in sections that must be filled in: always, or for a full assessment.
OPEN = "Not known yet."
NOT_ASSESSED = "Not assessed."
CELLS = re.compile(r"(?<!\\)\|")


class AssessmentError(Exception):
    """The text of an assessment is not complete or not valid."""


@dataclass(frozen=True)
class Assessment:
    """What follows from the text: the highest number, how many are 2 or 3, and the risks."""

    rating: str
    severe: int
    risks: list[str]


def table(body: str, heading: str) -> list[list[str]]:
    """Return the cells of the rows of the first table in the section HEADING of BODY."""
    section = re.search(rf"^#+ {re.escape(heading)}$(.*?)(?=^#|\Z)", body, re.M | re.S)
    if not section:
        raise AssessmentError(f'the section "{heading}" is missing')
    lines = [line.strip() for line in section[1].splitlines() if line.startswith("|")]
    if len(lines) < 2:
        raise AssessmentError(f'the section "{heading}" contains no table')
    return [[cell.strip() for cell in CELLS.split(line)[1:-1]] for line in lines[2:]]


def is_full(body: str) -> bool:
    """Return whether a full assessment is needed: at least one short question is a "yes"."""
    rows = table(body, QUESTIONS)
    if not rows:
        raise AssessmentError("there are no short questions")
    for row in rows:
        if len(row) != 3 or row[1] not in ("yes", "no") or not row[2]:
            raise AssessmentError(f"the answer is not 'yes' or 'no' with a reason: {row[0]}")
    return any(row[1] == "yes" for row in rows)


def assess(body: str) -> Assessment:
    """Return what follows from the text BODY of an assessment, which must be complete."""
    full = is_full(body)
    if OPEN in body:
        raise AssessmentError(f"a section is still '{OPEN}'")
    rows = table(body, CONSEQUENCES)
    if full and (NOT_ASSESSED in body or not rows):
        raise AssessmentError(
            "a short question is answered with 'yes': the full assessment is needed, with all "
            "sections and at least one negative consequence"
        )
    risks: list[str] = []
    for row in rows:
        if len(row) != 4 or row[2] not in ("1", "2", "3"):
            raise AssessmentError(f"the damage of a consequence is not 1, 2 or 3: {row[0]}")
        named = [risk.strip() for risk in row[3].split(",") if risk.strip()]
        if row[2] != "1" and not named:
            raise AssessmentError(f"a consequence with 2 or 3 names no risk: {row[0]}")
        risks += [risk for risk in named if risk not in risks]
    numbers = [row[2] for row in rows]
    return Assessment(max(numbers, default="1"), len(numbers) - numbers.count("1"), risks)
