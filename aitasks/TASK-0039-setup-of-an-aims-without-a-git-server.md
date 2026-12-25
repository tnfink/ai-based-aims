# TASK-0039: Setup of an AIMS without a Git server

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0039 |
| **Short description** | Setup of an AIMS without a Git server |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0032 |

## Motivation

In the trial setup (TASK-0036), the organization had no Git server: the AIMS is stored only on
the notebook of the AI Officer. The setup does not provide for this answer: `SETUP-03` asks for
the name and URL of the Git server and offers no alternative, and the policy, `AGENTS.md` and
the starter documents require pull requests. The AI adapted them by hand and did it well, but
every AI would have to work this out anew, with a different result each time, and no test
covers it.

## Task description

- **Regular answer:** `SETUP-03` offers "no Git server" as a regular answer to the question about
  the Git server and asks what is needed instead: where the repository is stored, who has access,
  and how and how often it is backed up.
- **Prepared texts:** the setup provides the texts for an AIMS without a Git server, at least for:
  - storage, access and protection (policy "Control of documented information", sections 2, 6
    and 7, and its overview table),
  - changes and approval without pull requests (sections 4, 5 and 8). In the trial, changes are
    made in a branch and merged with `git merge --no-ff` after the approval; the merge commit
    names the approver, their role and the date,
  - the rules for the AI in `AGENTS.md` (section "Operating the AIMS"): never merge without this
    approval and never invent it,
  - the starter documents `doc/architecture.md`, `doc/context.md` and
    `doc/qualityobjectives.md`, and `README.md`, which tells the user to clone the repository.
- **Form:** propose to the user how the texts are provided (e.g. alternative texts in `setup/`
  that `setup_aims.py` inserts) and let the user decide. The changes are made by a script
  (`doc/architecture.md`, topic 4), and no texts for the other case are left in the AIMS.
- **Reference:** the adapted documents of the trial AIMS, commit "SETUP-03: Management of
  documented information", if the user still has it.
- **Other tasks:** check whether open tasks require a Git server (e.g. TASK-0034, first approval
  by pull request) and adapt them.
- Out of scope: moving an operational AIMS to or from a Git server.

## Acceptance criteria

- [ ] `SETUP-03` offers the answer "no Git server" with the questions it needs; the form of the
      prepared texts is agreed with the user and recorded in `doc/architecture.md`.
- [ ] A test sets up an AIMS without a Git server up to the state `operational`: the policy,
      `AGENTS.md`, `README.md` and the starter documents contain the prepared texts and no rule
      that needs a Git server or pull requests, and `scripts/check.sh` passes.
- [ ] The test of the setup with a Git server still passes, and its result contains no text for an
      AIMS without a Git server.
- [ ] Open tasks that require a Git server are adapted.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 7.5).
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:08+0100 | open   | Task created  |
