# TASK-0013: Run all checks in GitHub Actions CI (QA measure M6)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0013 |
| **Short description** | Run all checks in GitHub Actions CI (QA measure M6) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007 |

## Motivation

In TASK-0007 the user decided the QA measure **M6 (CI on GitHub Actions)**, see
`doc/qameasures.md`. aica-ai-ms must run with Python 3.12 or later on macOS, Linux and Windows
(`doc/architecture.md`, topic 5), but so far the checks have only run on one developer's
macOS with the newest Python. A CI run on every push makes the checks independent of a single
machine (Compatibility and Reliability, both rated 4).

## Task description

Implement the QA measure M6 of `doc/qameasures.md` (measurement QA-15):

- Add a GitHub Actions workflow (`.github/workflows/`) that runs on every push and pull request:
  - `scripts/check.sh` on Linux and macOS, each with Python 3.12 and the newest stable Python,
    with Ruff installed in the version of `doc/developerInfrastructure.md`,
  - the unit tests (`python3 -m unittest`) on Windows.
- Prerequisite: the repository has a GitHub remote (see `README.md`). If it has none, ask the
  user to create it before starting, or set the task to `waiting`.
- Decide with the user how the skill `perform-qa-measurements` checks the result of the CI
  (e.g. the status of the last run on GitHub); if a tool is needed for this (e.g. the GitHub
  CLI `gh`), add it to `doc/developerInfrastructure.md` first.
- Document the CI in `doc/buildAndTest.md`, and set the row QA-15 in
  `skills/perform-qa-measurements/SKILL.md` to `active` with its command.

## Acceptance criteria

- [ ] The workflow runs `scripts/check.sh` on Linux and macOS with Python 3.12 and the newest
      stable Python, and the unit tests on Windows; a run on GitHub has passed.
- [ ] `doc/buildAndTest.md` describes the CI.
- [ ] The row QA-15 in the table of measurements of `skills/perform-qa-measurements/SKILL.md`
      has a command and the status `active`, and the skill runs it successfully.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
