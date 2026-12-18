# AGENTS.md

Guidance for AI coding assistants (Claude Code, Codex, Copilot, Cursor, etc.) working in this repository.

## About this project

This is the project **aica-ai-ms**. It was created from a template for software
development projects that rely heavily on an AI coding assistant.

aica-ai-ms is a project template for an AI management system (AIMS) compliant with
ISO/IEC 42001 for any organization: an organization clones it and sets up its AIMS in place
(`doc/architecture.md`, topics 1 and 9, decided in TASK-0029; implemented by TASK-0030 to
TASK-0032, until then the repository still contains the earlier generator). It eases the
operation of the AIMS by managing all AIMS documents as Markdown files in Git and by providing
AI skills, so that an AI coding assistant implements the AIMS processes; the AIMS also tracks
its conformity with ISO/IEC 42001. aica-ai-ms is open source
under the 0BSD license. Its context and constraints (e.g. no ISO/IEC 42001 text in the
project) are described in `doc/context.md`.

**Tech stack:** Python 3.12 or later with the standard library only (AIMS and setup
scripts), Markdown with a front matter subset for all AIMS documents, Git; `unittest` for the
tests and Ruff for the static quality check. There is no build step. The commands to test and
check, and the commands of the earlier generator, are in [`doc/buildAndTest.md`](doc/buildAndTest.md).

The domain, the problems solved and the features of the application are described in
`README.md`. Keep this section up to date with project-specific information (purpose,
tech stack, and a reference to `doc/buildAndTest.md` for the build and test commands).

## Repository layout

Put every file into the directory for its kind:

| Directory   | Content                                                                 |
|-------------|-------------------------------------------------------------------------|
| `doc/`      | All documentation; the only exceptions are this file, `CLAUDE.md` and the top-level `README.md` |
| `scripts/`  | All scripts (build, test, setup, deployment, utilities)                 |
| `skills/`   | Skills for the AI assistant (see below)                                 |
| `aitasks/`  | Tasks for the AI assistant, one file per task                           |
| `generator/` | The earlier generator (`python3 -m generator`), replaced by the template (TASK-0030) |
| `aims-template/` | Skeleton of the AIMS (documents, skills, scripts); moves to the main directory (TASK-0030) |
| `tests/`    | Unit tests (`unittest`) of the AIMS scripts (and, until TASK-0030, of the generator) |

## ISO/IEC 42001 source

A developer can configure a licensed copy of ISO/IEC 42001 outside the repository in the
git-ignored file `local-settings.md` (front matter key `iso_source`: a local path or a URL; see
`doc/buildAndTest.md`). If it is configured, consult it when you need what a chapter or Annex A
control requires (e.g. `6.1.2`, `A.5.2`), e.g. for template documents or conformance questions:
read its index first if it has one, then only the part you need. If it is not configured or
cannot be read, continue without it. Never copy its text into this project; reference it by
chapter or control number and write derived texts in your own words (see `doc/context.md`).

## Available tools

Use only the tools listed in [`doc/developerInfrastructure.md`](doc/developerInfrastructure.md);
add a tool there before you use it in scripts or instructions.

Use stable releases of all tools, libraries and frameworks. Using a pre-release version (e.g. an
alpha, beta or release candidate) needs the user's explicit decision, recorded in
`doc/architecture.md`.

## Architecture

Every implementation must follow the software architecture in
[`doc/architecture.md`](doc/architecture.md). Read it before working on a task; a deviation
needs the user's decision, recorded there.

## Skills

Skills are in `skills/`, one subdirectory per skill with a `SKILL.md`. Before starting work,
check whether a skill applies and follow it. Assistants without native skill support read the
`SKILL.md` directly.

| Skill                  | Use it to                                                                 |
|------------------------|---------------------------------------------------------------------------|
| `add-task`             | create a new task in `aitasks/`                                           |
| `improve-task`         | review and improve a task before it is implemented                        |
| `implement-task`       | implement a task (contains the rules for Definition of Ready, dependencies and Definition of Done) |
| `review-documentation` | check all documents in `doc/` for consistency and correctness             |
| `review-ai-specs`      | check this file, the skills and the other AI docs for speed, efficiency and correctness |
| `perform-qa-measurements` | execute all QA measurements (tests, static and consistency checks) and report the results |
| `setup-aims`           | set up an AIMS with the earlier generator (`python3 -m generator`); moves to `setup/skills/` (TASK-0032) |

`.claude/skills` is a symbolic link to `skills/`, so Claude Code registers the skills natively;
do not put skills into `.claude/skills` directly (see `doc/developerInfrastructure.md` for
symbolic links on Windows).

## Conventions

- **Scripts:** make shell scripts executable and give each a short header comment explaining
  what it does and how to call it. The scripts are tested by `scripts/test.sh`: add tests for
  every new script or command, and run `scripts/test.sh` after every change to a script.
- **Tasks:** a task file is the specification of the work. Create, review and implement tasks
  with the skills above. Handle tasks with `scripts/tasks.sh` (`scripts/tasks.sh help` shows
  all commands): always create a task with `scripts/tasks.sh new "Short description"` (the
  template is defined in the script), then fill in the remaining sections. The script reads the `ID`, `Status`, `Dependencies` and
  `Short description` rows of the header table, so keep their format intact (dependencies as a
  comma-separated list of task IDs, or `none`).
- **Task status** is kept in the task file and is one of:
  - `open`: not started yet
  - `in-work`: currently being worked on
  - `waiting`: work has started but is blocked, e.g. on input from the user or an external
    party (note the reason)
  - `done`: completed, all acceptance criteria and the Definition of Done are met
  - `aborted`: will not be done (note the reason)

  Always change the status with `scripts/tasks.sh status ID STATE [COMMENT]` (e.g.
  `scripts/tasks.sh status TASK-0003 waiting "Waiting for the user's ratings"`), never by editing
  the task file: the script records the change with a timestamp in the task's **History** and
  requires a reason for `waiting` and `aborted`.
- **Task numbers never change:** a task keeps its ID for its whole life, because commits,
  external links and other tasks refer to it. Only the setup tasks (TASK-0001 to TASK-0007) are
  numbered in the order they are done. For all later tasks, the order is given by their
  dependencies, not by their numbers: if a new task has to be done before existing ones, add it
  to their dependencies instead of renumbering.
- Keep this file up to date when the structure or conventions of the project change.

## Development process

The development process of this project is described in
[`doc/swDevelopmentProcess.md`](doc/swDevelopmentProcess.md).
