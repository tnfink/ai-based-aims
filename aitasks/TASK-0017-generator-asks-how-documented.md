# TASK-0017: Generator asks how documented information is managed

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0017 |
| **Short description** | Generator asks how documented information is managed |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0016, TASK-0021, TASK-0022, TASK-0026, TASK-0027, TASK-0029 |

## Motivation

Before the AIMS can be generated, the organization must decide how its documented information
is managed (ISO/IEC 42001, chapter 7.5), because every later AIMS document depends on it. As
the first step of configuring the AIMS generator, the organization should therefore be asked
about it, so that the policy "Control of documented information" (TASK-0016) fits the
organization instead of staying generic.

The answers are stored in the named project and tested with the test project "SW Vendor"
(both from TASK-0027, split off from this task by the user's decision).

## Task description

Extend the configuration of the AIMS generator so that, **as its first step**, it asks how
documented information should be managed, and use the answers to tailor the policy
"Control of documented information" of TASK-0016 in the generated AIMS.

- Determine the questions from the policy "Control of documented information" (TASK-0016,
  changed by TASK-0021 and TASK-0022), e.g. the Git server and its URL, and the default review
  interval. Propose the list of questions to the user and let the user decide. Not asked
  here, because they are decided elsewhere: the meta information keys (fixed by
  `doc/architecture.md`, topic 3, and checked by the tests), and who approves: approvals are
  given by the roles in `approvers`, which name roles of the role catalog (TASK-0022); the
  organization's roles and their holders are set up by TASK-0023.
- The answers are input data and are stored in the named project (TASK-0027), in the front
  matter subset of topic 3 (e.g. in `organization.md` or a separate file); the user decides
  where.
- **Test project "SW Vendor":** extend the test project of TASK-0027 with fixed answers of
  this step.
- The asking is done by the AI with the setup skill (`doc/architecture.md`, topics 1 and 9),
  which writes the answers into the input repository; the generator script reads them. The
  setup skill and the setup script are created by TASK-0026 (in `skills/` of this repository,
  not in `aims-template/`, user decision): add this step as the first setup step at the place
  marked for the setup steps in the skill, and let the skill call the setup script for every
  change of files (`doc/architecture.md`, topic 4).
- The generator fills the answers into the policy (e.g. via placeholders as for
  `{{organization_name}}`, listed in `PLACEHOLDER_FILES` in `generator/__main__.py`); a
  missing or invalid answer is reported as an error or replaced by a documented default.
  Keep placeholders out of the front matter of the template documents, or adapt the tests:
  a placeholder makes the front matter unreadable before the generation, and the role
  catalog test (`tests/test_role_catalog.py`) then skips the document.
- Document the questions and input keys in `doc/buildAndTest.md` (or wherever the input
  format is documented).

## Acceptance criteria

- [ ] The setup skill of TASK-0026 asks, as its first setup step, how documented information
      should be managed, with the list of questions agreed with the user.
- [ ] The answers are stored in the named project in the front matter subset of
      `doc/architecture.md`, topic 3.
- [ ] The test project "SW Vendor" contains fixed answers of this step.
- [ ] A test in `tests/` generates an AIMS from the test project "SW Vendor" and checks that
      the policy "Control of documented information" is tailored with its answers and that
      no unfilled `{{` placeholder remains.
- [ ] The rows of `aims-template/iso42001-map.md` affected by the changes of the template
      (at least 7.5) still link the policy and have the correct status.
- [ ] Missing or invalid answers lead to a clear error message or a documented default, and
      tests check this.
- [ ] The questions and input keys are documented in `doc/buildAndTest.md` and in the setup
      skill.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T10:28+0100 | open   | Task created  |
