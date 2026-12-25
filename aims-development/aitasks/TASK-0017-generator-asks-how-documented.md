# TASK-0017: Setup task: management of documented information

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0017 |
| **Short description** | Setup task: management of documented information |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0016, TASK-0021, TASK-0022, TASK-0029, TASK-0032 |

## Motivation

Before the AIMS is set up, the organization must decide how its documented information is
managed (ISO/IEC 42001, chapter 7.5), because every later AIMS document depends on it. Early
in the setup, the organization should therefore be asked about it, so that the
policy "Control of documented information" (TASK-0016) fits the organization instead of
staying generic.

Since TASK-0029, aica-ai-ms is a project template that is set up in place
(`doc/architecture.md`, topics 1 and 9): a setup task asks the questions and tailors the policy.
There is no AIMS skill for this (user decision, 2026-12-24: "the setup task is sufficient"):
the policy does not stay static but changes to reflect the processes of the organization, and
during operation it is changed like every other document.

## Task description

Ask, as the first setup task about the content of the AIMS (after the name of the organization
and the ISO/IEC 42001 source), how documented information should be managed, and tailor the
policy "Control of documented information" of TASK-0016 in place with the answers.

- **Questions** (user decision, 2026-12-24), each with a proposed default value:

  | Question | Proposed default |
  |---|---|
  | Which Git server hosts the AIMS, and what is its URL? | none, must be answered |
  | How often are documents reviewed? | every 12 months |
  | How long are records kept if nothing else is defined? | 3 years |
  | How do people without access to the Git server get documents? | PDF export on request from the AI Officer |

  Not asked here, because they are decided elsewhere: the meta information keys (fixed by
  `doc/architecture.md`, topic 3, and checked by the tests), and who approves: approvals are
  given by the roles in `approvers`, which name roles of the role catalog (TASK-0022); the
  organization's roles and their holders are set up by TASK-0023.
- **Policy:** add placeholders (format of TASK-0030) for the answers to the text of the policy,
  where they belong (e.g. sections 2, 5, 6 and 8), and to `EXPECTED_PLACEHOLDERS` in
  `tests/test_template_content.py`; today the policy contains no placeholder.
- **Overview table:** add a table at the beginning of the policy, so that its key features are
  quickly identified (user decision, 2026-12-24), e.g. the Git server, how documents are
  approved, the review interval, the retention period and the copies for people without access,
  each with a link to its section. The table is part of the policy and is changed together with
  its text; it is no separate table of settings that a script reads or changes. *Decided by
  the user:* the rows documents, Git server, meta information, changes, approval, review,
  people without access and retention of records.
- **Setup task:** add the setup task in `setup/tasks/`, in the layout of `setup/README.md`,
  directly after `SETUP-02` (source of the ISO/IEC 42001 text), i.e. as `SETUP-03`, and
  renumber the later setup tasks. It contains the questions with their default values; they are
  documented only there. Keep the user's answers as given.
- **Script:** `setup/scripts/setup_aims.py` fills in the answers, in the text and the table.
  *Decided by the user:* the general command `set <key> <value>` fills in the placeholder of a
  given key, which later setup tasks can use, too; it replaces `set-name`.
- **No unfilled placeholders:** after the setup task, the policy contains no placeholder; a
  missing or invalid answer is reported as an error and changes nothing (as in TASK-0032),
  e.g. an empty answer, a line break, a character that breaks the table (`|`) or an invalid URL.
- **Architecture:** `doc/architecture.md`, topic 1, names the management of documented
  information, the context of the organization and the roles as questions that AIMS skills ask
  again during operation; correct this (TASK-0020 and TASK-0023 have no skill either) and
  record the user decisions of this task.
- **Tests:** a test runs the script with fixed answers on a temporary copy of the repository and
  checks that the policy is tailored with the answers and contains no placeholder; tests check
  the errors for missing or invalid answers. `tests/test_setup_aims.py` includes the new setup
  task. If the scenario tests of TASK-0010 exist, extend their sample organizations with
  answers of this setup task.
- Out of scope: an AIMS skill for the management of documented information; the first approval
  of the policy, which keeps the status `draft` (TASK-0034).

## Acceptance criteria

- [x] A setup task in `setup/tasks/`, directly after `SETUP-02`, asks the four questions with
      their proposed default values; the IDs of the setup tasks are consecutive (checked by
      `setup/scripts/check_state.py`).
- [x] The policy "Control of documented information" starts with an overview table of its key
      features with the rows agreed with the user, each linked to its section; the table and
      the text do not contradict each other.
- [x] A test runs the script with fixed answers on a temporary copy of the repository and
      checks that the text and the table of the policy contain the answers and no placeholder.
- [x] Missing or invalid answers lead to a clear error message without any change, and tests
      check the examples of the task description.
- [x] `tests/test_setup_aims.py` completes the new setup task, and `scripts/check.sh` passes
      afterwards in the states `in-setup` and `operational`.
- [x] `doc/architecture.md` records the user decisions of this task and no longer names
      these three topics as AIMS skills.
- [x] The rows of `iso42001-map.md` affected by the changes (at least 7.5) still link the
      policy and have the correct status.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T10:28+0100 | open   | Task created  |
| 2026-12-24T17:29+0100 | in-work | Implementation started |
| 2026-12-24T17:32+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
