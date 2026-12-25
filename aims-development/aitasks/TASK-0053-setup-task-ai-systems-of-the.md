# TASK-0053: Setup task: AI systems of the organization

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0053 |
| **Short description** | Setup task: AI systems of the organization |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0023, TASK-0025 |

## Motivation

In the trial setup (TASK-0036), the user already listed the AI systems of the organization, but
they could not be recorded, because the template had no register of AI systems. TASK-0025 creates
the register and a skill for new entries. The setup should use them, so that an AIMS already
contains the AI systems of the organization when it becomes operational. This part was separated
from TASK-0025 (user decision, 2026-12-25).

## Task description

Adapt the setup, so that it creates the entries of the AI systems in the register (user
decisions, 2026-12-25):

- **New setup task** `SETUP-06` directly after the role catalog (`SETUP-05`), following the layout
  in `setup/README.md`. The final setup task `finish-setup` becomes `SETUP-07`.
- **Questions:** it takes over the AI systems the user has named in `SETUP-04` (context of the
  organization), asks whether the list is complete, and asks only for the information that is
  still missing. An organization without AI systems can answer "none"; the register then stays
  empty.
- **Entries:** they are created with the skill of TASK-0025 and its script, so that the questions
  per AI system exist only once. The setup task refers to the skill and does not repeat them.
  Skill and script must work in the state `in-setup`, too. All AI systems are committed in the
  one commit of the setup task.
- **Required information:** the same as in the skill (name, purpose, roles of the organization,
  life cycle state, responsible). Everything else may stay "Not known yet". An entry must not
  contain a `TO-BE-SET(...)` placeholder, because the setup could not be finished otherwise.
- **Existing texts:** adapt the texts of `SETUP-04` and `SETUP-05` that say that the AI systems and
  the roles of the organization for them are recorded later, and the sentence in `README.md`
  that lists what the setup asks for. Adapt every place that names the number of the final setup
  task or the number of setup tasks (e.g. in `aims-development/tests/`).

Out of scope: changes of the register, its fields or its skill beyond what the setup needs.

## Acceptance criteria

- [ ] `setup/tasks/` contains the new setup task as `SETUP-06` and the final setup task as
      `SETUP-07`; `python3 setup/scripts/check_state.py` passes.
- [ ] The new setup task takes over the AI systems named in `SETUP-04`, asks whether the list is
      complete, allows the answer "none", and refers to the skill of TASK-0025 instead of
      repeating its questions.
- [ ] `SETUP-04` and `SETUP-05` no longer say that the AI systems are recorded later, and
      `README.md` names the AI systems in the list of what the setup asks for.
- [ ] `aims-development/tests/test_setup_aims.py` creates two AI systems during the setup and
      checks that the register and the overview contain both and that
      `aims-development/scripts/check.sh` passes in the states `in-setup` and `operational`; a
      further test finishes the setup without an AI system.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T22:22+0100 | open   | Task created  |
