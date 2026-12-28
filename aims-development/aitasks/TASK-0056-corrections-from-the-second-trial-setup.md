# TASK-0056: Corrections from the second trial setup

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0056 |
| **Short description** | Corrections from the second trial setup |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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
  that were listed *before* the change approves it (decided by the user on 2026-12-28). "Before" is
  the version on the main branch; this also applies to a draft at its first approval, as in the
  trial. A new document that is not on the main branch yet is approved by the roles it lists itself.
  The same applies to a change of `approval` from `yes` to `no`, because the document could be
  changed without any approval afterwards (decided by the user on 2026-12-28).
  The skill `review-documents` follows this rule in its step 4, when it prepares the table of the
  documents and their approvers. The approvers chosen in `SETUP-05` are not affected, because the
  setup commits them to the main branch before the first approval.
- **Entries of AI systems with little information:** in the trial, entries of AI systems in operation
  became `active` with "Not known yet." for the intended use, the data and the suppliers. The skill
  `review-documents` already asks whether anything is known now (step 2); in addition, it lists for
  each entry the headings of the sections that are still "Not known yet." before the owner confirms
  the review. This is only a hint and does not block the review (decided by the user on 2026-12-28).
- **Uses of AI in the context document:** in the trial, the description of the organization named
  three uses of AI, but the register had a fourth AI system. The completion check of
  `setup/tasks/SETUP-06-ai-systems.md` also compares the AI systems with section 1 of the context
  document, tells the user about differences and proposes a correction. The skill `review-documents`
  makes the same comparison when it reviews the context document. Section 1 describes the uses of AI
  in a few sentences and does not list the single AI systems (`SETUP-04`): a difference is a use that
  is missing or no longer correct, not a missing name. A confirmed correction in the setup is made by
  hand and belongs to the commit of `SETUP-06`; add the context document to its "Documents tailored".
- **AIMS without a Git server:** write the new rule so that it is correct with and without a Git
  server ("approves the change" instead of "approves the pull request"). If a changed passage is also
  in `setup/no-git-server.md`, change it there, too.
- Record the rule on the approvers in `aims-development/doc/architecture.md`, at the decisions on
  reviews and approvals.
- Out of scope: tracking the problems found in a review (TASK-0049).

## Acceptance criteria

- [x] Both policies contain the corrected passages and the rule on the change of the approvers
      and of `approval`.
- [x] The skill `review-documents` contains the rule on the approvers, the hint on missing
      information and the comparison of the context document with the register.
- [x] The completion check of `SETUP-06` contains the comparison with section 1 of the context
      document, and its "Documents tailored" names this document.
- [x] `aims-development/doc/architecture.md` contains the rule on the change of the approvers.
- [x] `setup/no-git-server.md` matches the changed policies; the setup without a Git server still
      works (`aims-development/tests/test_setup_aims.py`).
- [x] The rows of `iso42001-map.md` affected by the change are updated, if their status or links
      change (at least 4.2 and 7.5 are checked).
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:32+0100 | open   | Task created  |
| 2026-12-28T12:38+0100 | in-work | Implementation started |
| 2026-12-28T12:39+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
