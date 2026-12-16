# TASK-0017: Generator asks how documented information is managed

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0017 |
| **Short description** | Generator asks how documented information is managed |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0016, TASK-0021, TASK-0022 |

## Motivation

Before the AIMS can be generated, the organization must decide how its documented information
is managed (ISO/IEC 42001, chapter 7.5), because every later AIMS document depends on it. As
the first step of configuring the AIMS generator, the organization should therefore be asked
about it, so that the policy "Control of documented information" (TASK-0016) fits the
organization instead of staying generic.

All input the generator needs is collected in one named project, so that the generation can
be repeated at any time from the same data. A fixed test project ("SW Vendor") lets the tests
run the generator with known input data and check the result.

## Task description

Extend the configuration of the AIMS generator so that, **as its first step**, it asks how
documented information should be managed, and use the answers to tailor the policy
"Control of documented information" of TASK-0016 in the generated AIMS.

- Determine the questions from the policy of TASK-0016, e.g. the Git server, who approves
  pull requests for documents that need approval, the default review interval and the meta
  information to be kept. Propose the list of questions to the user and let the user decide.
- **Named project:** the generator uses a project with a name. This named project contains
  all information needed by the generator to create an AIMS (user's wording). The project is
  the input repository outside the generator (`doc/architecture.md`, topic 1, unchanged; user
  decision), identified by a name in its front matter (e.g. the key `project` in
  `organization.md` or in a separate `project.md`). The generator reads the project's name
  and all its input from this directory (`--input`, see `doc/buildAndTest.md`), and reports a
  missing name as an error. Record the project and its name in `doc/architecture.md`, topic 1.
- The answers are input data and are stored in the project, in the front matter subset of
  topic 3 (e.g. in `organization.md` or a separate file); the user decides where.
- **Test project "SW Vendor":** add a test project called "SW Vendor" (e.g.
  `tests/projects/sw-vendor/`), a fictitious software vendor. It contains fixed input data for
  everything the generator reads (today `organization.md`, and the answers of this task) and is
  used to test the generator with fixed input data. Later tailoring features (e.g. TASK-0019,
  TASK-0020) extend it. It can serve as one of the sample inputs of TASK-0010.
- The asking is done by the AI with the setup skill (`doc/architecture.md`, topics 1 and 9),
  which writes the answers into the input repository; the generator script reads them. The
  setup skill does not exist yet: create it in `skills/` of this repository, not in
  `aims-template/`, because it sets up the generator (its input data) and is not part of the
  generated AIMS (user decision). Register it in `AGENTS.md` and record its location in
  `doc/architecture.md`.
- The generator fills the answers into the policy (e.g. via placeholders as for
  `{{organization_name}}`); a missing or invalid answer is reported as an error or replaced by
  a documented default.
- Document the questions and input keys in `doc/buildAndTest.md` (or wherever the input
  format is documented).

## Acceptance criteria

- [ ] The setup of the AIMS asks, as its first step, how documented information should be
      managed, with the list of questions agreed with the user.
- [ ] The generator uses a named project that contains all information it needs; a project
      without a name leads to a clear error, and a test checks this. The named project is
      described in `doc/architecture.md`, topic 1, and `doc/buildAndTest.md`.
- [ ] The answers are stored in the project in the front matter subset of
      `doc/architecture.md`, topic 3.
- [ ] The test project "SW Vendor" exists in `tests/` with fixed input data for everything the
      generator reads, including the answers of this task.
- [ ] A test in `tests/` generates an AIMS from the test project "SW Vendor" and checks that
      the policy "Control of documented information" is tailored with its answers and that
      no unfilled `{{` placeholder remains.
- [ ] The rows of `aims-template/iso42001-map.md` affected by the changes of the template
      (at least 7.5) still link the policy and have the correct status.
- [ ] Missing or invalid answers lead to a clear error message or a documented default, and
      tests check this.
- [ ] The setup skill is in `skills/` and registered in `AGENTS.md`; the input keys and the
      location of the setup skill are documented.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T10:28+0100 | open   | Task created  |
