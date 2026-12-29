---
id: AIMS
type: aims
organization: TO-BE-SET(organization_name)
aims_state: template-development
---
# AGENTS.md: AI management system of TO-BE-SET(organization_name)

Guidance for AI coding assistants (Claude Code, Codex, Copilot, Cursor, etc.) working in this
repository: an AI management system (AIMS) according to ISO/IEC 42001, managed as Markdown
files in Git. The section "Operating the AIMS" applies to all work with the AIMS documents,
the section "Changing the AIMS" to changes of its structure, skills, scripts and tooling.

## About this project

This is the project **aica-ai-ms**. It was created from a template for software
development projects that rely heavily on an AI coding assistant.

aica-ai-ms is the **AIMS template**: a project template for an AI management system (AIMS)
compliant with ISO/IEC 42001 for any organization (terms:
`aims-development/doc/architecture.md`, "Terms"): an organization clones it and sets up its AIMS
in place (`aims-development/doc/architecture.md`, topics 1 and 9). The AIMS content is in the
main directory of this repository. It eases the operation of the AIMS by managing all AIMS
documents as Markdown files in Git and by providing AI skills, so that an AI coding assistant
implements the AIMS processes; the AIMS also tracks its conformity with ISO/IEC 42001.
aica-ai-ms is open source under the 0BSD license. Its context and constraints (e.g. no ISO/IEC
42001 text in the project) are described in `aims-development/doc/context.md`.

**Tech stack:** Python 3.12 or later with the standard library only (AIMS and setup
scripts), Markdown with a front matter subset for all AIMS documents, Git; `unittest` for the
tests, Ruff for the static quality check and mermaidx for the syntax check of the diagrams. There is
no build step. The commands to test and check are in [`aims-development/doc/buildAndTest.md`](aims-development/doc/buildAndTest.md).

The domain, the problems solved and the features of the application are described in
`README.md`. Keep this section up to date with project-specific information (purpose, tech
stack, and a reference to `aims-development/doc/buildAndTest.md` for the build and test
commands).

## Setup of the AIMS

This section and the directory `setup/` exist only until the end of the setup; the final setup
task removes both. [`setup/README.md`](setup/README.md) describes the states, the
initialization, the setup and the layout of the setup tasks. The front matter key `aims_state`
above decides what to do:

- `template-development` (the AIMS template and every fresh clone of it): run
  `setup/scripts/init_aims.py` only when the user explicitly asks to create an AIMS from the
  template: it deletes the complete Git history and all remotes. Only in this state,
  development tasks may change the content of `setup/`.
- `initialized` or `in-setup` (an AIMS that is not set up yet): when the user asks to start,
  continue or finish the setup, read and follow
  [`setup/skills/setup-aims/SKILL.md`](setup/skills/setup-aims/SKILL.md). If the user asks for
  other work on the AIMS, point out that the setup is not finished.

Values the setup fills in are placeholders of the form `TO-BE-SET(<key>)` (e.g. the name of the
organization in this file); they are valid in the front matter and in the body.

## Operating the AIMS

### Structure of the AIMS

The section "The AIMS" of the policy
[Context of the organization](policy/context-of-the-organization.md) describes the directories and
files of the AIMS, for humans and for you. Read it when you need to know where something is or
belongs, e.g. before you add a document. The policies are in `policy/`, the registers in
`registers/`.

### Conventions of the AIMS documents

- Every document is Markdown and starts with a front matter between `---` lines that contains
  only flat `key: value` pairs and lists in the form `[a, b]`, including a stable `id`.
- Documents are managed according to the policy
  [Control of documented information](policy/control-of-documented-information.md). The meta
  information of a document is kept only in its front matter, with the keys `id`, `type`,
  `title`, `iso`, `owner`, `status` (`draft`, `active`, `withdrawn`), `approval` (`yes`,
  `no`), `approvers` (list of roles allowed to approve; required if `approval: yes`),
  `reviewed` and `next_review` (dates as `YYYY-MM-DD`); do not repeat it in the body.
- Roles: `owner` and `approvers` contain only role names of the
  [role catalog](policy/roles.md); add a new role to the catalog before you use it. Link a
  role named in the text to its row in the catalog (e.g. `policy/roles.md#ai-officer`).
- Documents that need approval (`approval: yes`): make new documents, changes of their meaning
  and reviews in a branch and propose them by pull request; a person in one of the roles in
  `approvers` approves the pull request, and this is the approval of the document.
- Commit directly to the main branch: minor changes that do not change the meaning of a
  document (e.g. typos, wording, formatting, broken links) and every change, including
  reviews, of documents with `approval: no`. The same applies to an evaluation of a risk that changes
  neither its class nor its handling, and to a repeated impact assessment of an AI system without a
  change of the rating or the result. Explain the reason in the commit message.
- Registers keep one file per entry, named `<ID>-<short name>.md`; refer to an entry by its ID. Each AI
  system has a directory of its own, `registers/ai-systems/<ID>-<short name>/`, with its entry and, in one
  subdirectory per kind, the records that belong only to this AI system.
  `python3 scripts/registers.py check` checks all entries.
- Reference ISO/IEC 42001 only by chapter or control number (e.g. `6.1.2`, `A.5.2`). Never
  copy text of the standard into the AIMS.
- Change the AIMS through its scripts in `scripts/` wherever a script exists.
- Update the requirements map [`iso42001-map.md`](iso42001-map.md) with every change of the AIMS. It
  contains the status and the implementation of every control; the decisions which controls apply are only in
  the [statement of applicability](policy/statement-of-applicability.md).

### Issues

- `issues/` is the issue tracker of the AIMS: one file per problem, question or request that comes up
  during its operation and has to be solved, e.g. a contradiction found in a review. If you find such
  a problem and it is not solved right away, propose an issue to the user.
- An issue is about the operation of the AIMS. A change of the AIMS itself (its structure, skills,
  scripts and tooling) is a development task in `aims-development/aitasks/`. The issues in section 2
  of the policy [Context of the organization](policy/context-of-the-organization.md) are something
  else: circumstances that influence the AIMS.
- Always use the script; `python3 scripts/issues.py --help` explains it with an example. `new`
  creates a complete issue, `list [STATE]` shows the issues, `status ID STATE [COMMENT]` changes the
  state (`open`, `in-work`, `waiting`, `done`, `aborted`; `waiting` and `aborted` need a
  reason) and `check` checks all issues. Edit only the sections "Description" and "Acceptance
  criteria" and the keys `responsible`, `link`, `dependencies` and `due` (optional date) by
  hand.
- Set an issue to `done` only when its acceptance criteria are fulfilled and ticked. Solved issues
  are not deleted.
- Never write confidential information or names of persons into an issue; `responsible` is a
  function or role. The Git history keeps everything permanently.
- Issues are not documents: they need no review and no approval. Commit them directly to the main
  branch.

### Generated reports

- `scripts/reports.py` creates all reports in `reports/` from the front matter of the
  documents, e.g. `reports/reviews.md`: all documents that need a review, sorted by the date
  of their next review. `python3 scripts/reports.py --check` only checks whether the reports
  are up to date. Never edit the reports by hand.
- The pre-commit hook in `.githooks/` runs the script and adds the reports to every commit.
  After cloning this repository, activate the hook once with
  `git config core.hooksPath .githooks`.
- The reports are built from the working tree: commit changed documents together (stage all
  of them), so that the committed reports match the committed documents.
- Merges on the Git server do not run the hook. If two branches conflict in a report, resolve
  the conflict by running `python3 scripts/reports.py` and committing the result.
- To add a report, add a build function and an entry with its title and description to the list
  `REPORTS` in `scripts/reports.py`; `--help` lists all reports. Directories without AIMS documents belong to `EXCLUDED_DIRS`.

### Export

`python3 scripts/export.py --all`, or with the paths of single documents instead of `--all`, exports the AIMS
to one HTML file for people without access to the repository; a browser can print it to a PDF. It needs
Pandoc; `--help` explains the options. An export is only a copy and is not committed.

### ISO/IEC 42001 source

A licensed copy of ISO/IEC 42001 outside this repository (a local path or a URL) can be
configured with the key `iso_source`: in the front matter above for the whole organization, or
for a personal copy in the git-ignored file `local-settings.md` (see
`aims-development/doc/buildAndTest.md`). If one is configured, consult it when you need what a
chapter or Annex A control requires (e.g. `6.1.2`, `A.5.2`), e.g. for AIMS documents or
conformance questions: read its index first if it has one, then only the part you need. If none
is configured or it cannot be read, continue without it. Never copy its text into this
repository; reference it by chapter or control number and write derived texts in your own words
(see `aims-development/doc/context.md`).

### Skills of the AIMS

| Skill           | Use it to                                                                  |
|-----------------|----------------------------------------------------------------------------|
| `add-ai-system` | add a new AI system to the register of AI systems; always use this skill for it |
| `add-exception` | record an exception from a rule of the AIMS and have it approved; always use this skill for it |
| `add-objective` | define an AI objective and have it approved; always use this skill for it |
| `assess-impacts` | assess the impacts of an AI system on individuals, groups and society; always use this skill for it |
| `manage-risks` | find, record, classify, handle and evaluate risks; always use this skill for them |
| `select-controls` | decide which Annex A controls the organization needs; always use this skill for the statement of applicability |
| `review-documents` | review documents and have them approved: the first approval after the setup, regular reviews, entries of registers, the extension and the end of exceptions, the evaluation and the end of AI objectives |

## Changing the AIMS

### Repository layout for development

The files used only to change the AIMS are in `aims-development/`; they do not belong to the AIMS
itself. Put every file into the directory for its kind; paths in texts are relative to the root of
the repository, also inside `aims-development/`:

| Directory                   | Content                                                 |
|-----------------------------|---------------------------------------------------------|
| `aims-development/doc/`     | All documentation; the only exceptions are this file, `CLAUDE.md`, the top-level `README.md` and the AIMS documents above |
| `aims-development/scripts/` | Development scripts (build, test, checks, tasks)        |
| `aims-development/aitasks/` | Tasks for the AI assistant, one file per task           |
| `aims-development/tests/`   | Unit tests (`unittest`) of the AIMS scripts and the AIMS documents |
| `scripts/`                  | AIMS scripts only                                       |
| `skills/`                   | Skills for the AI assistant (AIMS and development skills) |

### Available tools

Use only the tools listed in
[`aims-development/doc/developerInfrastructure.md`](aims-development/doc/developerInfrastructure.md);
add a tool there before you use it in scripts or instructions.

Use stable releases of all tools, libraries and frameworks. Using a pre-release version (e.g. an
alpha, beta or release candidate) needs the user's explicit decision, recorded in
`aims-development/doc/architecture.md`.

### Architecture

Every implementation must follow the software architecture in
[`aims-development/doc/architecture.md`](aims-development/doc/architecture.md). Read it before
working on a task; a deviation needs the user's decision, recorded there.

### Skills for changing the AIMS

Skills are in `skills/`, one subdirectory per skill with a `SKILL.md`. Before starting work,
check whether a skill applies and follow it. Assistants without native skill support read the
`SKILL.md` directly.

| Skill                  | Use it to                                                                 |
|------------------------|---------------------------------------------------------------------------|
| `add-task`             | create a new task in `aims-development/aitasks/`                                           |
| `improve-task`         | review and improve a task before it is implemented                        |
| `implement-task`       | implement a task (contains the rules for Definition of Ready, dependencies and Definition of Done) |
| `review-documentation` | check all documents in `aims-development/doc/` for consistency and correctness             |
| `review-ai-specs`      | check this file, the skills and the other AI docs for speed, efficiency and correctness |
| `perform-qa-measurements` | execute all QA measurements (tests, static and consistency checks) and report the results |

`.claude/skills` is a symbolic link to `skills/`, so Claude Code registers the skills natively;
do not put skills into `.claude/skills` directly (see
`aims-development/doc/developerInfrastructure.md` for symbolic links on Windows).

### Conventions for development

- **Scripts:** make shell scripts executable and give each a short header comment explaining
  what it does and how to call it. The development scripts are tested by
  `aims-development/scripts/test.sh`, the AIMS scripts by the unit tests: add tests for every
  new script or command, and run them after every change to a script.
- **Tasks:** a task file is the specification of the work. Create, review and implement tasks
  with the skills above. Handle tasks with `aims-development/scripts/tasks.sh`
  (`aims-development/scripts/tasks.sh help` shows all commands): always create a complete task
  in one call with `aims-development/scripts/tasks.sh new "Short description" [--deps IDS]
  [--link URL] --body FILE`; `FILE` (or `-` for standard input) contains the sections. The
  script assigns the ID and adds the title, the header table and the History; never choose an ID
  or create a task file yourself. It reads the `ID`, `Status`, `Dependencies` and
  `Short description` rows of the header table, so keep their format intact (dependencies as a
  comma-separated list of task IDs, or `none`).
- **Task status** is kept in the task file and is one of:
  - `open`: not started yet
  - `in-work`: currently being worked on
  - `waiting`: work has started but is blocked, e.g. on input from the user or an external
    party (note the reason)
  - `done`: completed, all acceptance criteria and the Definition of Done are met
  - `aborted`: will not be done (note the reason)

  Always change the status with `aims-development/scripts/tasks.sh status ID STATE [COMMENT]`
  (e.g. `... status TASK-0003 waiting "Waiting for the user's ratings"`),
  never by editing the task file: the script records the change with a timestamp in the task's
  **History** and requires a reason for `waiting` and `aborted`.
- **Task numbers never change:** a task keeps its ID for its whole life, because commits,
  external links and other tasks refer to it. Only the setup tasks (TASK-0001 to TASK-0007) are
  numbered in the order they are done. For all later tasks, the order is given by their
  dependencies, not by their numbers: if a new task has to be done before existing ones, add it
  to their dependencies instead of renumbering.
- Keep this file up to date when the structure or conventions of the project change.

### Development process

The development process of this project is described in
[`aims-development/doc/swDevelopmentProcess.md`](aims-development/doc/swDevelopmentProcess.md).
