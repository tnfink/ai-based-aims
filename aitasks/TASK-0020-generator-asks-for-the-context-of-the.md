# TASK-0020: Setup task: context of the organization

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0020 |
| **Short description** | Setup task: context of the organization |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0019, TASK-0029, TASK-0032 |

## Motivation

The document on the context of the organization (ISO/IEC 42001, chapter 4; TASK-0019)
contains placeholders that the setup fills in. Without a guided way to collect these values,
the organization has to work out the content and edit the document by hand. Asking the user
for the context of the organization right after the management of documented information
(the setup task of TASK-0017) makes the AIMS fit the organization from the start, and the
context is the basis for the scope and the later planning (chapters 4.3 and 6). During
operation, the document is reviewed and changed like every other document, so a setup task is
sufficient and no AIMS skill is needed (user decision, 2026-12-24, as for TASK-0017).

## Task description

As second step of the setup the context of the organization is asked from the user and
integrated in the AIMS (user's wording, adapted to the project template of TASK-0029).

- **Setup task:** add a setup task in `setup/tasks/` (layout of `setup/README.md`) directly
  after the setup task of TASK-0017 and renumber the later setup tasks. It asks the user for
  the context of the organization and fills the document on the context of the organization
  (TASK-0019) in place.
- **Questions:** derive the questions from the placeholders of the document on the context of
  the organization (TASK-0019), e.g. the internal and external issues, whether climate change
  is a relevant issue, the interested parties and their requirements, which of these requirements
  the AIMS addresses, and the scope of the AIMS. Propose the list of questions to the user
  and let the user decide.
  Offer examples of typical issues and interested parties in the setup task. Do not ask for
  the AI systems: they are recorded in the register of AI systems (TASK-0025).
- **Several lines:** extend the command `setup_aims.py set` so that it can also insert several
  lines, e.g. the rows of a table, from a file; propose the form of the option to the user.
  Every invalid content (e.g. an empty file or a placeholder) is an error and changes nothing.
- **Changes of files** are made by `setup/scripts/setup_aims.py` where values are filled in,
  following `doc/architecture.md`, topic 4; use the command of TASK-0017 if it fits, and
  propose to the user which changes are made by the script.
- Keep the user's answers as given; the AI may propose wording (e.g. for the scope), but the
  user confirms it before it is written.
- **Tests:** remove the helper `fill_in_the_context` of `tests/test_setup_aims.py`, which
  fills in the document as long as no setup task does (TASK-0019). A test runs the script with
  fixed answers on a temporary copy of the repository and checks that the document contains
  the answers and no placeholder. If the scenario tests of TASK-0010 exist, extend their
  sample organizations with answers of this setup task.
- The questions are documented only in the setup task.
- Out of scope: further setup tasks and changes of the content of the document on the
  context of the organization beyond what the questions need.

## Acceptance criteria

- [ ] A setup task in `setup/tasks/`, directly after the setup task of TASK-0017, asks for the
      context of the organization, with the list of questions agreed with the user, and the
      document on the context of the organization is filled in place; the IDs of the setup
      tasks are consecutive.
- [ ] A test runs the script with fixed answers on a temporary copy of the
      repository and checks that the document contains the answers and no placeholder.
- [ ] Tests check that `setup_aims.py set` inserts several lines from a file, and that invalid
      content leads to a clear error without any change.
- [ ] `tests/test_setup_aims.py` completes the new setup task, and `scripts/check.sh` passes
      afterwards in the states `in-setup` and `operational`.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T17:35+0100 | open   | Task created  |
