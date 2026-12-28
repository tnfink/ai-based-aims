# TASK-0056: Corrections from the second trial setup

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0056 |
| **Short description** | Corrections from the second trial setup |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0034, TASK-0053 |

## Motivation

The second trial setup (TASK-0054) went well, but its examination found two unclear passages in the
policies of the template, a missing rule on the approval, and two gaps in the instructions for the
AI. Every new AIMS starts with them until the template is corrected.

## Task description

- **Interested parties:** `policy/context-of-the-organization.md`, section 4, does not say what "yes"
  in the last column means. State that the AIMS takes the requirement into account, and that the
  requirements map shows how far it is implemented.
- **Systems with documented information:** `policy/control-of-documented-information.md`, section 9,
  says that these systems are listed in the registers, but there is no such register. State that the
  register is set up when it is needed.
- **Change of the approvers:** add the rule to `policy/control-of-documented-information.md`,
  section 5: if a change also changes the key `approvers` of a document, a person in one of the roles
  that were listed *before* the change approves it (decided by the user on 2026-12-28). The skill
  `review-documents` follows this rule when it names the approvers. The answers in the setup are not
  affected: they are given before the first approval.
- **Entries of AI systems with little information:** in the trial, entries of AI systems in operation
  became `active` with "Not known yet." for the intended use, the data and the suppliers. The skill
  `review-documents` lists for each entry what is still "Not known yet." before the owner confirms
  the review. This is only a hint and does not block the review (decided by the user on 2026-12-28).
- **Uses of AI in the context document:** in the trial, the description of the organization named
  three uses of AI, but the register had a fourth AI system. The completion check of
  `setup/tasks/SETUP-06-ai-systems.md` also compares the AI systems with section 1 of the context
  document, tells the user about differences and proposes a correction. The skill `review-documents`
  makes the same comparison when it reviews the context document.
- If a changed passage is also in `setup/no-git-server.md`, change it there, too.
- Out of scope: tracking the problems found in a review (TASK-0049).

## Acceptance criteria

- [ ] Both policies contain the corrected passages and the rule on the change of the approvers.
- [ ] The skill `review-documents` contains the rule on the approvers, the hint on missing
      information and the comparison of the context document with the register.
- [ ] The completion check of `SETUP-06` contains the comparison with section 1 of the context
      document.
- [ ] `setup/no-git-server.md` matches the changed policies; the setup without a Git server still
      works (`aims-development/tests/test_setup_aims.py`).
- [ ] The rows of `iso42001-map.md` affected by the change are updated, if their status or links
      change (at least 4.2 and 7.5 are checked).
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:32+0100 | open   | Task created  |
