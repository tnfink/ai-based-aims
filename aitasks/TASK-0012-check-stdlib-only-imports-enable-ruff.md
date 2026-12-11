# TASK-0012: Check stdlib-only imports, enable Ruff security rules (M4, M5)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0012 |
| **Short description** | Check stdlib-only imports, enable Ruff security rules (M4, M5) |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007 |

## Motivation

In TASK-0007 the user decided the QA measures **M4 (standard-library-only check)** and **M5
(security rules in Ruff)**, see `doc/qameasures.md`. The architecture requires Python with the
standard library only (`doc/architecture.md`, topic 5), which keeps the tools minimal
(Compatibility, rated 4), and the usual security requirements apply (Security, rated 3).

## Task description

Implement the QA measures M4 and M5 of `doc/qameasures.md` (measurements QA-13 and QA-14):

- **M4:** add the test module `tests/test_stdlib_only.py` (`unittest`). It parses every Python
  file in `generator/`, `aims-template/` and `tests/` with the module `ast` and fails if a
  module outside `sys.stdlib_module_names` is imported. Allowed are the project's own package
  `generator` and relative imports (`from . import ...`); `__future__` is part of the standard
  library. Put the check into a function that takes a file, so that a test case can show that
  it reports a file with a non-standard import (e.g. `import yaml` in a temporary file).
  `aims-template/` contains no Python files yet; the check must include them once they exist.
  Extend the description of M4 in `doc/qameasures.md` by `tests/` (decided by the user in
  `improve-task`).
- **M5:** enable Ruff's security rules (`S`) in `ruff.toml`. Fix the findings, or suppress a
  finding only with a comment that gives the reason (e.g. `subprocess` calls of `git` with
  fixed arguments); tests may be excluded from rules that do not apply to them (e.g. `S101`).
  When this task was reviewed, `ruff check --select S` reported S603 and S607 for the `git`
  calls in `generator/__main__.py` and `tests/test_generator.py`.
- Set the rows QA-13 and QA-14 in `skills/perform-qa-measurements/SKILL.md` to `active` with
  their commands: QA-13 `python3 -m unittest tests.test_stdlib_only` (also part of QA-7),
  QA-14 `ruff check` (the `S` rules are part of QA-8).
- Update the documentation that describes the Ruff rules or the checks, e.g. the Lint row in
  `doc/buildAndTest.md`.

## Acceptance criteria

- [x] `tests/test_stdlib_only.py` checks all Python files in `generator/`, `aims-template/` and
      `tests/`; a test case shows that the check reports a file importing a module outside the
      standard library, and the test passes for the current code.
- [x] `doc/qameasures.md` lists `tests/` in the description of M4.
- [x] `ruff.toml` enables the rules `S`; `ruff check` passes, and every suppressed finding (an
      inline `# noqa` or a per-file ignore) has a comment with its reason.
- [x] The rows QA-13 and QA-14 in the table of measurements of
      `skills/perform-qa-measurements/SKILL.md` have a command and the status `active`, and
      both commands exit with code 0.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
| 2026-11-26T09:26+0100 | in-work | Implementation started |
| 2026-11-26T09:27+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
