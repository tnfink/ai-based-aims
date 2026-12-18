# TASK-0031: AIMS states and the initialization script

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0031 |
| **Short description** | AIMS states and the initialization script |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0029, TASK-0030 |

## Motivation

An organization creates its AIMS by cloning the template; right after the clone, an
initialization script removes the material about aica-ai-ms, wipes the Git history and the
link to the origin, and sets the state `cloned` (`doc/architecture.md`, topics 1 and 9,
TASK-0029). The states make sure that the AI and the checks behave correctly in the template
development, the setup and the operation.

## Task description

- **States:** the front matter key `aims_state` of `AGENTS.md` (values
  `template-development`, `cloned`, `in-setup`, `operational`; topic 1). Add a check, run by
  `scripts/check.sh`, that reads the state and applies the checks of the table in topic 1 for
  `template-development` and `cloned` (the checks for `in-setup` and `operational` are added
  by TASK-0032): e.g. `setup/` complete, no product material in `cloned`. An unknown or
  missing state is an error. Propose the form of the check (e.g. a Python script in
  `scripts/` or part of the unit tests) to the user.
- **Product material:** `setup/product-files.txt` lists the files and directories the
  initialization script removes (topic 1, e.g. the development tasks in `aitasks/`,
  `LICENSE`, `doc/context.md`, `doc/architecture.md`, `doc/qualityobjectives.md`, the tests
  of the template); propose the complete list to the user. A test checks that every listed
  path exists in the state `template-development`.
- **Initialization script** `setup/scripts/init_aims.py` (Python 3.12, standard library only;
  ported from `scripts/init-project.sh` of https://github.com/tnfink/ai-assisted-project-template,
  default mode only, no options), as decided in topic 9: after one explicit confirmation,
  which shows the number of commits to be deleted, it
  1. refuses to run unless the state is `template-development`;
  2. removes the product material and rewrites `README.md` (a short README of the AIMS) and
     the section "About this project" of `AGENTS.md`;
  3. sets the state to `cloned`;
  4. deletes the complete Git history and all remotes, creates a new repository, activates
     the Git hooks and makes one initial commit;
  5. prints the next steps (`git remote add origin <URL>`, start the setup with the AI).
  Without a terminal for the confirmation, it fails (as the original); the tests answer the
  confirmation via standard input.
- **Rules in `AGENTS.md`:** run the initialization script only when the user explicitly asks
  to create an AIMS from the template; only in the state `template-development`, development
  tasks may change the content of `setup/`.
- **Tests** in `tests/`, each on a temporary copy of the repository: the script refuses a
  state other than `template-development`, aborts without confirmation without changing
  anything, and otherwise produces a repository with exactly one commit, no remotes, the
  state `cloned`, no product material, and passing state checks.
- Document the initialization and the states in `doc/buildAndTest.md` and the new checks in
  `doc/qameasures.md`.
- Out of scope: the setup skill, the setup tasks and the states `in-setup` and
  `operational` (TASK-0032).

## Acceptance criteria

- [ ] A check run by `scripts/check.sh` verifies the state and its checks for
      `template-development` and `cloned`; a missing or unknown state fails, and tests check
      this.
- [ ] `setup/product-files.txt` contains the list agreed with the user, and a test checks
      that every listed path exists.
- [ ] `setup/scripts/init_aims.py` exists, has no options, and does steps 1 to 5 of the task
      description after the confirmation; the tests listed in the task description pass.
- [ ] `AGENTS.md` contains the two rules of the task description.
- [ ] `doc/buildAndTest.md` and `doc/qameasures.md` describe the initialization and the
      checks.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T11:52+0100 | open   | Task created  |
