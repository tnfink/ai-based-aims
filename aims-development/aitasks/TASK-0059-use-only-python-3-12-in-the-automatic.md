# TASK-0059: Use only Python 3.12 in the automatic checks on all systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0059 |
| **Short description** | Use only Python 3.12 in the automatic checks on all systems |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The GitHub Actions workflow runs the checks on Linux, macOS and Windows, each with Python 3.12 and
the newest stable Python. That makes six jobs that test nearly the same, two of them on macOS. GitHub
sometimes has no free macOS runners: in the run for commit `6cc1539`, both macOS jobs waited 15 minutes
and were cancelled without having started, and one of them again after a restart, so the whole run
counted as failed. One Python version on
all systems makes the configuration simpler and the same everywhere, and needs only one macOS runner.

## Task description

Use only Python 3.12 on all systems in the automatic checks:

- **Workflow:** `.github/workflows/checks.yml` runs three jobs, one each on Linux, macOS and Windows,
  all with Python 3.12. Remove the version `3.x`, its comment and the matrix of Python versions; the
  matrix of Linux and macOS stays. Define the version only once, in the variable `PYTHON_VERSION`
  next to `RUFF_VERSION`, with a comment that it is the minimum version of
  `aims-development/doc/developerInfrastructure.md`. The names of the jobs no longer contain the
  version, because GitHub does not allow such variables there. What the jobs run does not change: all
  checks on Linux and macOS, the unit tests on Windows.
- **Decision:** record in `aims-development/doc/architecture.md`, topic 10, that this replaces the
  earlier decision (TASK-0013), with its reasons:
  - 3.12 is the minimum version (topic 5), so the checks show whether something newer is used by
    mistake.
  - The minimum version stays 3.12: a newer one offers nothing that the scripts need, but Ubuntu 24.04
    LTS and Debian 13 come with older versions than 3.14.
  - Accepted disadvantage: problems that occur only with a newer Python are no longer found by the
    automatic checks, only by developers who use a newer version on their computer.
  - Discussed: the newest version on Linux and Windows only (different configurations); 3.14 as
    minimum version.
- **Documents:** update the places that name the versions of the automatic checks:
  - `aims-development/doc/buildAndTest.md`, section "Checks on GitHub (CI)": the table
  - `aims-development/doc/architecture.md`, topic 10: the entry "CI"
  - `aims-development/doc/qameasures.md`: the measure QA-15

  Completed tasks are not changed. The documents in `setup/`, the policies and the skill
  `perform-qa-measurements` name no versions and do not change.
- **GitLab:** TASK-0057 plans the same versions for GitLab as for GitHub, in its task description
  ("Python 3.12 and the newest stable Python") and in an acceptance criterion ("with both Python
  versions"). If it is still `open`, change both passages to Python 3.12 only and leave the rest of
  its text as it is; another session may be working on this file. If it is already in work or done,
  tell the user, and change the GitLab pipeline and its documents accordingly.

Out of scope: the minimum version of Python for users and developers (3.12 or later), other checks on
Windows, and the version of Ruff.

## Acceptance criteria

- [x] `.github/workflows/checks.yml` defines exactly three jobs, on Linux, macOS and Windows, all with
      the Python version of the variable `PYTHON_VERSION`, which is `3.12`;
      `grep -n "3\.x" .github/workflows/checks.yml` finds nothing.
- [x] A run of the workflow on GitHub after the push consists of these three jobs, and all of them have
      passed. If GitHub has no free macOS runner, restart the cancelled job; the task stays `waiting`
      until it has passed.
      *Result:* passed on all three systems, see the
      [run for commit `2bc2d5b`](https://github.com/tnfink/ai-based-aims/actions/runs/52326937293).
- [x] `aims-development/doc/architecture.md`, topic 10, contains the new decision with its reasons, the
      accepted disadvantage and the discussed alternatives.
- [x] `grep -rn "newest stable" .github aims-development/doc` finds nothing, and the three documents
      named above state Python 3.12 for all systems.
- [x] TASK-0057, or the GitLab pipeline if it already exists, uses only Python 3.12.
      *Result:* no change needed. TASK-0057 was rewritten on 2026-12-28 (commit `a57a362`): it contains
      no pipeline any more and refers to the versions of
      `aims-development/doc/developerInfrastructure.md`.
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T15:05+0100 | open   | Task created  |
| 2026-12-28T15:15+0100 | in-work | Implementation started |
| 2026-12-28T15:17+0100 | waiting | Waiting for the GitHub Actions run with the three jobs after the push |
| 2026-12-28T16:47+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
