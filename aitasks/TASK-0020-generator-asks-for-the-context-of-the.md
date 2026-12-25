# TASK-0020: Setup task: context of the organization

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0020 |
| **Short description** | Setup task: context of the organization |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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

During the setup, after the management of documented information, the context of the
organization is asked from the user and integrated in the AIMS (user's wording, adapted to the
project template of TASK-0029 and the order of the setup tasks).

- **Setup task:** add a setup task in `setup/tasks/` (layout of `setup/README.md`) directly
  after `SETUP-03` (TASK-0017), i.e. as `SETUP-04`, and renumber the final setup task to
  `SETUP-05`. It asks the user for the context of the organization and fills the document
  `policy/context-of-the-organization.md` (TASK-0019) in place.
- **Questions:** derive the questions from the eight placeholders of the document:
  `organization_description`, `external_issues`, `internal_issues`, `climate_change`,
  `interested_parties`, `scope_statement`, `scope_boundaries` and `scope_exclusions`. Do not
  ask for the AI systems: they are recorded in the register of AI systems (TASK-0025). The
  questions are asked in three rounds, because later answers depend on earlier ones (user
  decision, 2026-12-25):

  | Round | Question | Proposal |
  |---|---|---|
  | 1 | What does the organization do, what is its purpose, and what does it use AI for? | none, must be answered |
  | 2 | Which external issues influence the AIMS? | e.g. laws such as the EU AI Act, customer expectations, new technology |
  | 2 | Which internal issues influence the AIMS? | e.g. AI skills, existing policies, contracts |
  | 2 | Is climate change a relevant issue, and why? | the AI proposes an answer with a reason |
  | 2 | Who are the interested parties, what do they require, and does the AIMS address it? | e.g. customers, employees, authorities, suppliers |
  | 3 | What does the AIMS cover, where are its boundaries, and what is excluded and why? | whole organization with all its AI systems, no exclusions |

  In round 2, the AI proposes answers that match the description of the organization; in round
  3, it derives the scope from the answers of round 2. The user corrects and confirms them.
- **Setup skill:** `setup/skills/setup-aims/SKILL.md` asks all questions of a setup task in one
  message; add the exception "unless the setup task defines several rounds".
- **Several lines:** extend the command `setup_aims.py set` so that it can also insert several
  lines, e.g. the rows of a table, from a file: `set <key> --file <file>` (user decision,
  2026-12-25). The AI writes the lines to a temporary file outside the repository.
  Every invalid content (e.g. an empty file or a placeholder) is an error and changes nothing.
  Today, the command accepts a simple text for the placeholder of a table and thereby breaks
  the table: for such a placeholder (on a line of its own below the header of the table), it
  accepts only rows with as many cells as the header has. It accepts several lines only for a
  placeholder that is on a line of its own, never in the front matter or within a sentence.
- **Changes of files** are made by `setup/scripts/setup_aims.py` where values are filled in,
  following `doc/architecture.md`, topic 4, with the command `set` (TASK-0017).
- Keep the user's answers as given; the AI may propose wording (e.g. for the scope), but the
  user confirms it before it is written.
- **Tests:** remove the helper `fill_in_the_context` of `tests/test_setup_aims.py`, which
  fills in the document as long as no setup task does (TASK-0019). A test runs the script with
  fixed answers on a temporary copy of the repository and checks that the document contains
  the answers and no placeholder. If the scenario tests of TASK-0010 exist, extend their
  sample organizations with answers of this setup task.
- The questions are documented only in the setup task. Update the sentence of `README.md` that
  lists what the setup asks for, and describe the extended command in `setup/README.md` and in
  `doc/architecture.md`, topic 1.
- Out of scope: further setup tasks and changes of the content of the document on the
  context of the organization beyond what the questions need.

## Acceptance criteria

- [x] The setup task `SETUP-04`, directly after the setup task of TASK-0017, asks for the
      context of the organization with the questions and rounds of the task description, the
      setup skill allows several rounds, and the
      document on the context of the organization is filled in place; the IDs of the setup
      tasks are consecutive.
- [x] A test runs the script with fixed answers on a temporary copy of the
      repository and checks that the document contains the answers and no placeholder.
- [x] Tests check that `setup_aims.py set` inserts several lines from a file, and that invalid
      content leads to a clear error without any change: an empty file, a placeholder, a simple
      text or a wrong number of cells for a table, and several lines for a placeholder within a
      sentence or in the front matter.
- [x] `tests/test_setup_aims.py` completes the new setup task without the helper
      `fill_in_the_context`, and `scripts/check.sh` passes afterwards in the states
      `in-setup` and `operational`.
- [x] The rows 4.1 to 4.4 of `iso42001-map.md` still have the correct status and links.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T17:35+0100 | open   | Task created  |
| 2026-12-25T13:19+0100 | in-work | Implementation started |
| 2026-12-25T13:20+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
