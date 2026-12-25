# TASK-0013: Run all checks in GitHub Actions CI (QA measure M6)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0013 |
| **Short description** | Run all checks in GitHub Actions CI (QA measure M6) |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0007, TASK-0031 |

## Motivation

In TASK-0007 the user decided the QA measure **M6 (CI on GitHub Actions)**, see
`doc/qameasures.md`. aica-ai-ms must run with Python 3.12 or later on macOS, Linux and Windows
(`doc/architecture.md`, topic 5), but so far the checks have only run on one developer's
macOS with the newest Python. A CI run on every push makes the checks independent of a single
machine (Compatibility and Reliability, both rated 4).

The AIMS template is hosted publicly on GitHub and contains tests, but these tests are not
executed there. The user wants a pipeline that executes all meaningful tests and QA measures
also on the central GitHub repository.

## Task description

Implement the QA measure M6 of `doc/qameasures.md` (measurement QA-15):

- Add a GitHub Actions workflow (`.github/workflows/`) that runs on every push and pull request:
  - `scripts/check.sh` on Linux and macOS, each with Python 3.12 and the newest stable Python,
    with Ruff installed in the version of `doc/developerInfrastructure.md`,
  - the unit tests (`python3 -m unittest`) on Windows, also with Python 3.12 and the newest
    stable Python (user decision, 2026-12-24).
- Add a `.gitattributes` file that forces LF line endings for all text files, also on Windows
  (user decision, 2026-12-24): Git for Windows usually converts files to CRLF, which can break
  the Bash hook `.githooks/pre-commit`. It is an AIMS file and stays in every AIMS.
- `.claude/skills` must be checked out as a real symbolic link on Windows, too (see
  `doc/developerInfrastructure.md`); a unit test checks this.
- "Newest stable Python" means the newest release at the time of the run, without
  pre-releases, not a fixed version number in the workflow.
- Document the GitHub Actions the workflow uses (e.g. `actions/checkout`,
  `actions/setup-python`) in `doc/developerInfrastructure.md`, in a section of their own,
  because developers do not install them. Use as few as possible, in stable releases.
- The workflow only runs checks: give it read-only access to the repository
  (`permissions: contents: read`).
- The workflow is an **AIMS file** (terms: `doc/architecture.md`, "Terms"; user decision,
  2026-12-24): it stays in every AIMS, because `scripts/check.sh` is also useful there, so do
  not add it to `TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`. An organization that
  does not use GitHub can delete it. Record this decision in `doc/architecture.md`. The
  workflow must therefore also work in an AIMS after the initialization and the setup, i.e.
  not depend on template-only files or on `setup/`.
- The GitHub repository exists: https://github.com/tnfink/ai-based-aims (remote `origin`).
  Pushing the workflow to it needs the user's consent; until a run has passed there, set the
  task to `waiting` if the push is still to be done.
- The skill `perform-qa-measurements` checks the result of the CI with the GitHub CLI `gh`
  (user decision, 2026-12-24): the last run of the workflow on the main branch must have
  passed. Report which commit it ran for, as local commits may not be pushed yet. Add `gh` to
  `doc/developerInfrastructure.md` first, as an optional tool; without it, the measurement is
  *not run*. Alternatives discussed: the GitHub web API (needs an access token for private
  repositories), a manual check.
- Document the CI in `doc/buildAndTest.md`, and set the row QA-15 in
  `skills/perform-qa-measurements/SKILL.md` to `active` with its command. The skill stays in
  every AIMS, too: the command must use the remote of the current repository, not the URL of
  the AIMS template, and the measurement is *not run* if the repository is not on GitHub.
- Adapt the description of QA-15 in `doc/qameasures.md` (it names neither pull requests nor
  the Python versions on Windows).

## Acceptance criteria

- [x] The workflow runs `scripts/check.sh` on Linux and macOS with Python 3.12 and the newest
      stable Python, and the unit tests on Windows with the same two versions; a run on GitHub
      has passed (https://github.com/tnfink/ai-based-aims/actions/runs/51792642197, `22a8a38`).
- [x] `.gitattributes` forces LF line endings: `git check-attr eol -- .githooks/pre-commit`
      reports `lf`.
- [x] The workflow runs on every push and pull request and has only read access to the
      repository contents.
- [x] The workflow is not in `TEMPLATE_ONLY_FILES` and does not refer to template-only files or
      `setup/`; `doc/architecture.md` records that it stays in every AIMS.
- [x] `doc/buildAndTest.md` describes the CI, including that an organization without GitHub can
      delete the workflow.
- [x] The row QA-15 in the table of measurements of `skills/perform-qa-measurements/SKILL.md`
      has a command and the status `active`, the skill runs it successfully, and the command
      does not contain the URL or name of the template's GitHub repository.
- [x] `doc/developerInfrastructure.md` lists the GitHub Actions the workflow uses, and `gh`
      as an optional tool.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
| 2026-12-24T16:46+0100 | in-work | Implementation started |
| 2026-12-25T15:26+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
