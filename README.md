# aica-ai-ms

**An AI management system according to ISO/IEC 42001, run with an AI coding assistant.**

## Domain

aica-ai-ms creates an AI management system (AIMS) that is compliant with ISO/IEC 42001. It can
be used by all organizations, independent of their type and size.

## Problems solved

Setting up and operating an AIMS according to ISO/IEC 42001 takes considerable effort, and the
usual ways of managing it do not feel natural for an organization that already works with AI.
aica-ai-ms eases the operation of the AIMS by using what such an organization already has:
documents in Git and an AI coding assistant (AICA).

## Features

- **Documents as code:** all documents relevant to the AIMS are managed as Markdown files in
  Git.
- **Set-up of the AIMS:** the application sets up an AIMS for the organization.
- **AI skills for the AIMS processes:** the AIMS that is set up provides AI skills, so that an
  AI coding assistant implements the processes of the AIMS and supports its operation.
- **Conformity tracking:** the AIMS tracks its level of conformity with ISO/IEC 42001.
- **Generated reports:** the AIMS creates reports from the meta information of its documents
  with every commit, e.g. the list of the documents due for review.
- **Optional ISO/IEC 42001 source:** the text of the standard is not included, but a
  licensed copy outside the repositories can be configured, so that the AI consults it.

## Availability

aica-ai-ms is open source and published under the BSD Zero Clause License (0BSD), see
[`LICENSE`](LICENSE). It is distributed as a public GitHub repository that organizations clone
and update with `git pull`.

## Set up an AIMS

Clone this repository, start your AI coding assistant in it and run the skill `setup-aims`
(in Claude Code: `/setup-aims`; in other assistants, ask "set up an AIMS"). It asks for the
organization's and the project's name, where to create the repositories and an optional ISO/IEC 42001 source,
then creates two new Git repositories, by default next to this repository: the input
repository with the organization's answers and the AIMS repository. Push both to your
organization's Git server. Without an AI, call the setup script directly:

```bash
python3 -m generator init-input --name "Demo GmbH" --project "Demo AIMS"
python3 -m generator generate --input ../demo-gmbh-aims-input
```

The commands and their options are described in [`doc/buildAndTest.md`](doc/buildAndTest.md).

## Development

This project was created from the template
[ai-assisted-project-template](https://github.com/tnfink/ai-assisted-project-template); the
article [AI-Assisted Software Development: A Pragmatic Process and Project Template](https://blog.spree.de/2026/11/18/ai-assisted-software-development-a-pragmatic-process-and-project-template/)
introduces its development process.

### Prerequisites

Install the tools listed in [`doc/developerInfrastructure.md`](doc/developerInfrastructure.md)
and an AI coding assistant, then start the assistant in the project directory, e.g. `claude`.
The commands to run the tests and checks and to set up an AIMS are described in
[`doc/buildAndTest.md`](doc/buildAndTest.md); `scripts/check.sh` runs all tests and checks.

### Working with tasks

All work is specified as tasks in `aitasks/` and follows the process in
[`doc/swDevelopmentProcess.md`](doc/swDevelopmentProcess.md). In Claude Code, the skills are
slash commands; in other assistants, ask e.g. "improve TASK-0003".

1. **Create** a task from a requirement: `/add-task <what needs to be done>`.
2. **Improve** it: `/improve-task TASK-<NNNN>` checks the task against the current state of the
   project, fixes outdated references and vague wording, and asks you about changes of scope.
3. **Implement** it: `/implement-task TASK-<NNNN>` checks the Definition of Ready, does the
   work, asks you whenever a decision is needed, and verifies the acceptance criteria and the
   Definition of Done before setting the task to `done`.
4. **Review** the result, and ask the AI to commit it when you are satisfied.

The most important commands of `scripts/tasks.sh`:

```bash
scripts/tasks.sh list          # all tasks
scripts/tasks.sh list open     # only open tasks
scripts/tasks.sh list -deps    # all tasks with their dependencies
scripts/tasks.sh status TASK-0003 waiting "Waiting for the user's ratings"
                               # change the status (recorded in the task's history)
scripts/tasks.sh help          # all commands
```

### Repository overview

| Path         | Content                                                                 |
|--------------|-------------------------------------------------------------------------|
| `AGENTS.md`  | Instructions for AI coding assistants: layout, conventions, rules       |
| `CLAUDE.md`  | Imports `AGENTS.md`, so Claude Code loads the same instructions         |
| `aitasks/`   | Tasks for the AI, one Markdown file per task                            |
| `doc/`       | All project documentation                                               |
| `scripts/`   | All scripts                                                             |
| `skills/`    | Skills for the AI (`.claude/skills` links here for Claude Code)         |
| `generator/` | The generator, a Python package (`python3 -m generator`)                |
| `aims-template/` | Skeleton of a generated AIMS, copied by the generator               |
| `tests/`     | Unit tests of the generator and the AIMS scripts                        |

Key documents:

- [`doc/swDevelopmentProcess.md`](doc/swDevelopmentProcess.md): the AI-based development process
- [`doc/developerInfrastructure.md`](doc/developerInfrastructure.md): the tools every developer
  needs, and which the AI may rely on
- [`doc/aiTaskDefinitionOfReady.md`](doc/aiTaskDefinitionOfReady.md) /
  [`doc/aiTaskDefinitionOfDone.md`](doc/aiTaskDefinitionOfDone.md): criteria a task must meet
  before work starts and before it is done

Skills:

- `add-task`, `improve-task`, `implement-task`: create, review and implement tasks
- `review-documentation`: checks all documents in `doc/` for consistency and correctness
- `review-ai-specs`: checks `AGENTS.md`, the skills and the other AI docs for speed, efficiency
  and correctness
- `perform-qa-measurements`: executes all QA measurements and reports the results
- `setup-aims`: sets up the AIMS of an organization with the setup script (see "Set up an AIMS")

Scripts:

- `scripts/tasks.sh`: lists and creates tasks and changes their status
- `scripts/test.sh`: automated tests for the scripts
- `scripts/check-consistency.sh`: consistency checks of scripts, tasks, skills and links
- `scripts/check.sh`: runs all tests and checks with a single command
