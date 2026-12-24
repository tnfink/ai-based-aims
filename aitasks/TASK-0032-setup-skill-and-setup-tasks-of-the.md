# TASK-0032: Setup skill and setup tasks of the template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0032 |
| **Short description** | Setup skill and setup tasks of the template |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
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
  (no native registration, topic 4). The setup scripts are in `setup/scripts/`; propose to the
  user which scripts there are.
- **Setup tasks** in `setup/tasks/SETUP-<NN>-<slug>.md` with the layout of topic 1 (header
  table with ID, short description, status `open` or `done` and order; sections *Purpose*,
  *Questions*, *Steps*, *Documents tailored*, *Completion check*). The order row, not the ID,
  gives the order; leave gaps, so that TASK-0017, TASK-0020 and TASK-0023 can insert their
  setup tasks before the final one without changing IDs. Add a template or a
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
  2. removes the reference to the setup skill from `AGENTS.md` and all other setup-only text
     and code (see *Setup-only text and code*), and sets the state `operational`;
  3. runs the state check for `operational` and, if it passes, removes `setup/`; if it fails,
     it keeps `setup/`, reports the findings and how to undo the changes with Git.
  Propose whether the check is a script (e.g. `setup/scripts/`) and how the removal is done.
- **Checks per state:** extend the state check `setup/scripts/check_state.py` of TASK-0031
  for `in-setup` and `operational` (table in topic 1). The final setup task runs the checks for
  `operational` once and then removes the script with `setup/`: an operational AIMS cannot go
  back, so no state check remains (user decision in TASK-0031). Tests of setup
  scripts are template-only files (`TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`). Extend
  the consistency check QA-5 for the format of `setup/skills/*/SKILL.md` and the reference in
  `AGENTS.md` in the states `initialized` and `in-setup` (topic 4).
- **Setup-only text and code** outside `setup/` is marked with a comment, and the final setup
  task deletes everything marked (user decision, 2026-12-24): at least in `AGENTS.md`,
  `README.md` and `doc/architecture.md` (both in the versions of `setup/starter/`),
  `doc/buildAndTest.md`, `doc/qameasures.md` (QA-16), the skill `perform-qa-measurements`
  (QA-16), `scripts/check.sh`, `scripts/check-consistency.sh` (the extension of
  QA-5), `scripts/test.sh` and `ruff.toml`. Propose the form of the
  marking to the user; it must also work for single table rows and be invisible in the
  rendered Markdown. Harmless leftovers in `scripts/reports.py` and the Python tests that
  stay in the AIMS may remain.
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
- Document the setup in `README.md` and `doc/buildAndTest.md`, and update the notes that it is
  not implemented yet.
- Out of scope: the setup steps of TASK-0017, TASK-0020 and TASK-0023; the skill that ports
  improvements of the template (TASK-0033).

## Acceptance criteria

- [ ] `setup/skills/setup-aims/SKILL.md` exists, switches `initialized` to `in-setup` and works
      through the setup tasks; `AGENTS.md` refers to it in the states `initialized` and
      `in-setup`.
- [ ] The layout of a setup task is described in `setup/` and `doc/architecture.md`, and the
      setup tasks for the organization's name and the ISO/IEC 42001 source exist.
- [ ] The section on the ISO/IEC 42001 source stays in `AGENTS.md` with and without a
      configured source; tests check both.
- [ ] Invalid answers lead to a clear error without any change; tests check the examples of
      the task description.
- [ ] The setup skill makes one commit after each setup task confirmed by the user.
- [ ] The final setup task sets `operational` only after its check passes, and removes
      `setup/` and all marked setup-only text and code; tests check a failing check and a
      working tree with uncommitted changes (nothing is changed), a passing check, and that
      `setup/` is kept if the state check for `operational` fails.
- [ ] After the setup, `setup/` and the state check are mentioned only in
      `scripts/reports.py` and in Python tests (checked by a test).
- [ ] The state check covers `in-setup` and, for the final setup task, `operational`. QA-5
      checks the setup skill; tests check this.
- [ ] The setup scripts have tests, and every setup script and the test files for them are
      covered by the existing checks (`SETUP_FILES` in `setup/scripts/check_state.py`,
      `TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`).
- [ ] A test sets up a temporary copy from `initialized` to `operational`; the state
      checks for `operational` pass before `setup/` is removed, and `scripts/check.sh` passes
      in the state `in-setup` after the organization's name is set and in the state
      `operational`.
- [ ] `doc/architecture.md` records the user decisions of this task.
- [ ] `README.md` and `doc/buildAndTest.md` describe the setup, and no document says any more
      that the setup is not implemented (`README.md`, `AGENTS.md`, `doc/context.md`,
      `doc/buildAndTest.md`, `doc/architecture.md`, topic 1).
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T11:52+0100 | open   | Task created  |
