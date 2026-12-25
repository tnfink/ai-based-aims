# TASK-0052: Move the development files to aims-development/

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0052 |
| **Short description** | Move the development files to aims-development/ |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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

**Paths in texts:** as today, paths in documents, skills, tasks and comments are relative to the
root of the repository, e.g. `aims-development/doc/architecture.md`; also inside
`aims-development/`. Only the targets of Markdown links are relative to the file.

**Adapt everything that uses the old paths:**

- **Development scripts:** they find the root of the repository from their own location, which is
  one level deeper now. `check-consistency.sh` must check the shell scripts in both script
  directories. The error messages, help texts and the template of `tasks.sh` show the new
  paths. They must still work from every working directory. `test.sh` builds small test
  repositories with the old layout: use the new one.
- **Unit tests:** `aims-development` is not a valid name of a Python package. Keep `tests` as the
  package and run it from the root of the repository with
  `python3 -m unittest discover -s aims-development/tests -t aims-development` (tried in a
  copy). Use this command in `check.sh`, in the workflow and in the documentation. The root of
  the repository is computed in `__init__.py`, `aims_documents.py` and `test_stdlib_only.py`;
  `test_setup_aims.py` starts `python3 -m unittest tests.test_role_catalog` in a copy.
- **Other code and configuration:** `EXCLUDED_DIRS` in `scripts/reports.py` (no report lists a
  development file); in `setup/scripts/`, `TEMPLATE_ONLY_FILES`, `STARTER_FILES` and the text
  `ABOUT` in `init_aims.py`, and `files_with_placeholders` in `check_state.py`; the starter
  documents, which move to `setup/starter/aims-development/doc/`; the headings and passages of
  `setup/no-git-server.md`, which name the files by their path; `.github/workflows/checks.yml`;
  `.gitignore` (lock file of `tasks.sh`); and `src` in `ruff.toml`, which needs
  `aims-development`, so that Ruff knows the package `tests`.
- **Documents:** `AGENTS.md` (both layouts and all paths), `README.md`, all documents in `doc/`,
  `setup/`, the AIMS documents, and all skills in `skills/`.
- **Tasks that are not completed:** adapt their paths (today TASK-0008 to TASK-0011, TASK-0014,
  TASK-0025, TASK-0033 to TASK-0035, TASK-0038 and TASK-0041 to TASK-0051). If one is `in-work`,
  tell the user instead of changing it. Completed tasks keep the old paths, because they
  document the past; only Markdown links that the move breaks are corrected (today one in
  TASK-0024).

**Checks that would pass without checking anything:** with an old path, these do not fail, but
find no files. Adapt them and make sure that they find files again:

- QA-2 (`scripts/*.sh`) and QA-4 (`aitasks/`) in `check-consistency.sh`,
- `CHECKED_DIRS` in `test_stdlib_only.py` (the tests themselves are no longer checked),
- the search for placeholders in `doc/` in `check_state.py`.

After the move, delete the remains that Git ignores in the old directories (e.g.
`tests/__pycache__/`), but look first whether they contain anything else.

Record the decision in `doc/architecture.md` (topics 1 and 2) with the reasons, the alternatives
(only a sentence in the policy; moving only the three directories; splitting `skills/`, too)
and the note that completed tasks and older commits name the old paths. Adapt the starter
version of the document as well.

The move touches almost all files. Before starting, make sure that there are no uncommitted
changes, and ask the user whether other sessions are working in the repository. Make the move
and all adaptations in one commit, so that the checks pass in every commit.

Out of scope: splitting `skills/`, changes of the content of the documents beyond the paths, the
description of the structure in the policy (TASK-0035), and moving AIMS that already exist.

## Acceptance criteria

- [x] The files are at the new places of the table; `doc/`, `aitasks/` and `tests/` do not exist
      in the main directory, and `scripts/` contains only the AIMS scripts.
- [x] Git recognizes every moved file as renamed (checked with `git diff --cached -M --summary`
      before the commit, without a pair of `delete` and `create` for a moved file).
- [x] `aims-development/scripts/check.sh` passes, also when it is called from another working
      directory, and runs at least as many unit tests and script tests as before the move
      (2026-12-25: 81 unit tests; note all numbers here). Before the move: 81 unit tests and 135
      script tests; after it: 81 and 136, called from another directory.
- [x] The consistency checks find a syntax error in a shell script in each of the two script
      directories; tests check this.
- [x] A test or a trial with a deliberate error shows that these checks find files again: an unknown
      dependency in a task (QA-4), an import of a package outside the standard library in
      `aims-development/tests/`, and a placeholder in a document in `aims-development/doc/`.
- [x] `tasks.sh` creates, lists and changes tasks in `aims-development/aitasks/`.
- [x] No report in `reports/` lists a file of `aims-development/`; a test checks this.
- [x] In a temporary copy of the repository, the initialization and the complete setup work, with
      and without a Git server, and `check.sh` passes in the states `initialized`, `in-setup` and
      `operational`.
- [x] No file except completed tasks names one of the old paths. Checked with the following
      command; the only exceptions are the description of the move in the architecture and in
      this task, and names that do not mean these directories:

      ```bash
      git grep -nP '(?<![\w/.-])((doc|aitasks|tests)/|scripts/(tasks|check|test|check-consistency)\.sh)'
      ```

- [x] `aims-development/doc/architecture.md` records the decision, the reasons and the
      alternatives; the starter version describes the new structure.
- [x] `iso42001-map.md` is updated, if the change affects the implementation links of an
      ISO/IEC 42001 requirement or Annex A control.
- [x] The workflow `Checks` passes on GitHub on all systems. This needs a commit and a push: ask the
      user for them when all other criteria are met.
      Passed on all six jobs for commit `3be4cec`:
      https://github.com/tnfink/ai-based-aims/actions/runs/51817387634

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T17:29+0100 | open   | Task created  |
| 2026-12-25T17:44+0100 | in-work | Implementation started |
| 2026-12-25T17:50+0100 | waiting | Waiting for the user's consent to commit and push, for the check on GitHub |
| 2026-12-25T18:02+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
