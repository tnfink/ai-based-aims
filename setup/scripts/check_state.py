#!/usr/bin/env python3
"""Check the state of the AIMS and what this state requires (QA-16).

Usage:
    python3 setup/scripts/check_state.py

The state is the front matter key aims_state of AGENTS.md; the states and their checks are
described in doc/architecture.md, topic 1. scripts/check.sh runs this script as long as it
exists: it is a setup file and is removed with setup/ at the end of the setup, because an
operational AIMS never returns to an earlier state.

Prints the findings and exits with 1 if there are any. Does not change any file.
"""

from __future__ import annotations

import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_DIR / "scripts"))

from frontmatter import FrontMatterError, read  # noqa: E402 (needs the path set above)
from init_aims import STARTER_DIR, STARTER_FILES  # noqa: E402

# The files that must exist in setup/ until the end of the setup.
SETUP_FILES = (
    "setup/scripts/check_state.py",
    "setup/scripts/init_aims.py",
    *(f"{STARTER_DIR}/{name}" for name in STARTER_FILES),
)


def check_setup_complete(aims_dir: Path) -> list[str]:
    """Return a finding for every missing setup file."""
    return [f"missing: {name}" for name in SETUP_FILES if not (aims_dir / name).is_file()]


# The checks of every state. TASK-0032 adds those of in-setup and operational.
CHECKS = {
    "template-development": [check_setup_complete],
    "initialized": [check_setup_complete],
    "in-setup": [],
    "operational": [],
}


def check(aims_dir: Path) -> tuple[str, list[str]]:
    """Return the state of the AIMS in AIMS_DIR and the findings."""
    try:
        state = read(aims_dir / "AGENTS.md")[0].get("aims_state")
    except (OSError, FrontMatterError) as error:
        return "unknown", [str(error)]
    if not state:
        return "unknown", ["AGENTS.md: the front matter key 'aims_state' is missing or empty"]
    if not isinstance(state, str) or state not in CHECKS:
        return str(state), [f"AGENTS.md: unknown state '{state}' (known: {', '.join(CHECKS)})"]
    return state, [finding for run in CHECKS[state] for finding in run(aims_dir)]


def main() -> int:
    state, findings = check(REPO_DIR)
    print(f"State of the AIMS: {state}")
    for finding in findings:
        print(f"  {finding}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
