# TASK-0012: Check stdlib-only imports, enable Ruff security rules (M4, M5)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0012 |
| **Short description** | Check stdlib-only imports, enable Ruff security rules (M4, M5) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007 |

## Motivation

In TASK-0007 the user decided the QA measures **M4 (standard-library-only check)** and **M5
(security rules in Ruff)**, see `doc/qameasures.md`. The architecture requires Python with the
standard library only (`doc/architecture.md`, topic 5), which keeps the tools minimal
(Compatibility, rated 4), and the usual security requirements apply (Security, rated 3).

## Task description

Implement the QA measures M4 and M5 of `doc/qameasures.md` (measurements QA-13 and QA-14):

- **M4:** add a `unittest` test that parses every Python file in `generator/` and in
  `aims-template/` (e.g. with the module `ast`) and fails if a module outside
  `sys.stdlib_module_names` is imported, except the project's own package `generator`.
- **M5:** enable Ruff's security rules (`S`) in `ruff.toml`. Fix the findings, or suppress a
  finding only with a comment that gives the reason (e.g. `subprocess` calls of `git` with
  fixed arguments); tests may be excluded from rules that do not apply to them (e.g. `S101`).
- Set the rows QA-13 and QA-14 in `skills/perform-qa-measurements/SKILL.md` to `active` with
  their commands.

## Acceptance criteria

- [ ] A test fails for a Python file that imports a module outside the standard library
      (shown by a test case) and passes for the current code.
- [ ] `ruff.toml` enables the rules `S`; `ruff check` passes, and every suppressed finding has
      a comment with its reason.
- [ ] The rows QA-13 and QA-14 in the table of measurements of
      `skills/perform-qa-measurements/SKILL.md` have a command and the status `active`, and the
      skill runs them successfully.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
