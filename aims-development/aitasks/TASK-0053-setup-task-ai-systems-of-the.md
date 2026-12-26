# TASK-0053: Setup task: AI systems of the organization

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0053 |
| **Short description** | Setup task: AI systems of the organization |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0023, TASK-0025 |

## Motivation

In the trial setup (TASK-0036), the user already listed the AI systems of the organization, but
they could not be recorded, because the template had no register of AI systems. TASK-0025 created
the register and the skill `add-ai-system` for new entries. The setup should use them, so that an
AIMS already contains the AI systems of the organization when it becomes operational. This part
was separated from TASK-0025 (user decision, 2026-12-25).

## Task description

Adapt the setup, so that it creates the entries of the AI systems in the register (user
decisions, 2026-12-25):

- **New setup task** `setup/tasks/SETUP-06-ai-systems.md` directly after the role
  catalog (`SETUP-05`), following the layout in `setup/README.md`. The final setup task
  `finish-setup` becomes `SETUP-07`.
- **Questions:** it takes over the AI systems the user has named in `SETUP-04` (context of the
  organization), asks whether the list is complete, and asks only for the information that is
  still missing. An organization without AI systems can answer "none"; the register then stays
  empty.
- **Source of the list** (user decision, 2026-12-26): the conversation and
  `policy/context-of-the-organization.md`. Nothing extra is stored in `SETUP-04`: if the setup was
  interrupted, the AI shows the AI systems it found, and the user completes the list.
- **One table for all AI systems** (user decision, 2026-12-26): unlike the skill, which asks one
  topic at a time, the setup asks only for the required information, for all AI systems together
  in one table with proposals. The other information is added during operation.
- **Entries:** they are created with the skill `skills/add-ai-system/SKILL.md` and its script
  `scripts/registers.py`, so that the questions per AI system exist only once. The setup task
  refers to the skill and does not repeat them. Skill and script already work in the state
  `in-setup`. Only the commit differs: step 4 of the skill commits every entry, but in the setup
  all entries and `reports/ai-systems.md` are committed in the one commit of the setup task. The
  setup task says so; the skill stays unchanged, because it remains after the setup.
- **Required information:** the same as in the skill (name, purpose, roles of the organization,
  life cycle state, responsible). Everything else may stay "Not known yet". An entry must not
  contain a `TO-BE-SET(...)` placeholder, because the setup could not be finished otherwise.
- **Status:** the entries stay `draft` in the setup; TASK-0034 describes how they become `active`
  (user decision, 2026-12-26).
- **Existing texts:** `SETUP-04` (question 1 and completion check) and `SETUP-05` (the roles of the
  organization and the AI system owner) say that the AI systems are recorded "later"; they name the
  setup task for the AI systems instead, by its subject and not by its number, so that a later
  renumbering (TASK-0038) does not affect them. Add the AI systems to the sentence "So far, the
  setup asks for ..." in the main `README.md` (`setup/starter/README.md` has no such list).
- **Numbers in the tests:** adapt the number of the final setup task and the number of setup tasks
  and commits in `aims-development/tests/test_setup_aims.py` and
  `aims-development/tests/test_check_state.py`.

Out of scope: changes of the register, its fields or its skill beyond what the setup needs.

## Acceptance criteria

- [x] `setup/tasks/` contains the new setup task as `SETUP-06` and the final setup task as
      `SETUP-07`; `python3 setup/scripts/check_state.py` passes.
- [x] The new setup task takes over the AI systems named in `SETUP-04`, asks whether the list is
      complete, allows the answer "none", refers to the skill `add-ai-system` instead of
      repeating its questions, asks for the required information of all AI systems in one table,
      and says that the entries stay `draft` and belong to the one commit of the setup task.
- [x] `SETUP-04` and `SETUP-05` refer to the setup task for the AI systems instead of "later", and
      the main `README.md` names the AI systems in the list of what the setup asks for.
- [x] `aims-development/tests/test_setup_aims.py` creates two AI systems with
      `scripts/registers.py` during the setup with a Git server and checks that the register and
      `reports/ai-systems.md` contain both and that `aims-development/scripts/check.sh` passes in
      the states `in-setup` and `operational`. The setup without a Git server is finished without
      an AI system, and `check.sh` passes there, too.
- [x] The rows of `iso42001-map.md` for the AI systems (4.1, A.4.2 to A.4.6, A.9.4, A.10.3, A.10.4)
      are checked and updated if the setup task changes their status. They do not link to
      `setup/`, which is removed at the end of the setup.
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T22:22+0100 | open   | Task created  |
| 2026-12-26T20:09+0100 | in-work | Implementation started |
| 2026-12-26T20:10+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
