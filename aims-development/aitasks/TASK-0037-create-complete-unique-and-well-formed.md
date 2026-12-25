# TASK-0037: Create complete, unique and well-formed task files by script

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0037 |
| **Short description** | Create complete, unique and well-formed task files by script |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

`scripts/tasks.sh new` assigns the next free ID and creates a task file with the correct
structure, but only as an empty template that the AI then fills in by hand. On 2026-12-25, the
AI guessed the ID of the new task and overwrote another task that had been created in the
meantime outside its session. In addition, two sessions that create a task at the same moment
can get the same ID, and no check reports duplicate IDs or an incomplete task file. New tasks
should be created with a script that ensures that the task ID is unique and the structure is
always correct (user's request).

## Task description

- **Create and fill in one step:** extend `scripts/tasks.sh new`, so that it creates the
  complete task in one call (form of the options: user decision, 2026-12-25):

  ```bash
  scripts/tasks.sh new "<short description>" [--deps TASK-0017,TASK-0020] [--link URL] --body FILE
  ```

  `FILE` contains the sections Motivation, Task description and Acceptance criteria, and
  optionally further sections (e.g. "Results and conclusions" of TASK-0036); with `--body -`
  the sections are read from standard input. The script adds the title, the header table and
  the History. `--deps` and `--link` are optional; without them, the value is `none`.
- **Empty template:** `new` with only a short description still creates the empty template
  (user decision, 2026-12-25), for people who write a task in their editor. The script then
  prints a note that the checks fail until the template is filled in. `--deps` or `--link`
  without `--body` is an error.
- **Refuse invalid input:** a missing required section, no acceptance criterion (a line
  `- [ ] ...`), a section History in the file, an unknown dependency or a `|` in a value of the
  header table is a clear error, and no task file is created, not even a partial one. Every
  task created in one call passes `scripts/check-consistency.sh`.
- **Unique IDs:** the script reserves the ID safely, so that two calls at the same moment get
  different IDs, and it never overwrites an existing file. The file name contains the short
  description, so refusing an existing file name is not enough: two calls with different
  descriptions would still get the same ID. An interrupted call must not block later calls
  without a clear message that says what to do. It must work with Bash 3.2 and with the tools
  of `doc/developerInfrastructure.md` (e.g. not `flock`, which macOS does not have). IDs from
  different branches or clones can still collide; the check below finds them after the merge.
- **Checks:** `scripts/check-consistency.sh` also reports, as part of QA-3, duplicate IDs (e.g.
  after merging two branches), an ID that does not match the file name or the title, missing
  sections (Motivation, Task description, Acceptance criteria, History), and template comments
  that were not replaced. The comments in the **Status** row and in the History belong to every
  task file and are no findings; further sections are allowed. The task files that exist today
  must pass (all of them did on 2026-12-25); if completed tasks do not, propose to the user how
  to handle them, because completed tasks are not changed. Update the description of QA-3 in
  the help of the script, `doc/qameasures.md` and `skills/perform-qa-measurements/SKILL.md`.
- **Skills:** adapt `skills/add-task/SKILL.md`, so that the AI creates the task with one
  call and passes the sections with `--body -` or in a temporary file outside the repository.
  Adding the new ID to the dependencies of existing open tasks stays a separate step. Adapt
  the descriptions of the old way in `AGENTS.md` (section "Conventions for development", **Tasks**), and check
  `skills/improve-task/SKILL.md`, `skills/review-ai-specs/SKILL.md` and
  `doc/swDevelopmentProcess.md`.
- **Existing tests:** `scripts/test.sh` creates its sample repositories with `new` and only a
  short description, and expects that the checks pass; adapt them to the new checks.
- Out of scope: changing existing tasks by script, except the status as today; renumbering
  tasks.

## Acceptance criteria

- [x] One call of `scripts/tasks.sh new` creates a complete task with dependencies, external
      link and all sections, both with `--body FILE` and with `--body -`; tests check this and
      the default value `none`.
- [x] `scripts/tasks.sh new` with only a short description creates the empty template and
      prints the note; `scripts/tasks.sh help` describes all options.
- [x] Tests in `scripts/test.sh` check that each invalid input of the task description leads to
      an error and creates no file, and that a task created in one call passes
      `scripts/check-consistency.sh`.
- [x] A test starts several calls of `new` at the same time and checks that every call creates
      its own task with a unique ID and that no existing file changes; the calls use different
      short descriptions.
- [x] `scripts/check-consistency.sh` reports duplicate IDs, an ID that does not match the file
      name or the title, missing sections and template comments that were not replaced; tests
      check each case. All existing task files pass.
- [x] `skills/add-task/SKILL.md` creates tasks with one call and no longer tells the AI to edit
      the generated file; `AGENTS.md` describes the same way.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T13:33+0100 | open   | Task created  |
| 2026-12-25T13:37+0100 | in-work | Implementation started |
| 2026-12-25T13:43+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
