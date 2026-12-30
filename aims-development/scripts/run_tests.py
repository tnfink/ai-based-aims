#!/usr/bin/env python3
"""Runs all unit tests in several processes at the same time.

Usage (from any directory):

    python3 aims-development/scripts/run_tests.py JOBS

JOBS is the number of processes that run at the same time. aims-development/scripts/check.sh
calls this script; to run single tests, use unittest directly
(aims-development/doc/buildAndTest.md).

The script runs the tests that "python3 -m unittest discover" finds, so new tests are included
automatically. The tests of one class run in one process. Every test of a class with the attribute
`run_alone = True` runs in a process of its own; these tests are slow and start first. The
script prints the output of every process with a failed test and a summary.

Exit codes: 0 all tests ran and passed, 1 a test failed or did not run, 2 wrong arguments,
130 interrupted.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import unittest
from collections.abc import Iterator, Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent.parent
DEV_DIR = "aims-development"
# Like "python3 -m unittest", with the package `tests` on the path. PYTHONPATH would also affect the
# processes that the tests start.
RUN_TESTS = f"import sys, unittest; sys.path.insert(0, {DEV_DIR!r}); unittest.main(module=None)"
# A check.sh that is called by a test then starts no parallel processes.
SERIAL = {"AIMS_CHECK_SERIAL": "1"}


def flatten(suite: unittest.TestSuite) -> Iterator[unittest.TestCase]:
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            yield from flatten(test)
        else:
            yield test


def split(tests: Sequence[unittest.TestCase]) -> list[list[str]]:
    """Return the names of the tests of each process, in the order in which they start."""
    alone, classes = [], {}
    for test in tests:
        if getattr(test, "run_alone", False):
            alone.append([test.id()])
        else:
            classes.setdefault(type(test), []).append(test.id())
    return alone + list(classes.values())


def run(names: Sequence[str]) -> tuple[bool, int, str]:
    """Run the tests; return whether they passed, how many ran, and the output."""
    # S603: runs this Python with the names of the tests and without a shell.
    result = subprocess.run(  # noqa: S603
        [sys.executable, "-c", RUN_TESTS, *names],
        cwd=REPO_DIR,
        env=os.environ | SERIAL,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
    )
    counts = re.findall(r"^Ran (\d+) tests? in ", result.stdout, re.MULTILINE)
    return result.returncode == 0, int(counts[-1]) if counts else 0, result.stdout


def main(args: Sequence[str]) -> int:
    if len(args) != 1 or not args[0].isdecimal() or int(args[0]) < 1:
        print(__doc__, file=sys.stderr)
        return 2
    os.chdir(REPO_DIR)
    loader = unittest.TestLoader()
    tests = list(flatten(loader.discover(f"{DEV_DIR}/tests", top_level_dir=DEV_DIR)))
    if loader.errors:
        print("\n".join(loader.errors))
        return 1

    parts = split(tests)
    pool = ThreadPoolExecutor(int(args[0]))
    try:
        results = list(pool.map(run, parts))
    except KeyboardInterrupt:
        # Ctrl-C also reaches the running processes; the others must not start any more.
        pool.shutdown(cancel_futures=True)
        return 130

    for passed, _, output in results:
        if not passed:
            print(output)
    failed = sum(not passed for passed, _, _ in results)
    ran = sum(count for _, count, _ in results)
    print(f"Ran {ran} of {len(tests)} tests in {len(parts)} processes, {failed} processes failed.")
    for names, (_, count, _) in zip(parts, results, strict=True):
        if count != len(names):
            print(f"Ran {count} instead of {len(names)} tests: {', '.join(names)}")
    return 1 if failed or ran != len(tests) or not tests else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
