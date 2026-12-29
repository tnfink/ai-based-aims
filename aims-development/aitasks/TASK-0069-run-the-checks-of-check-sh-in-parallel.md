# TASK-0069: Run the checks of check.sh in parallel

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0069 |
| **Short description** | Run the checks of check.sh in parallel |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

`aims-development/scripts/check.sh` runs all steps one after another. It is run before every commit, at the end
of every task and in the CI, and the unit tests alone take about 2.5 minutes, most of it for the tests that set up
an AIMS. A trial on 2026-12-29 ran the same tests and checks in independent parallel parts in 43 seconds (macOS,
12 processor cores). Shorter checks save waiting time for persons and the AI, and make it more likely that
they are run.

## Task description

- `aims-development/scripts/check.sh` runs its steps in parallel and splits the slow unit tests
  (`test_setup_aims.py`, `test_init_aims.py`) into several parts. In the trial, the test methods of
  `test_setup_aims.py` were distributed to four processes with the option `-k` of `unittest`, one of them only for
  the longest test, `test_sets_up_the_aims`.
- **Nothing is left out:** new tests and test files are included automatically. The script compares the number
  of the tests that ran with the number that `unittest` finds, and fails if they differ.
- **Same output and meaning:** one line per step (`OK` or `FAIL`) in the same order as today, then the output of
  every failed step, and exit code 1 if a step failed. An interrupted run leaves no processes and no temporary
  files behind.
- **Load:** the number of parallel processes depends on the number of processor cores, so that the computers of
  the CI with few cores are not overloaded. An option runs everything one after another, to find errors that
  only occur in parallel.
- **No new tool:** only Bash 3.2 or the Python standard library. If splitting the tests is simpler in a Python
  script, `check.sh` can call one.
- The setup tests call `check.sh` in the AIMS they have set up; avoid that this multiplies the processes.

Out of scope: changing or removing tests, and the steps of the CI on Windows.

## Acceptance criteria

- [ ] On a computer with at least 8 cores, `aims-development/scripts/check.sh` takes less than half the time it
      took before; both times are noted in this task.
- [ ] The number of unit tests that ran equals the number of an unsplit run, and a test shows that `check.sh`
      fails if a test is missing.
- [ ] Tests in `aims-development/scripts/test.sh` show that a failed step, also a failed part of the unit tests,
      is reported with its output and exit code 1, and that the order of the lines stays the same.
- [ ] The option for a run without parallel processes exists, is described in the help and is tested.
- [ ] An interrupted run leaves no processes and no temporary files behind.
- [ ] The CI run on Linux and macOS passes and is not slower than before.
- [ ] `aims-development/doc/buildAndTest.md` describes the new behavior.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-29T19:21+0100 | open   | Task created  |
