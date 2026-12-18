# TASK-0027: Named project and test project SW Vendor

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0027 |
| **Short description** | Named project and test project SW Vendor |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0026 |

## Motivation

All input the generator needs is collected in one named project, so that the generation can
be repeated at any time from the same data. A fixed test project ("SW Vendor") lets the tests
run the generator with known input data and check the result. Split off from TASK-0017 (user
decision), so that the setup steps of TASK-0017, TASK-0020 and TASK-0023 can all build on the
named project and the test project.

## Task description

- **Named project:** the generator uses a project with a name. This named project contains
  all information needed by the generator to create an AIMS (user's wording). The project is
  the input repository outside the generator (`doc/architecture.md`, topic 1, unchanged; user
  decision), identified by a name in its front matter (e.g. the key `project` in
  `organization.md` or in a separate `project.md`); propose the place to the user. The
  generator reads the project's name and all its input from this directory
  (`python3 -m generator generate --input DIR`, see `doc/buildAndTest.md`, section "Set up an
  AIMS"), and reports a missing or invalid name as an error (`error: ...`, exit code 1, as
  for the other input errors). Adapt the existing tests whose input has no project name
  (`tests/test_generator.py`, `tests/test_setup.py`). Record the project and its name in
  `doc/architecture.md`, topic 1.
- **Setup:** the setup script of TASK-0026 creates the input repository with
  `python3 -m generator init-input --name NAME [--dir DIR]`: extend it so that the created
  input repository contains the project's name (e.g. a new option of `init-input`; propose
  it to the user), and let the setup skill `skills/setup-aims/SKILL.md` ask for it in its
  section "2. Ask for the basic data" and pass it to `init-input`. The default directory
  names are derived from the organization's name today (`<slug>-aims-input`,
  `<slug>-aims`, `doc/architecture.md`, topic 9); propose to the user whether they are
  derived from the project's name instead, and keep them unchanged if the user does not
  decide otherwise.
- **Test project "SW Vendor":** add a test project called "SW Vendor" (e.g.
  `tests/projects/sw-vendor/`), a fictitious software vendor. It contains fixed input data for
  everything the generator reads (today `organization.md` and the project's name) and is used
  to test the generator with fixed input data. Later tailoring features (TASK-0017,
  TASK-0019, TASK-0020, TASK-0023) extend it. It can serve as one of the sample inputs of
  TASK-0010.
- Document the named project, the new `init-input` option and the test project in
  `doc/buildAndTest.md`.
- Out of scope: the setup questions and the tailoring of the AIMS (TASK-0017, TASK-0020,
  TASK-0023).

## Acceptance criteria

- [x] The generator uses a named project that contains all information it needs; a project
      without a name leads to a clear error (`error: ...`, exit code 1), and a test checks
      this. The named project is described in `doc/architecture.md`, topic 1, and
      `doc/buildAndTest.md`.
- [x] `python3 -m generator init-input` creates an input repository with the project's name
      (with the option agreed with the user), and a test in `tests/test_setup.py` checks the
      created input repository and the error for an invalid project name.
- [x] The setup skill `skills/setup-aims/SKILL.md` asks for the project's name and passes it
      to `init-input`.
- [x] The test project "SW Vendor" exists in `tests/` with fixed input data for everything the
      generator reads, and a test generates an AIMS from it without errors and without
      unfilled `{{` placeholders.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T17:44+0100 | open   | Task created  |
| 2026-12-17T14:57+0100 | in-work | Implementation started |
| 2026-12-18T10:19+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
