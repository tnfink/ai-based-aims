# aica-ai-ms

**An AI management system according to ISO/IEC 42001, run with an AI coding assistant.**

> **Warning: work in progress.** aica-ai-ms is under active development and not ready for
> use yet. Its structure, documents and commands may change at any time, and an AIMS created
> with the current version is neither complete nor conformant to ISO/IEC 42001.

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
- **Project template for the AIMS:** an organization clones aica-ai-ms and sets up its AIMS
  in place with the AI; the setup tasks guide it step by step.
- **AI skills for the AIMS processes:** the AIMS that is set up provides AI skills, so that an
  AI coding assistant implements the processes of the AIMS and supports its operation.
- **Conformity tracking:** the AIMS tracks its level of conformity with ISO/IEC 42001.
- **Register of AI systems:** an AI skill records the AI systems of the organization with their
  purpose, life cycle state and responsible function, and an overview is generated.
- **Register of exceptions:** an AI skill records exceptions from the rules of the AIMS with their
  reason, conditions and end date and has them approved; an overview is generated, and the end of an
  exception appears in the list of due reviews.
- **AI objectives:** an AI skill helps to define measurable objectives for the responsible development
  and use of AI, with examples; an overview shows their due dates and progress.
- **Impact assessment:** for every AI system, a few short questions decide whether a full assessment of its
  consequences for individuals, groups and society is needed; an AI skill guides through it, and its
  results lead to risks.
- **Risk management:** a ready-to-use process with simple criteria for the risks of the AI systems and of
  the AIMS itself; an AI skill proposes risks and measures, scripts derive the risk class and the date of
  the next evaluation, and an overview shows the highest risks first.
- **Statement of applicability:** the decisions which controls of Annex A apply, and why; an AI skill proposes them
  group by group, and a generated report combines them with the implementation and the risks.
- **Issue tracker:** problems, questions and requests from the operation of the AIMS are recorded
  as files with a state, also without another ticket system.
- **Generated reports:** the AIMS creates reports from the meta information of its documents
  with every commit, e.g. the list of the documents due for review.
- **Optional ISO/IEC 42001 source:** the text of the standard is not included, but a
  licensed copy outside the repositories can be configured, so that the AI consults it.

## Availability

aica-ai-ms is open source and published under the BSD Zero Clause License (0BSD), see
[`LICENSE`](LICENSE). It is a project template, distributed as a public GitHub repository that
organizations clone (see
[`aims-development/doc/architecture.md`](aims-development/doc/architecture.md), topics 1 and 9).

## Set up an AIMS

aica-ai-ms is a project template: an organization's AIMS is a copy of this repository that is
set up in place (decided in TASK-0029, see
[`aims-development/doc/architecture.md`](aims-development/doc/architecture.md), topics 1 and 9):

1. Clone this repository.
2. Run the initialization script `python3 setup/scripts/init_aims.py` (or ask the AI to run
   it) and confirm with `yes`. It removes the files needed only to develop the template,
   deletes the Git history and the link to the origin, and makes a new initial commit. Then
   add the remote of your Git server, if you have one: `git remote add origin <URL>`.
3. Start your AI coding assistant in the repository and ask it to "start the setup". The setup
   skill works through the setup tasks in `setup/tasks/`: it asks the questions of each task,
   tailors the AIMS in place and makes one commit per task after you have confirmed the
   result. The final setup task removes `setup/` and sets the AIMS to "operational".
4. The documents are still drafts. Ask the AI to "start the first approval of the AIMS documents";
   the skill `review-aims-documents` guides you through it.

[`setup/README.md`](setup/README.md) describes the steps and the states of an AIMS. So far, the
setup asks for the name of the organization, the source of the ISO/IEC 42001 text, the
management of documented information, the context of the organization, its roles and its AI
systems; more setup tasks follow.

## Development

This project was created from the template
[ai-assisted-project-template](https://github.com/tnfink/ai-assisted-project-template); the
article [AI-Assisted Software Development: A Pragmatic Process and Project Template](https://blog.spree.de/2026/11/18/ai-assisted-software-development-a-pragmatic-process-and-project-template/)
introduces its development process.

### Prerequisites

Install the tools listed in
[`aims-development/doc/developerInfrastructure.md`](aims-development/doc/developerInfrastructure.md)
and an AI coding assistant, then start the assistant in the project directory, e.g. `claude`.
The commands to run the tests and checks and to update the generated reports are described in
[`aims-development/doc/buildAndTest.md`](aims-development/doc/buildAndTest.md);
`aims-development/scripts/check.sh` runs all tests and checks.

### Working with tasks

All work is specified as tasks in `aims-development/aitasks/` and follows the process in
[`aims-development/doc/swDevelopmentProcess.md`](aims-development/doc/swDevelopmentProcess.md).
In Claude Code, the skills are slash commands; in other assistants, ask e.g. "improve
TASK-0003".

1. **Create** a task from a requirement: `/add-task <what needs to be done>`.
2. **Improve** it: `/improve-task TASK-<NNNN>` checks the task against the current state of the
   project, fixes outdated references and vague wording, and asks you about changes of scope.
3. **Implement** it: `/implement-task TASK-<NNNN>` checks the Definition of Ready, does the
   work, asks you whenever a decision is needed, and verifies the acceptance criteria and the
   Definition of Done before setting the task to `done`.
4. **Review** the result, and ask the AI to commit it when you are satisfied.

The most important commands of `aims-development/scripts/tasks.sh`:

```bash
aims-development/scripts/tasks.sh list          # all tasks
aims-development/scripts/tasks.sh list open     # only open tasks
aims-development/scripts/tasks.sh list -deps    # all tasks with their dependencies
aims-development/scripts/tasks.sh status TASK-0003 waiting "Waiting for the user's ratings"
                                                # change the status (recorded in the task's history)
aims-development/scripts/tasks.sh help          # all commands
```

### Repository overview

| Path         | Content                                                                 |
|--------------|-------------------------------------------------------------------------|
| `AGENTS.md`  | Instructions for AI coding assistants: operating and changing the AIMS  |
| `CLAUDE.md`  | Imports `AGENTS.md`, so Claude Code loads the same instructions         |
| `aims-development/` | Everything used to change the AIMS; it does not belong to the AIMS itself: `aitasks/` (tasks for the AI, one Markdown file per task), `doc/` (all project documentation), `scripts/` (development scripts), `tests/` (unit tests of the AIMS scripts and the AIMS documents) |
| `scripts/`   | AIMS scripts                                                            |
| `skills/`    | Skills for the AI (`.claude/skills` links here for Claude Code)         |
| `policy/`, `processes/`, `registers/` | AIMS documents: policies, one directory per AIMS process, registers |
| `issues/`    | Issue tracker of the AIMS, one file per issue                           |
| `templates/` | Templates of the AIMS documents, e.g. of the entries of the registers    |
| `reports/`   | Reports generated from the AIMS documents with every commit             |
| `iso42001-map.md` | ISO/IEC 42001 requirements map of the AIMS                         |
| `.githooks/` | Git hooks of the AIMS (activate with `git config core.hooksPath .githooks`) |
| `.github/workflows/` | GitHub Actions workflow that runs all tests and checks           |
| `setup/`     | Everything used only until the end of the setup: scripts, setup skill, setup tasks |

Key documents:

- [`aims-development/doc/swDevelopmentProcess.md`](aims-development/doc/swDevelopmentProcess.md):
  the AI-based development process
- [`aims-development/doc/developerInfrastructure.md`](aims-development/doc/developerInfrastructure.md):
  the tools every developer needs, and which the AI may rely on
- [`aims-development/doc/aiTaskDefinitionOfReady.md`](aims-development/doc/aiTaskDefinitionOfReady.md)
  /
  [`aims-development/doc/aiTaskDefinitionOfDone.md`](aims-development/doc/aiTaskDefinitionOfDone.md):
  criteria a task must meet before work starts and before it is done

Skills:

- `add-ai-system`: adds an AI system to the register of an AIMS
- `add-exception`: adds an exception from a rule of the AIMS to its register and has it approved
- `add-objective`: helps to define an AI objective of an AIMS and has it approved
- `assess-impacts`: assesses the impacts of an AI system of an AIMS
- `select-controls`: decides which controls of Annex A apply in an AIMS
- `manage-risks`: finds, records and evaluates the risks of an AIMS
- `review-aims-documents`: guides through the first approval and the regular reviews of the documents
- `add-task`, `improve-task`, `implement-task`: create, review and implement tasks
- `review-development-docs`: checks all documents in `aims-development/doc/` for consistency and
  correctness
- `review-ai-specs`: checks `AGENTS.md`, the skills and the other AI docs for speed, efficiency
  and correctness
- `perform-qa-measurements`: executes all QA measurements and reports the results

Scripts:

- `aims-development/scripts/tasks.sh`: lists and creates tasks and changes their status
- `aims-development/scripts/test.sh`: automated tests for the scripts
- `aims-development/scripts/check-consistency.sh`: consistency checks of scripts, tasks, skills
  and links
- `aims-development/scripts/check.sh`: runs all tests and checks with a single command
- `aims-development/scripts/run_tests.py`: runs the unit tests in several processes, called by `check.sh`
- `scripts/reports.py`, `scripts/registers.py`, `scripts/review.py`, `scripts/issues.py`,
  `scripts/risks.py`, `scripts/risk_criteria.py`, `scripts/impacts.py`,
  `scripts/impact_criteria.py`, `scripts/evaluations.py`, `scripts/controls.py`, `scripts/frontmatter.py`,
  `scripts/file_names.py`, `scripts/export.py`: the AIMS scripts; they create the reports, create and check the entries of
  the registers, record reviews and evaluations of risks with the date of the next one, manage the
  issues, read the front matter of the AIMS documents, form the short names of files, and
  export the AIMS to an HTML file
