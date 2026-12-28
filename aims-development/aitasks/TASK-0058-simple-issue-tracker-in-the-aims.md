# TASK-0058: Simple issue tracker in the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0058 |
| **Short description** | Simple issue tracker in the AIMS |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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

**Directory and format**

- `issues/` in the main directory of the repository, because it is part of the AIMS. One file per
  issue: `issues/ISSUE-<NNNN>-<slug>.md`, with the slug formed as for the AI tasks. In the AIMS
  template it contains no issue, only `.gitkeep`.
- The meta information is in the front matter (`aims-development/doc/architecture.md`, topic 3)
  instead of the header table of the AI tasks, so that `scripts/frontmatter.py` reads it. Example of
  a new issue:

  ```markdown
  ---
  id: ISSUE-0001
  type: issue
  title: Applicants are not told about the use of AI
  state: open
  responsible: Head of Human Resources
  link:
  dependencies: []
  ---
  # ISSUE-0001: Applicants are not told about the use of AI

  ## Description

  The entry of the AI system says ...

  ## Acceptance criteria

  - [ ] The job advertisements name the use of AI.

  ## History

  | Timestamp             | State | Comment       |
  |-----------------------|-------|---------------|
  | 2026-12-28T12:37+0100 | open  | Issue created |
  ```

- `title` is the short description. `responsible` (a function or role, not checked against the role
  catalog), `link` (the URL of an external ticket) and `dependencies` (issues that must be solved
  first) are optional and may be empty.
- The key of the state is `state`, not `status`, because `status` is the status of an AIMS document
  (`draft`, `active`, `withdrawn`).
- **States:** the same as for the AI tasks: `open`, `in-work`, `waiting`, `done` and `aborted`. As
  there, every change from one state to another is allowed, and a reason is required for `waiting` and
  `aborted`.

**Script**

The AIMS script `scripts/issues.py` (Python with the standard library only, topic 5) has the same
commands as `aims-development/scripts/tasks.sh`, so that both are used in the same way:

- `list [STATE]`: list the issues with ID, state, responsible and short description, optionally only
  those with the given state
- `new TITLE --body FILE [--responsible FUNCTION] [--link URL] [--deps IDS]`: create a complete
  issue with the next free ID (the highest existing one plus one) and the state `open`, and print its
  path. `FILE` (or `-` for the standard input) contains the sections "Description" and "Acceptance
  criteria" with at least one `- [ ] ...`; the script adds the rest. Unlike `tasks.sh`, there is no
  call without `--body` that creates an empty template.
- `status ID STATE [COMMENT]`: change the state and add a row with the timestamp to the History. `ID`
  can also be given as a number, e.g. `3`.
- `check`: check that all issue files are well-formed: readable front matter with all keys, unique ID
  that is the same in the file name, front matter and heading, valid state, existing dependencies,
  all three sections. Exit with 1 and name every problem if there is one.

Invalid input leads to an understandable error and changes nothing. `--help` explains all commands
with an example. The texts are read and written as UTF-8 on every system.

**Rules**

- **Not a reviewed document:** an issue is a work item. It needs no approval and no regular review,
  does not appear in `reports/reviews.md`, and is committed directly to the main branch. Add `issues`
  to `EXCLUDED_DIRS` in `scripts/reports.py`, which `scripts/review.py` uses, too.
- **Policy:** `policy/control-of-documented-information.md` requires the keys of its section 3 for
  every document and says in section 4 that documents contain no change log. State there that issues
  are not documents in this sense: other keys, a History, no review and no approval. If a passage is
  also in `setup/no-git-server.md`, change it there, too.
- **Closed issues** stay in `issues/` and are not deleted, like the completed AI tasks.
- **No confidential content:** the instructions say that confidential information and names of
  persons do not belong in an issue, because the Git history keeps them permanently.

**Documentation**

- `policy/context-of-the-organization.md`: add `issues/` to the table "Structure of the AIMS", the
  only description of the structure (TASK-0035), without naming the script. Its section 2 "Issues"
  means something else, the circumstances that influence the AIMS (chapter 4.1); say in the new row
  that `issues/` contains problems and questions to be solved, so that the two are not confused.
- `AGENTS.md`, section "Operating the AIMS": when and how the AI uses the script, the rules above, and
  the difference to the AI tasks: an issue is about the operation of the AIMS, an AI task changes the
  AIMS (its structure, skills, scripts and tooling).
- `README.md` of the template (features, repository overview, scripts) and
  `aims-development/doc/buildAndTest.md` (commands). `setup/starter/README.md` does not change,
  because it refers to the policy.
- Record the decision in `aims-development/doc/architecture.md` (topics 2 and 3).

**Tests**

- Unit tests of the script in `aims-development/tests/test_issues.py`; one of them runs `check` on the
  issues of the repository, as for the registers. The file stays in every AIMS and passes there, too,
  when the AIMS contains issues.
- A test in `aims-development/tests/test_template_content.py` that the template contains no issue, and
  `issues` in `SKELETON` of `aims-development/tests/test_aims_content.py`.

Out of scope:

- skills, reports and notifications for issues
- a connection to external ticket systems beyond the external link
- the process for incidents, nonconformities and corrective actions (TASK-0049), and the mitigation
  activities for risks (TASK-0041); these tasks decide whether they use the issue tracker

## Acceptance criteria

- [x] `python3 scripts/issues.py new` creates a complete, well-formed issue with the next free ID in
      `issues/`; with invalid input it creates nothing and names the problem.
- [x] `list` shows all issues or only those with the given state; `status` changes the state and
      records it in the History, and refuses `waiting` and `aborted` without a reason.
- [x] `check` finds a duplicate ID, an ID that differs between file name, front matter and heading, a
      missing key, an invalid state, a missing dependency and a missing section.
- [x] `--help` explains all commands with an example.
- [x] Unit tests cover all commands, including the errors above and texts with umlauts; they pass on
      Linux, macOS and Windows (GitHub Actions run after the push).
      *Result:* [run for commit `6cc1539`](https://github.com/tnfink/ai-based-aims/actions/runs/52303701816):
      passed on Linux and Windows with Python 3.12 and the newest version, on macOS with the newest
      version. The macOS job with Python 3.12 never started, because GitHub had no free runner.
- [x] A test shows that an issue appears neither in `reports/reviews.md` nor in the output of
      `python3 scripts/review.py due`.
- [x] The AIMS template contains no issue. In an AIMS that was set up from the template, a test creates
      an issue and changes its state; afterwards `aims-development/scripts/check.sh` passes
      (`aims-development/tests/test_setup_aims.py`).
- [x] The policy on documented information states the rule for issues without a contradiction to its
      sections 3 and 4, with and without a Git server.
- [x] The structure in `policy/context-of-the-organization.md`, `AGENTS.md`, `README.md`,
      `aims-development/doc/buildAndTest.md` and `aims-development/doc/architecture.md` describe the
      issue tracker; `AGENTS.md` explains the difference to the AI tasks and the rule on confidential
      content.
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 7.5, 10.1 and 10.2
      are checked; the issue tracker alone does not implement 10.2, see TASK-0049).
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:37+0100 | open   | Task created  |
| 2026-12-28T14:14+0100 | in-work | Implementation started |
| 2026-12-28T14:17+0100 | waiting | Waiting for the GitHub Actions run on Linux, macOS and Windows after the push |
| 2026-12-28T15:06+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
