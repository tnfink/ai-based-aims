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
  every change of files (topic 4). `AGENTS.md` tells the AI in the states `initialized` and
  `in-setup` to read and follow it (no native registration, topic 4).
- **Setup tasks** in `setup/tasks/SETUP-<NN>-<slug>.md` with the layout of topic 1 (header
  table with ID, short description, status `open` or `done` and order; sections *Purpose*,
  *Questions*, *Steps*, *Documents tailored*, *Completion check*). Add a template or a
  description of the layout for the later setup tasks, and the setup tasks for the values
  that the template has today: the organization's name (the placeholders of TASK-0030) and
  the optional ISO/IEC 42001 source (stored as `iso_source` in the front matter of
  `AGENTS.md` with the instructions between `iso-source:begin` and `iso-source:end`, or the
  block removed; topic 11).
- **Final setup task:** checks that all setup tasks are done, that no placeholder is left
  and that the requirements map is consistent; only then it removes `setup/`, removes the
  reference to the setup skill from `AGENTS.md` and sets the state `operational`. Propose
  whether the check is a script (e.g. `setup/scripts/`) and how the removal is done.
- **Checks per state:** extend the state check `setup/scripts/check_state.py` of TASK-0031
  for `in-setup` and `operational` (table in topic 1). The final setup task runs the checks for
  `operational` once and then removes the script with `setup/`: an operational AIMS cannot go
  back, so no state check remains (user decision in TASK-0031); remove the leftovers in the
  AIMS too (the step in `scripts/check.sh`, QA-16 in `doc/qameasures.md` and the skill
  `perform-qa-measurements`). Tests of setup scripts are template-only files
  (`TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`). Extend the consistency
  check QA-5 for the format of `setup/skills/*/SKILL.md` and the reference in `AGENTS.md` in
  the states `initialized` and `in-setup` (topic 4).
- **Tests:** a test sets up a temporary copy of the repository from `initialized` to
  `operational` with fixed answers (initialization, the setup tasks via their scripts, the
  final setup task) and checks the result with the state checks.
- Document the setup in `README.md` and `doc/buildAndTest.md`.
- Out of scope: the setup steps of TASK-0017, TASK-0020 and TASK-0023; the skill that ports
  improvements of the template (TASK-0033).

## Acceptance criteria

- [ ] `setup/skills/setup-aims/SKILL.md` exists, switches `initialized` to `in-setup` and works
      through the setup tasks; `AGENTS.md` refers to it in the states `initialized` and
      `in-setup`.
- [ ] The layout of a setup task is described in `setup/` and `doc/architecture.md`, and the
      setup tasks for the organization's name and the ISO/IEC 42001 source exist.
- [ ] The final setup task sets `operational` only after its check passes and removes
      `setup/` and the reference to the setup skill; a test checks both a failing and a
      passing check.
- [ ] The state check covers `in-setup` and, for the final setup task, `operational`; it and
      its references are gone after the setup. QA-5 checks the setup skill; tests
      check this.
- [ ] A test sets up a temporary copy from `initialized` to `operational`; the state
      checks for `operational` pass before `setup/` is removed, and `scripts/check.sh` passes
      afterwards.
- [ ] `README.md` and `doc/buildAndTest.md` describe the setup.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T11:52+0100 | open   | Task created  |
