# TASK-0020: Generator asks for the context of the organization

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0020 |
| **Short description** | Generator asks for the context of the organization |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0019 |

## Motivation

The document on the context of the organization (ISO/IEC 42001, chapter 4; TASK-0019) is
generated from placeholders that the generator fills with values from the input repository.
Without a guided way to collect these values, the organization has to find out the input keys
and write the input files by hand. Asking the user for the context of the organization right
after the management of documented information (the first step, TASK-0017) makes the
generated AIMS fit the organization from the start, and the context is the basis for the
scope and the later planning (chapters 4.3 and 6).

## Task description

As second step for the generator the context of the organization is asked from the user and
integrated in the configuration of the generation (user's wording).

- **Second step of the setup:** extend the setup skill created by TASK-0026 (in `skills/` of
  this repository) so that, after the first step (management of documented information), it
  asks the user for the context of the organization.
- **Questions:** derive the questions from the placeholders and input keys of the document on
  the context of the organization (TASK-0019), e.g. the internal and external issues, whether
  climate change is a relevant issue, the AI systems with their intended purpose and the
  organization's roles for them, the interested parties and their requirements, which of these
  requirements the AIMS addresses, and the scope of the AIMS. Propose the list of questions to
  the user and let the user decide.
- **Integration in the configuration:** the setup skill writes the answers into the named
  project (the input repository, `doc/architecture.md`, topic 1; TASK-0027) in the input format
  decided in TASK-0019, so that
  the generator substitutes them into the document on the context of the organization.
- Keep the user's answers as given; the skill may propose wording (e.g. for the scope), but the
  user confirms it before it is written.
- Document the second step and the questions where the setup and the input format are
  documented (`doc/buildAndTest.md` and the setup skill).
- Out of scope: further setup steps and changes of the content of the document on the
  context of the organization beyond what the questions need.

## Acceptance criteria

- [ ] The setup skill asks, as its second step after the management of documented
      information, for the context of the organization, with the list of questions agreed with
      the user.
- [ ] The setup skill writes the answers into the named project in the input format of
      TASK-0019.
- [ ] The test project "SW Vendor" contains the context of the organization in the form the
      setup skill writes it, and a test in `tests/` generates an AIMS from it and checks that
      the document on the context of the organization contains these values and no unfilled
      `{{` placeholder.
- [ ] The second step and its questions are documented in `doc/buildAndTest.md` and in the
      setup skill.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T17:35+0100 | open   | Task created  |
