# TASK-0006: Create core application with tests and static checks

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0006 |
| **Short description** | Create core application with tests and static checks |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0005 |

## Motivation

All further features need a working foundation: an application skeleton that follows the
defined architecture and can be built, tested and checked automatically. Creating this core
application now, using all the information gathered to define the architecture, ensures that
every following feature is developed on the same structure, with automatic tests and static
quality checks from the start.

## Task description

Using all the information gathered to define the architecture, create a core application with
a build system that can be used as the foundation for further features:

- `README.md`: domain, problems and features of the application
- `doc/qualityobjectives.md`: quality objectives
- `doc/context.md`: context and constraints (e.g. prescribed languages and frameworks)
- `doc/architecture.md`: the software architecture decided on by the user

The core application must use the structure and the technologies decided in
`doc/architecture.md`, in particular:

1. Python 3, minimum version 3.10, standard library only (topic 5),
2. no build tool; the entry script `scripts/check.sh` runs all tests and checks with a single
   command (topic 10),
3. automatic testing with `unittest` (topic 10),
4. a static quality check with Ruff, linting and formatting in check mode (topic 10).

The core application consists of (decided by the user when this task was improved):

- `generator/`: a Python package, the generator. `python3 -m generator --input DIR --output DIR`
  - reads the input repository `DIR` (topic 1): at least the front matter of
    `organization.md` with the key `name`, and fails with a clear error message if it is
    missing,
  - copies `aims-template/` into the output directory, which must not exist yet or must be
    empty, writes the organization name into the generated `AGENTS.md`, and records the
    generator version in the front matter of the generated `AGENTS.md` (key
    `generator_version`, taken from `generator/__init__.py`),
  - initializes the output directory as a new Git repository with an initial commit.
- `generator/frontmatter.py`: a reader for the front matter subset of `doc/architecture.md`,
  topic 3 (flat `key: value` pairs and lists in the form `[a, b]`), which rejects anything
  outside the subset with a clear error message.
- `aims-template/`: an empty AIMS skeleton following topic 2: `AGENTS.md`, `CLAUDE.md` (imports
  `AGENTS.md`), and the directories `policy/`, `processes/`, `registers/`, `conformity/`,
  `skills/` and `scripts/` (with a placeholder file where a directory would be empty, so that
  Git keeps it). The skeleton contains no text of ISO/IEC 42001 (`doc/context.md`).
- `tests/`: `unittest` tests for the front matter reader (valid input, input outside the
  subset) and for the generation of an AIMS from sample input data in a temporary directory.
  The tests set their own Git identity, independent of the developer's configuration.
- `scripts/check.sh`: runs `scripts/test.sh`, `scripts/check-consistency.sh`,
  `python3 -m unittest` and Ruff (`ruff check` and `ruff format --check`), reports every
  failure and exits with 1 if one of them failed.

Out of scope (later tasks): the setup skill and the interview of the organization, the AIMS
processes, skills and scripts inside the AIMS, the conformity tracking, the checks of the
systems register, and the demo organization.

Use stable releases of all tools and libraries. If a decided tool only works in a pre-release
version (e.g. with the decided runtime version), stop and let the user decide, and record the
decision in `doc/architecture.md`.

Before implementing, check which acceptance criteria can only be verified with tools that are
optional or not available (e.g. Ruff, if it is not installed). Tell the user before starting,
so the user can provide the tool, or agree with the user that the criterion is verified later,
and note this in the task.

Following the project conventions in `AGENTS.md`:

- Tools that are not listed in `doc/developerInfrastructure.md` (e.g. Ruff) must be added there
  before they are used, with the exact version. Ruff is a required tool for every developer.
- The commands to run the tests, run the static quality check, run all checks
  (`scripts/check.sh`) and run the generator are documented in `doc/buildAndTest.md`; it states
  that there is no build step.
- The section "About this project" in `AGENTS.md` names the tech stack and refers to
  `doc/buildAndTest.md` for the commands; the section "Development" in `README.md` refers to
  it as well.
- The new top-level directories (`generator/`, `aims-template/`, `tests/`) are listed with
  their content in the table "Repository layout" in `AGENTS.md`.
- Python and Ruff caches (e.g. `__pycache__/`, `.ruff_cache/`) are excluded in `.gitignore`.
- `scripts/check.sh` is executable, has a header comment, and is tested in `scripts/test.sh`.
  Because `scripts/check.sh` calls `scripts/test.sh`, the tests must not call `scripts/check.sh`
  in a way that runs `scripts/test.sh` again (e.g. test the help output and the failure
  reporting with stubbed commands).

Implementing actual features of the application is out of scope; they are added in later tasks.

## Acceptance criteria

- [x] The structure of the core application and the technologies it uses follow
      `doc/architecture.md`: Python 3.10 or later with the standard library only (no imports
      outside the standard library in `generator/` and `tests/`), `unittest` and Ruff.
- [x] All tools and libraries are stable releases, or the user has decided on a pre-release
      and the decision is recorded in `doc/architecture.md`.
- [x] `scripts/check.sh` runs all tests and checks from a clean checkout with a single command
      and exits with 0.
- [x] Automatic tests can be run with a single documented command (`python3 -m unittest`); the
      tests for the front matter reader and for the generation exist and pass.
- [x] The static quality check (`ruff check` and `ruff format --check`) can be run with a
      single documented command and passes without findings.
- [x] `python3 -m generator --input DIR --output DIR` with sample input data creates a new Git
      repository with one commit that contains the AIMS skeleton of topic 2, the organization
      name and the generator version in `AGENTS.md`; with a missing `organization.md` or a
      non-empty output directory it fails with a clear error message.
- [x] `aims-template/` contains `AGENTS.md`, `CLAUDE.md` and the directories `policy/`,
      `processes/`, `registers/`, `conformity/`, `skills/` and `scripts/`.
- [x] Ruff is listed with its version in `doc/developerInfrastructure.md` as a required tool.
- [x] The commands for the tests, the static quality check, `scripts/check.sh` and the
      generator are documented in `doc/buildAndTest.md`.
- [x] The section "About this project" in `AGENTS.md` names the tech stack and refers to
      `doc/buildAndTest.md`; the section "Development" in `README.md` refers to it as well.
- [x] `generator/`, `aims-template/` and `tests/` are listed with their content in the table
      "Repository layout" in `AGENTS.md`.
- [x] `.gitignore` excludes the Python and Ruff caches, and `git status` shows no generated
      files after running `scripts/check.sh`.
- [x] `scripts/test.sh` contains tests for `scripts/check.sh` that do not run `scripts/test.sh`
      recursively, and all of its checks pass.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-11T17:24+0100 | open   | Task created  |
| 2026-11-25T19:50+0100 | in-work | Implementation started |
| 2026-11-25T19:52+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
