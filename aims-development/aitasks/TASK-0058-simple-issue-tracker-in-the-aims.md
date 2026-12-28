# TASK-0058: Simple issue tracker in the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0058 |
| **Short description** | Simple issue tracker in the AIMS |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

During the operation of an AIMS, things come up that have to be done or solved: a problem found in a
review, an open question, a request of an employee. There is no place for them in the AIMS yet. The
AI tasks in `aims-development/aitasks/` are for changes of the AIMS by its developers and do not
belong to the AIMS itself. A very simple issue tracker lets the organization record and follow its
issues in the AIMS, also if it has no other ticket system.

## Task description

Create a very simple issue tracker in the AIMS. It consists of one file for every issue, with
states. It is very similar to the AI tasks, but separated in its own subdirectory with its own
scripts to support it.

- **Directory:** `issues/` in the main directory of the repository, because it is part of the AIMS.
  One file per issue: `issues/ISSUE-<NNNN>-<slug>.md`. In the AIMS template it is empty.
- **Content of an issue:** ID, short description, state, responsible function or role (optional),
  external link (optional), dependencies on other issues (optional), a section "Description", a
  section "Acceptance criteria" (when is the issue solved?) and a section "History".
- **States:** the same as for the AI tasks: `open`, `in-work`, `waiting`, `done` and `aborted`. A
  reason is required for `waiting` and `aborted`.
- **Script:** the AIMS script `scripts/issues.py` with the same commands as
  `aims-development/scripts/tasks.sh`, so that both are used in the same way:
  - `list [STATE]`: list the issues with ID, state, responsible and short description
  - `new`: create a complete issue with the next free ID in one call
  - `status ID STATE [COMMENT]`: change the state and add a row with the timestamp to the History
  - `check`: check that all issue files are well-formed (unique ID that matches the file name, valid
    state, existing dependencies, all sections)

  Invalid input leads to an understandable error and changes nothing. `--help` explains all commands
  with an example.
- **Format:** the script is written in Python with the standard library only
  (`aims-development/doc/architecture.md`, topic 5), and the meta information is in the front matter
  (topic 3) instead of the header table of the AI tasks, so that `scripts/frontmatter.py` reads it.
  The key of the state is `state`, not `status`, because `status` is the status of an AIMS document
  (`draft`, `active`, `withdrawn`).
- **Not a reviewed document:** an issue is a work item. It needs no approval and no regular review,
  does not appear in `reports/reviews.md`, and is committed directly to the main branch. Add `issues`
  to `EXCLUDED_DIRS` in `scripts/reports.py`, and state the rule in
  `policy/control-of-documented-information.md`.
- **No confidential content:** the instructions say that confidential information and names of
  persons do not belong in an issue, because the Git history keeps them permanently.
- **Documentation:** describe the issue tracker and its script in `AGENTS.md`, section "Operating the
  AIMS", including the difference to the AI tasks: an issue is about the operation of the AIMS, an AI
  task changes the AIMS. Add it to the structure of the AIMS in the policy, to the `README.md` of the
  template and of a new AIMS (`setup/starter/README.md`), and record the decision in
  `aims-development/doc/architecture.md` (topics 2 and 3).
- **Checks:** a unit test that stays in every AIMS runs `check`, as for the registers.

Out of scope:

- skills, reports and notifications for issues
- a connection to external ticket systems beyond the external link
- the process for incidents, nonconformities and corrective actions (TASK-0049), and the mitigation
  activities for risks (TASK-0041); these tasks decide whether they use the issue tracker

## Acceptance criteria

- [ ] `python3 scripts/issues.py new` creates a complete, well-formed issue with the next free ID in
      `issues/`; with invalid input it creates nothing and names the problem.
- [ ] `list` shows all issues or only those with the given state; `status` changes the state and
      records it in the History, and refuses `waiting` and `aborted` without a reason.
- [ ] `check` finds a duplicate ID, a name that does not match the ID, an invalid state, a missing
      dependency and a missing section.
- [ ] Unit tests cover all commands, including the errors above, and also pass on Windows.
- [ ] Issues do not appear in `reports/reviews.md` (`python3 scripts/review.py due` does not list
      them either).
- [ ] `issues/` is empty in the AIMS template, and it exists and works in an AIMS that was set up from
      the template (`aims-development/tests/test_setup_aims.py`).
- [ ] The documents named above describe the issue tracker, and `AGENTS.md` explains the difference to
      the AI tasks.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 7.5, 10.1 and 10.2
      are checked).
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:37+0100 | open   | Task created  |
