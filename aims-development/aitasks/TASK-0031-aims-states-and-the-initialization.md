# TASK-0031: AIMS states and the initialization script

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0031 |
| **Short description** | AIMS states and the initialization script |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0029, TASK-0030 |

## Motivation

An organization creates its AIMS by cloning the template; right after the clone, an
initialization script removes the template-only files, wipes the Git history and the
link to the origin, and sets the state `initialized` (`doc/architecture.md`, topics 1 and 9,
TASK-0029). The states make sure that the AI and the checks behave correctly in the template
development, the setup and the operation.

## Task description

- **States:** the front matter key `aims_state` of `AGENTS.md` (values
  `template-development`, `initialized`, `in-setup`, `operational`; topic 1). Add a check, run
  by `scripts/check.sh`, that reads the state and applies the checks of the table in topic 1 for
  `template-development` and `initialized` (the checks for `in-setup` and `operational` are
  added by TASK-0032). In this task, `setup/` is complete if `setup/scripts/init_aims.py` and
  the starter versions (see below) exist; TASK-0032 adds the setup skill and the setup tasks.
  An unknown or missing state is an error. The state check does not look for template-only
  files, because the organization may add files with the same paths (e.g. its own `LICENSE`
  or `TASK-0001`). *Decided by the user:* a script that is a setup file
  (`setup/scripts/check_state.py`), removed with `setup/` by the final setup task, because an
  operational AIMS cannot go back to an earlier state. Propose the form of the check (e.g. a Python script in `scripts/` or part
  of the unit tests) to the user.
- **Template-only files:** the constant `TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`
  lists the files and directories the initialization script removes or replaces (topic 1,
  e.g. the development tasks in `aitasks/`, `LICENSE`, `doc/context.md`,
  `doc/architecture.md`, `doc/qualityobjectives.md`, the tests of the template, including the
  tests of the initialization script); propose the complete list to the user. The development
  tasks are given as a pattern (e.g. `aitasks/TASK-*.md`), so that new tasks are covered and
  `aitasks/` itself stays. A test checks that every entry matches at least one existing path
  in the state `template-development`.
- **Starter versions:** `doc/context.md`, `doc/architecture.md` and `doc/qualityobjectives.md`
  are replaced by short starter versions for the organization's AIMS, so that the references
  to these files in the AIMS files stay valid. Propose their content and their place in
  `setup/` to the user.
- **Initialization script** `setup/scripts/init_aims.py` (Python 3.12, standard library only;
  ported from `scripts/init-project.sh` of https://github.com/tnfink/ai-assisted-project-template,
  default mode only, no options), as decided in topic 9:
  1. refuses to run, without changing anything, unless the state is `template-development`,
     the working tree has no uncommitted changes, and a Git name and email are set outside
     the configuration of this repository (which is deleted in step 5);
  2. asks for one explicit confirmation, which shows the number of commits to be deleted. It
     reads the answer from standard input, with or without a terminal, and aborts without
     changing anything on every answer but `yes`, also on empty input;
  3. removes the template-only files, or replaces them by their starter versions, verifies
     this, and rewrites `README.md` (a short README of the AIMS) and the section "About this
     project" of `AGENTS.md`;
  4. sets the state to `initialized`;
  5. deletes the complete Git history and all remotes, creates a new repository, activates
     the Git hooks and makes one initial commit;
  6. prints the next steps (`git remote add origin <URL>`, start the setup with the AI).
- **Rules in `AGENTS.md`:** add the rule to run the initialization script only when the user
  explicitly asks to create an AIMS from the template. The rule that development tasks may
  change the content of `setup/` only in the state `template-development` is already there
  (section "Conventions for development"); keep it.
- **Existing checks cover `setup/`:** add `setup` to `EXCLUDED_DIRS` in `scripts/reports.py`
  (left to this task by TASK-0030) and `setup/scripts/` to the standard-library-only check
  `tests/test_stdlib_only.py` (QA-13), and adapt their tests.
- **Tests** in `tests/`, each on a temporary copy of the repository: the script refuses a
  state other than `template-development`, uncommitted changes and a missing Git name or
  email; it aborts on empty input and on an answer other than `yes`; in all these cases
  nothing is changed. Otherwise it produces a repository with exactly one commit, no remotes,
  the state `initialized`, no template-only files except the starter versions, and a passing
  `scripts/check.sh`.
- Document the initialization and the states in `doc/buildAndTest.md` and the new checks in
  `doc/qameasures.md` and the skill `perform-qa-measurements`. Add `setup/` to the repository
  layouts in `AGENTS.md` and `README.md`, and update the notes that the states and the
  initialization script are not implemented yet (`README.md`, `AGENTS.md`, `doc/context.md`,
  `doc/buildAndTest.md`, `doc/architecture.md`, topic 1).
- Out of scope: the setup skill, the setup tasks and the states `in-setup` and
  `operational` (TASK-0032).

## Acceptance criteria

- [x] A check run by `scripts/check.sh` verifies the state and its checks for
      `template-development` and `initialized`; a missing or unknown state fails, and tests check
      this.
- [x] `TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py` contains the list agreed with the
      user, and a test checks that every entry matches an existing path.
- [x] The starter versions of `doc/context.md`, `doc/architecture.md` and
      `doc/qualityobjectives.md` agreed with the user exist in `setup/`.
- [x] `setup/scripts/init_aims.py` exists, has no options, and does steps 1 to 6 of the task
      description; the tests listed in the task description pass.
- [x] `scripts/check.sh` passes in a repository created by the initialization script (checked
      by a test).
- [x] `AGENTS.md` contains the two rules of the task description.
- [x] `setup` is in `EXCLUDED_DIRS` of `scripts/reports.py`, and `tests/test_stdlib_only.py`
      checks `setup/scripts/`.
- [x] `doc/buildAndTest.md` describes the initialization and the states; `doc/qameasures.md`
      and the skill `perform-qa-measurements` describe the new checks.
- [x] `AGENTS.md` and `README.md` list `setup/`, and no document says any more that the states
      or the initialization script are not implemented (checked with `grep -rn TASK-0031`,
      except as history in `doc/architecture.md` and in task files).
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T11:52+0100 | open   | Task created  |
| 2026-12-24T16:31+0100 | in-work | Implementation started |
| 2026-12-24T16:37+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
