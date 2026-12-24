# TASK-0032: Setup skill and setup tasks of the template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0032 |
| **Short description** | Setup skill and setup tasks of the template |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0029, TASK-0031 |

## Motivation

After the initialization, the AI sets up the AIMS with the organization: the setup skill
works through the setup tasks in `setup/`, which tailor the AIMS in place, and the final
setup task sets the AIMS to `operational` (`doc/architecture.md`, topic 1, TASK-0029). The
setup steps of TASK-0017, TASK-0020 and TASK-0023 are added as setup tasks later, so the
setup skill, the layout of a setup task and the final setup task must exist first.

## Task description

- **Setup skill** `setup/skills/setup-aims/SKILL.md` (format of topic 4, `name` and
  `description`): switches the state from `initialized` to `in-setup` as its first step, then
  works through the open setup tasks in their order, and lets scripts or AIMS skills make
  every change of files (topic 4), including the state and the status of the setup tasks.
  `AGENTS.md` tells the AI in the states `initialized` and `in-setup` to read and follow it
  (no native registration, topic 4). The setup scripts are in `setup/scripts/`. *Decided by the
  user:* one script `setup_aims.py` with the commands `next` (shows the next open setup task
  and starts the setup), `done`, `set-name`, `set-iso-source` and `finish [--check]`.
- **Setup tasks** in `setup/tasks/SETUP-<NN>-<slug>.md` with the layout of topic 1 (header
  table with ID, short description and status `open` or `done`; sections *Purpose*,
  *Questions*, *Steps*, *Documents tailored*, *Completion check*). The ID gives the
  order, and the IDs are consecutive (user decision, 2026-12-24, instead of an order row with
  gaps): TASK-0017, TASK-0020 and TASK-0023 insert their setup tasks before the final one and
  renumber the later ones. Add a template or a
  description of the layout for the later setup tasks, and the setup tasks for the values
  that the template has today: the organization's name (the placeholders of TASK-0030) and
  the optional ISO/IEC 42001 source (stored as `iso_source` in the front matter of
  `AGENTS.md`; topic 11). Without a source, only the key is left out: the section between
  `iso-source:begin` and `iso-source:end` always stays, because it also covers personal
  copies in `local-settings.md` (user decision, 2026-12-24). The two comments then have no
  use any more; remove them and adapt the test that expects them.
- **Invalid answers** lead to a clear error and change nothing (user decision, 2026-12-24),
  e.g. an empty name, a name with a line break or one that `scripts/frontmatter.py` does not
  read back unchanged, or a local path to the ISO/IEC 42001 source that does not exist.
- **Commits** (user decision, 2026-12-24): the setup skill makes one commit after each setup
  task, once the user has confirmed its result, so that the setup tasks stay traceable in the
  Git history (topic 1).
- **Final setup task:** it requires a working tree without uncommitted changes, so that a
  failed run can be undone with Git. In this order, it
  1. checks that all other setup tasks are done, that no placeholder is left in the AIMS files
     and that the requirements map is consistent (every requirement with the status
     `implemented` or `verified` has an implementation, and every link exists; topic 6); if a
     check fails, it reports the findings and changes nothing;
  2. removes the sections on the setup from `AGENTS.md` and `README.md` (see *Mentions of the
     setup outside `setup/`*), and sets the state `operational`;
  3. runs the state check for `operational` and, if it passes, removes `setup/`; if it fails,
     it keeps `setup/`, reports the findings and how to undo the changes with Git.
  *Decided by the user:* the command `finish` of `setup_aims.py` does all of this.
- **Checks per state:** extend the state check `setup/scripts/check_state.py` of TASK-0031
  for `in-setup` and `operational` (table in topic 1). The final setup task runs the checks for
  `operational` once and then removes the script with `setup/`: an operational AIMS cannot go
  back, so no state check remains (user decision in TASK-0031). Tests of setup
  scripts are template-only files (`TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`). The state
  check also covers the format of `setup/skills/*/SKILL.md` and the reference in `AGENTS.md`
  (topic 4; user decision, 2026-12-24, instead of the consistency check QA-5).
- **Mentions of the setup outside `setup/`** (user decision, 2026-12-24, instead of marking
  setup-only text and code with comments): everything about the setup, including the
  description of the states and of QA-16, is in `setup/`, described in `setup/README.md`. Only
  `AGENTS.md` and the `README.md` of the AIMS (`setup/starter/`) point to it, each in one
  section "Setup of the AIMS", which `finish` deletes by its heading. Lines in scripts, tests
  and `ruff.toml` that have no effect without `setup/` may stay.
- **Adapt the tests that stay in the AIMS:** `tests/test_aims_content.py` expects exactly the
  placeholders of the template (`EXPECTED_PLACEHOLDERS`), so it fails as soon as the setup
  fills in the organization's name. Move such checks of the unfilled template to a
  template-only test file. `scripts/check.sh` must pass in every state.
- **Tests:** a test sets up a temporary copy of the repository from `initialized` to
  `operational` with fixed answers (initialization, the setup tasks via their scripts, the
  final setup task) and checks the result with the state checks. The unit tests also run on
  Windows in the CI (TASK-0013), so only the parts that call Bash scripts may be skipped if
  the tools are missing (as in `tests/test_init_aims.py`).
- Record the user decisions of this task in `doc/architecture.md` (topics 1 and 11).
- Document the setup in `README.md` and `setup/README.md`, and update the notes that it is
  not implemented yet.
- Out of scope: the setup steps of TASK-0017, TASK-0020 and TASK-0023; the skill that ports
  improvements of the template (TASK-0033).

## Acceptance criteria

- [x] `setup/skills/setup-aims/SKILL.md` exists, switches `initialized` to `in-setup` and works
      through the setup tasks; `AGENTS.md` refers to it in the states `initialized` and
      `in-setup`.
- [x] The layout of a setup task is described in `setup/` and `doc/architecture.md`, and the
      setup tasks for the organization's name and the ISO/IEC 42001 source exist.
- [x] The section on the ISO/IEC 42001 source stays in `AGENTS.md` with and without a
      configured source; tests check both.
- [x] Invalid answers lead to a clear error without any change; tests check the examples of
      the task description.
- [x] The setup skill makes one commit after each setup task confirmed by the user.
- [x] The final setup task sets `operational` only after its check passes, and removes
      `setup/` and the sections "Setup of the AIMS"; tests check a failing check and a
      working tree with uncommitted changes (nothing is changed), a passing check, and that
      `setup/` is kept if the state check for `operational` fails.
- [x] After the setup, no Markdown file mentions `setup/` or the state check (checked by a
      test).
- [x] The state check covers `in-setup` and, for the final setup task, `operational`,
      and the setup tasks (layout, consecutive IDs) and the setup skill; tests check this.
- [x] The setup scripts have tests, and every setup script and the test files for them are
      covered by the existing checks (`SETUP_FILES` in `setup/scripts/check_state.py`,
      `TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`).
- [x] A test sets up a temporary copy from `initialized` to `operational`; the state
      checks for `operational` pass before `setup/` is removed, and `scripts/check.sh` passes
      in the state `in-setup` after the organization's name is set and in the state
      `operational`.
- [x] `doc/architecture.md` records the user decisions of this task.
- [x] `README.md` and `setup/README.md` describe the setup, and no document says any more
      that the setup is not implemented (`README.md`, `AGENTS.md`, `doc/context.md`,
      `doc/buildAndTest.md`, `doc/architecture.md`, topic 1).
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T11:52+0100 | open   | Task created  |
| 2026-12-24T16:59+0100 | in-work | Implementation started |
| 2026-12-24T17:13+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
