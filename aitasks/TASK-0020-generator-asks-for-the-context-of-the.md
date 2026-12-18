# TASK-0020: Setup and AIMS skill: context of the organization

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0020 |
| **Short description** | Setup and AIMS skill: context of the organization |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0019, TASK-0029, TASK-0032 |

## Motivation

The document on the context of the organization (ISO/IEC 42001, chapter 4; TASK-0019)
contains placeholders that the setup fills in. Without a guided way to collect these values,
the organization has to work out the content and edit the document by hand. Asking the user
for the context of the organization right after the management of documented information
(the first setup task, TASK-0017) makes the AIMS fit the organization from the start, and the
context is the basis for the scope and the later planning (chapters 4.3 and 6). The context
must be reviewed and updated during operation, so the questions are an AIMS skill that a
setup task runs for the first time (TASK-0029).

## Task description

As second step of the setup the context of the organization is asked from the user and
integrated in the AIMS (user's wording, adapted to the project template of TASK-0029).

- **AIMS skill:** an AIMS skill in `skills/` (format of `doc/architecture.md`, topic 4,
  listed in the section "Operating the AIMS" of `AGENTS.md`) asks the user for the context of
  the organization and fills the document on the context of the organization (TASK-0019) in
  place; it can be run again during operation to update the context.
- **Questions:** derive the questions from the placeholders of the document on the context of
  the organization (TASK-0019), e.g. the internal and external issues, whether climate change
  is a relevant issue, the AI systems with their intended purpose and the organization's
  roles for them, the interested parties and their requirements, which of these requirements
  the AIMS addresses, and the scope of the AIMS. Propose the list of questions to the user
  and let the user decide.
- **Changes of files** are made by scripts where the skill fills in values, following
  `doc/architecture.md`, topic 4; propose to the user which changes are made by a script.
- Keep the user's answers as given; the skill may propose wording (e.g. for the scope), but the
  user confirms it before it is written.
- **Setup task:** add the setup task that runs this skill for the first time in
  `setup/tasks/` (layout of TASK-0032), after the setup task of TASK-0017.
- **Tests:** a test runs the scripts of the skill with fixed answers on a temporary copy of
  the repository and checks that the document contains the answers and no placeholder. If
  the scenario tests of TASK-0010 exist, extend their sample organizations with answers of
  this setup task.
- Document the questions in the skill and the setup task.
- Out of scope: further setup tasks and changes of the content of the document on the
  context of the organization beyond what the questions need.

## Acceptance criteria

- [ ] An AIMS skill asks for the context of the organization, with the list of questions
      agreed with the user, and fills the document on the context of the organization in
      place; it is listed in the section "Operating the AIMS" of `AGENTS.md`.
- [ ] A setup task in `setup/tasks/` runs this skill after the setup task of TASK-0017.
- [ ] A test runs the scripts of the skill with fixed answers on a temporary copy of the
      repository and checks that the document contains the answers and no placeholder.
- [ ] The questions are documented in the skill and the setup task.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T17:35+0100 | open   | Task created  |
