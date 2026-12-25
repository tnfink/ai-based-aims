# TASK-0052: Move the development files to aims-development/

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0052 |
| **Short description** | Move the development files to aims-development/ |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0013, TASK-0037, TASK-0039 |

## Motivation

The main directory of the repository contains the files of the AIMS next to the files used only
to develop it: `doc/`, `aitasks/`, `tests/` and most scripts. Humans, e.g. employees and
auditors, cannot see which files belong to the AIMS. If the development files are in a
subdirectory of their own, it is clear that they do not belong to the AIMS itself. `AGENTS.md`
already separates "Operating the AIMS" and "Changing the AIMS"; the directories should do the
same.

The move should be done early: every open task that extends the AIMS adds references to the
current paths, and an AIMS created before the move would have to be moved separately.

## Task description

Move the development files to the new directory `aims-development/` (decision of the user,
2026-12-25), with `git mv`, so that their history can be followed:

| Today | New |
|-------|-----|
| `doc/` | `aims-development/doc/` |
| `aitasks/` | `aims-development/aitasks/` |
| `tests/` | `aims-development/tests/` |
| `scripts/tasks.sh`, `scripts/check.sh`, `scripts/test.sh`, `scripts/check-consistency.sh` | `aims-development/scripts/` |

**These stay where they are:**

- `scripts/reports.py` and `scripts/frontmatter.py`: AIMS scripts.
- `skills/` with all skills: `.claude/skills` is one symbolic link to `skills/`, and the two
  skills tables in `AGENTS.md` already separate the AIMS skills from the development skills.
- `setup/`: it is removed at the end of the setup.
- Files that tools or readers expect in the main directory, e.g. `AGENTS.md`, `CLAUDE.md`,
  `README.md`, `LICENSE`, `ruff.toml`, `.gitignore`, `.gitattributes`, `.githooks/`, `.github/`.

**Adapt everything that uses the old paths:**

- **Development scripts:** they find the root of the repository from their own location, which is
  one level deeper now. `check-consistency.sh` must check the shell scripts in both script
  directories. The error messages, help texts and the template of `tasks.sh` show the new
  paths. They must still work from every working directory.
- **Unit tests:** `aims-development` is not a valid name of a Python package. Keep `tests` as the
  package, e.g. `python3 -m unittest discover -s aims-development/tests -t aims-development`,
  and use the same command in `check.sh`, in the workflow and in the documentation. A run that
  finds no tests must not count as passed.
- **Other code and configuration:** `EXCLUDED_DIRS` in `scripts/reports.py` (no report lists a
  development file), `setup/scripts/` (`TEMPLATE_ONLY_FILES` and the starter documents in
  `init_aims.py`, the search for files in `check_state.py`), the location of the starter
  documents in `setup/starter/`, `.github/workflows/checks.yml`, `.gitignore` (lock file of
  `tasks.sh`), `ruff.toml` and `.githooks/`, as far as they contain such paths.
- **Documents:** `AGENTS.md` (both layouts and all paths), `README.md`, all documents in `doc/`,
  `setup/`, the AIMS documents, and all skills in `skills/`.
- **Tasks that are not completed:** adapt their paths. If one is `in-work`, tell the user instead
  of changing it. Completed tasks keep the old paths, because they document the past; only
  Markdown links that would be broken by the move are corrected.

Record the decision in `doc/architecture.md` (topics 1 and 2) with the reasons, the alternatives
(only a sentence in the policy; moving only the three directories; splitting `skills/`, too)
and the note that completed tasks and older commits name the old paths. Adapt the starter
version of the document as well.

The move touches almost all files. Before starting, make sure that there are no uncommitted
changes, and ask the user whether other sessions are working in the repository.

Out of scope: splitting `skills/`, changes of the content of the documents beyond the paths, the
description of the structure in the policy (TASK-0035), and moving AIMS that already exist.

## Acceptance criteria

- [ ] The files are at the new places of the table; `doc/`, `aitasks/` and `tests/` do not exist
      in the main directory, and `scripts/` contains only the AIMS scripts.
- [ ] `git log --follow` shows the history from before the move for one moved file of each row
      of the table.
- [ ] `aims-development/scripts/check.sh` passes, also when it is called from another working
      directory, and runs at least as many unit tests and script tests as before the move (note
      both numbers here).
- [ ] The consistency checks find a syntax error in a shell script in each of the two script
      directories; tests check this.
- [ ] `tasks.sh` creates, lists and changes tasks in `aims-development/aitasks/`.
- [ ] No report in `reports/` lists a file of `aims-development/`; a test checks this.
- [ ] In a temporary copy of the repository, the initialization and the complete setup work, and
      `check.sh` passes in the states `initialized`, `in-setup` and `operational`.
- [ ] No file except completed tasks names one of the old paths (checked with `git grep` for
      `doc/`, `aitasks/`, `tests/` and the four moved scripts; the description of the move in
      the architecture and in this task are exceptions).
- [ ] `aims-development/doc/architecture.md` records the decision, the reasons and the
      alternatives; the starter version describes the new structure.
- [ ] `iso42001-map.md` is updated, if the change affects the implementation links of an
      ISO/IEC 42001 requirement or Annex A control.
- [ ] After the push, the workflow `Checks` passes on GitHub on all systems.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T17:29+0100 | open   | Task created  |
