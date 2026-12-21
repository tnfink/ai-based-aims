# TASK-0030: Move the AIMS template to the main directory

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0030 |
| **Short description** | Move the AIMS template to the main directory |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0029 |

## Motivation

TASK-0029 replaced the generator by a project template (`doc/architecture.md`, topics 1 and
9): this repository itself is the template, and the AIMS content is in its main directory,
where the setup tailors it in place. Today the AIMS skeleton is in `aims-template/` and is
copied by the generator. This task makes the first step of the change: the AIMS content
moves to the main directory, `AGENTS.md` serves both audiences, and the generator is removed.
The states, the initialization script (TASK-0031) and the setup (TASK-0032) build on it.

## Task description

- **Move the AIMS content** of `aims-template/` to the main directory of the repository,
  as decided in `doc/architecture.md`, topics 1 and 2: `policy/`, `processes/`,
  `registers/` (each with its `.gitkeep`), `iso42001-map.md`, `.githooks/`, the AIMS scripts
  (`frontmatter.py`, `reports.py`) into `scripts/`, and the AIMS skills (none yet) into
  `skills/`; the symbolic link `aims-template/.claude/skills` is replaced by the existing
  `.claude/skills` (both point to `skills/`). Remove `aims-template/` afterwards.
  Activate the Git hooks in this repository (`git config core.hooksPath .githooks`) and
  commit the generated reports (`reports/`).
- **Merge the files with the same names:** one `AGENTS.md` with the front matter of the AIMS
  (including `aims_state: template-development`, topic 1) and the sections "About this
  project", "Operating the AIMS" (the conventions and the repository layout of today's
  `aims-template/AGENTS.md`, a skills table for the AIMS skills) and "Changing the AIMS" (the
  development guidance of today's `AGENTS.md`, a skills table for the development skills),
  keeping the block between `iso-source:begin` and `iso-source:end`; one `CLAUDE.md`; one
  `.gitignore` (the entries of `aims-template/.gitignore` are already in the main one).
  Propose the structure of `AGENTS.md` to the user before writing it.
- **Placeholders:** replace the placeholders that are invalid in the front matter subset
  (e.g. `organization: {{organization_name}}`) by a format that is valid there and in the
  body (`doc/architecture.md`, topic 1, e.g. `TO-BE-SET`); propose the exact format to the
  user. Add a test that lists the remaining placeholders, so that TASK-0031 and TASK-0032 can
  check them per state; this includes the title `# AI management system of
  {{organization_name}}` of today's `aims-template/AGENTS.md`. Remove `generator_version`;
  the record of the template version is decided by TASK-0033.
- **Remove the generator** of TASK-0026 and TASK-0027: `generator/`, the skill
  `skills/setup-aims/` (TASK-0032 creates the new setup skill in `setup/skills/`), the test
  project `tests/projects/sw-vendor/` and the tests of the generator
  (`tests/test_generator.py`, `tests/test_setup.py`). Keep the checks of the template
  content that are in these tests (e.g. meta information keys, approvers, requirements map
  links, no `{{` placeholders) as tests of the documents in the main directory.
- **Adapt the tests and checks:** the tests import `frontmatter` and `reports` from `scripts/`
  without the package `generator` (topic 5; today `tests/__init__.py` imports `generator` to
  put `aims-template/scripts/` on the module search path), `tests/test_role_catalog.py` reads
  the role catalog from `policy/`; the stdlib-only check (QA-13), the Ruff configuration, the
  report runner's excluded directories (`EXCLUDED_DIRS` in `scripts/reports.py`: add at least
  `aitasks/`, `doc/` and `tests/`, which contain no AIMS documents; `setup/` follows with
  TASK-0031) and the consistency checks work with the new layout.
- **Update the documentation** that refers to `aims-template/` or the generator:
  `doc/buildAndTest.md` (remove "Set up an AIMS" with the generator commands; describe the
  Git hooks), `doc/qameasures.md`, `doc/architecture.md` (paths in topics 2, 3, 5, 6, 11 and
  12, and the transition notes in topics 1 and 9), `doc/aiTaskDefinitionOfDone.md` and the
  skill `add-task` (the criterion for changes of `aims-template/` applies to changes of the
  AIMS content), `README.md` and the repository layout in `AGENTS.md`; also the other
  documents found by `grep -rn "aims-template\|generator"`, e.g. `doc/context.md`,
  `doc/developerInfrastructure.md`, the skill `perform-qa-measurements` (QA-7 "Unit tests of
  the generator"), the comment of `.githooks/pre-commit` ("the generator does this") and the
  docstrings of the tests.
- Out of scope: the states' checks and the initialization script (TASK-0031); the setup
  skill and the setup tasks (TASK-0032).

## Acceptance criteria

- [x] `aims-template/` and `generator/` no longer exist; `policy/`, `processes/`,
      `registers/`, `reports/`, `iso42001-map.md`, `.githooks/`, `scripts/frontmatter.py` and
      `scripts/reports.py` are in the main directory.
- [x] `AGENTS.md` has the structure agreed with the user, with the sections "Operating the
      AIMS" and "Changing the AIMS", one skills table each, and the front matter key
      `aims_state: template-development`; its front matter is readable by
      `scripts/frontmatter.py`.
- [x] Every Markdown file in the repository that starts with a front matter (`---`) is
      readable by `scripts/frontmatter.py`; the placeholders use the format agreed with the
      user, no `{{` placeholder is left, and a test lists the placeholders.
- [x] The tests of the former generator tests that check the template content run against
      the documents in the main directory; `tests/test_generator.py`, `tests/test_setup.py`,
      `tests/projects/` and `skills/setup-aims/` are removed.
- [x] The Git hooks are active in this repository (`git config core.hooksPath` prints
      `.githooks`), `reports/` is committed, `python3 scripts/reports.py --check` passes, and
      `reports/reviews.md` lists no file from `aitasks/`, `doc/` or `tests/`.
- [x] No document refers to `aims-template/` or `python3 -m generator` any more, except as
      history in `doc/architecture.md` and in task files (checked with `grep -rn`).
- [x] The rows of `iso42001-map.md` still link existing files (the requirements map is
      updated for the moved files).
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T11:52+0100 | open   | Task created  |
| 2026-12-21T17:32+0100 | in-work | Implementation started |
| 2026-12-21T17:40+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
