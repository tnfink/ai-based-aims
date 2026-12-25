# TASK-0037: Create complete, unique and well-formed task files by script

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0037 |
| **Short description** | Create complete, unique and well-formed task files by script |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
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
  complete task in one call, e.g.
  `scripts/tasks.sh new "<short description>" --deps TASK-0017,TASK-0020 --body <file>`.
  The file contains the sections Motivation, Task description and Acceptance criteria, and
  optionally further sections (e.g. "Results and conclusions" of TASK-0036); the script adds
  the title, the header table and the History. An option for the external link is included.
  Propose the exact form of the options to the user. `new` with only a short description
  still creates the empty template.
- **Refuse invalid input:** a missing required section, no acceptance criterion, a section
  History in the file or an unknown dependency is a clear error, and no task file is created.
- **Unique IDs:** the script reserves the ID safely, so that two calls at the same moment get
  different IDs, and it never overwrites an existing file. It must work with Bash 3.2 and with
  the tools of `doc/developerInfrastructure.md`.
- **Checks:** `scripts/check-consistency.sh` also reports duplicate IDs (e.g. after merging two
  branches), an ID that does not match the file name or the title, missing sections, and
  template comments that were not replaced. The task files that exist today must pass; if
  completed tasks do not, propose to the user how to handle them, because completed tasks are
  not changed.
- **Skills:** adapt `skills/add-task/SKILL.md`, so that the AI writes the sections to a
  temporary file outside the repository and creates the task with one call. Check
  `skills/improve-task/SKILL.md` and `AGENTS.md` for descriptions of the old way.
- Out of scope: changing existing tasks by script, except the status as today; renumbering
  tasks.

## Acceptance criteria

- [ ] One call of `scripts/tasks.sh new` creates a complete task with dependencies, external
      link and all sections; the form of the options is agreed with the user.
- [ ] Tests in `scripts/test.sh` check that each invalid input of the task description leads to
      an error and creates no file.
- [ ] A test starts several calls of `new` at the same time and checks that every call creates
      its own task with a unique ID and that no existing file changes.
- [ ] `scripts/check-consistency.sh` reports duplicate IDs, an ID that does not match the file
      name or the title, missing sections and template comments that were not replaced; tests
      check each case.
- [ ] `skills/add-task/SKILL.md` creates tasks with one call and no longer tells the AI to edit
      the generated file.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T13:33+0100 | open   | Task created  |
