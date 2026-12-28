# TASK-0059: Use only Python 3.12 in the automatic checks on all systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0059 |
| **Short description** | Use only Python 3.12 in the automatic checks on all systems |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The GitHub Actions workflow runs the checks on Linux, macOS and Windows, each with Python 3.12 and
the newest stable Python. That makes six jobs that test nearly the same, two of them on macOS. GitHub
sometimes has no free macOS runners: the macOS jobs of the run for commit `6cc1539` waited 15 minutes
and were cancelled without having started, so the whole run counted as failed. One Python version on
all systems makes the configuration simpler and the same everywhere, and needs only one macOS runner.

## Task description

Use only Python 3.12 on all systems in the automatic checks:

- **Workflow:** `.github/workflows/checks.yml` runs three jobs, one each on Linux, macOS and Windows,
  all with Python 3.12. Remove the version `3.x` and everything needed only for several versions, e.g.
  the matrix of Python versions. What the jobs run does not change: all checks on Linux and macOS, the
  unit tests on Windows.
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
- **Documents:** update the other places that name the versions of the automatic checks, e.g. the
  measure QA-15 in `aims-development/doc/qameasures.md`. Completed tasks are not changed.
- **GitLab:** TASK-0057 plans the same versions for GitLab as for GitHub. If it is still `open`,
  change its text to Python 3.12 only; if it is already implemented, change the GitLab pipeline
  accordingly.

Out of scope: the minimum version of Python for users and developers (3.12 or later), other checks on
Windows, and the version of Ruff.

## Acceptance criteria

- [ ] `.github/workflows/checks.yml` defines exactly three jobs, on Linux, macOS and Windows, all with
      Python 3.12, and no longer contains `3.x`.
- [ ] A run of the workflow on GitHub has finished successfully with these three jobs.
- [ ] `aims-development/doc/architecture.md` contains the decision with its reasons.
- [ ] No document in `aims-development/doc/` and no open task says any more that the automatic checks
      run with the newest Python (`grep -rn "newest" aims-development/doc aims-development/aitasks`).
- [ ] The automatic checks on GitLab (TASK-0057) use or plan only Python 3.12, too.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T15:05+0100 | open   | Task created  |
