# TASK-0069: Run the checks of check.sh in parallel

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0069 |
| **Short description** | Run the checks of check.sh in parallel |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

`aims-development/scripts/check.sh` runs all steps one after another. It is run before every commit, at the end
of every task and in the CI. Shorter checks save waiting time for persons and the AI, and make it more likely
that they are run.

**Measured on 2026-12-29** (macOS, 12 processor cores), one step after another, 176 seconds in total:

| Step | Seconds |
|------|---------|
| Unit tests (217) | 153 |
| Tests of the scripts | 16 |
| Consistency checks | 4 |
| Diagrams | 3 |
| State of the AIMS, lint, format | less than 1 each |

Four unit tests take 117 of the 153 seconds, because each of them runs the whole `check.sh` in an AIMS it has set
up: `test_sets_up_the_aims` (34), `test_sets_up_an_aims_without_a_git_server` (29),
`test_offers_a_task_for_checks_on_another_git_server` (29) and `test_initializes_the_aims` (26). The longest one is
the lower limit for a parallel run. In the CI, the step with `check.sh` took 134 seconds on macOS and 97 seconds
on Linux.

**Trial:** a queue started the four long tests first and ran all 217 tests and all steps without an error, in 93
seconds with 3 processes, 56 with 6 and 68 with 12. More processes than 6 did not help. Another session may
have used the computer at the same time, so the times are not exact.

## Task description

- `aims-development/scripts/check.sh` runs its steps in parallel and splits the slow unit tests
  (`test_setup_aims.py`, `test_init_aims.py`) into several parts.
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

**Decisions of the user** (2026-12-30):

1. A new Python script, `aims-development/scripts/run_tests.py` (standard library only), runs the unit tests in
   parallel. `check.sh` runs it at the same time as the other steps, which run one after another.
2. Each test that sets up a copy of the template runs on its own and starts first; all other tests are grouped
   by test class. There is no list of names.
3. The number of parallel processes is the number of processor cores, but at most 6.
4. `check.sh --serial` runs everything one after another.
5. Inside the tests, `check.sh` always runs without parallel processes: `run_tests.py` passes this on with an
   environment variable, so the tests do not change.
6. After an interruption with Ctrl-C, all processes have ended and the temporary files are gone within 5 seconds.

Out of scope: changing or removing tests, and the steps of the CI on Windows.

## Acceptance criteria

- [x] On a computer with at least 8 cores, `aims-development/scripts/check.sh` takes less than half the time of
      a run one after another on the same computer; both times are noted in this task.
      Result (2026-12-30, macOS, 12 cores): 53 seconds in parallel, 192 seconds with `--serial`.
- [x] The number of unit tests that ran equals the number of an unsplit run, and a test shows that `check.sh`
      fails if a test is missing. Result: 218 tests in both runs.
- [x] Tests in `aims-development/scripts/test.sh` show that a failed step, also a failed part of the unit tests,
      is reported with its output and exit code 1, and that the order of the lines stays the same.
- [x] The option `--serial` for a run without parallel processes exists, is described in the help and is tested.
- [x] A test shows that a run interrupted with Ctrl-C leaves no processes and no temporary files behind after 5
      seconds.
- [x] The CI run on Linux and macOS passes, and its step with `check.sh` is not slower than before (134 and 97
      seconds). This needs a push by the user's decision.
      Result (commit `c732b06`): passed, 112 seconds on macOS and 53 on Linux.
- [x] `aims-development/doc/buildAndTest.md` describes the new behavior.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-29T19:21+0100 | open   | Task created  |
| 2026-12-30T08:23+0100 | in-work | Implementation started |
| 2026-12-30T08:32+0100 | waiting | Waiting for the CI run on Linux and macOS, which needs a push by the user |
| 2026-12-30T08:38+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
