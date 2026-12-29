"""Risk criteria of the process AI risk management: how the class of a risk is derived.

The criteria are described in PROCESS; its front matter contains the interval of the evaluations for
every class. scripts/registers.py creates and checks risks, scripts/risks.py evaluates them.
"""

from __future__ import annotations

from frontmatter import Value

PROCESS = "processes/ai-risk-management/ai-risk-management.md"
NUMBERS = ("1", "2", "3")
CLASSES = ("low", "medium", "high")
HANDLINGS = ("mitigate", "avoid", "transfer", "accept")
# What a risk concerns: at least one AI system, or the AIMS itself.
CONCERNS = ("AI systems", "AIMS")


def score(probability: Value | None, damage: Value | None) -> int:
    """Return probability times damage, or 0 if one of them is not a number from 1 to 3."""
    if probability not in NUMBERS or damage not in NUMBERS:
        return 0
    return int(probability) * int(damage)


def risk_class(probability: Value | None, damage: Value | None) -> str:
    """Return the class of a risk, or an empty string if a number is invalid."""
    value = score(probability, damage)
    if not value:
        return ""
    return "low" if value <= 2 else "medium" if value <= 4 else "high"


def approvers(class_name: str, handling: Value | None) -> list[str]:
    """Return the roles that must approve a risk: all of them, not only one."""
    accepted = class_name == "high" and handling == "accept"
    return ["Risk owner", "Top management"] if accepted else ["Risk owner"]


def derived_values(data: dict[str, Value]) -> dict[str, Value]:
    """Return the values of a risk that are never entered by hand."""
    name = risk_class(data.get("probability"), data.get("damage"))
    return {"risk_class": name, "approvers": approvers(name, data.get("handling"))} if name else {}


def interval_key(class_name: str) -> str:
    """Return the key in the front matter of PROCESS with the interval of CLASS_NAME in months."""
    return f"evaluation_months_{class_name}"
