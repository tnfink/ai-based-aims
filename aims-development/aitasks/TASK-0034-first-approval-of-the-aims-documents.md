# TASK-0034: First approval of the AIMS documents after the setup

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0034 |
| **Short description** | First approval of the AIMS documents after the setup |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0023, TASK-0032, TASK-0039, TASK-0053 |

## Motivation

After the setup, the AIMS is `operational`, but its documents still have the status `draft`:
according to the policy "Control of documented information" (sections 4 and 5), a document with
`approval: yes` takes effect only when a person in one of the roles in `approvers` has approved
it: by pull request, or, in an AIMS without a Git server (TASK-0039), before the merge of its
branch, recorded in the merge commit. Without guidance, the organization has to find out
by itself how to put its new AIMS into effect.

## Task description

After the setup, the AI guides the organization through the first approval of all documents by
pull request (user decision, 2026-12-24, from the review of TASK-0017).

- **Documents:** all AIMS documents with `approval: yes` and the status `draft`, found by their
  front matter and not by a fixed list, because later tasks add documents (e.g. TASK-0042). Today:
  `policy/control-of-documented-information.md`, `policy/context-of-the-organization.md`,
  `policy/roles.md` and `iso42001-map.md`. Their `approvers` can differ, because the organization
  chooses them in the setup task for the role catalog.
- **Steps the AI guides through:** the organization reviews the documents (suitable and
  adequate, policy section 5); in a branch, `status: active`, `reviewed` and `next_review` are
  set, the latter from the review interval of the policy (TASK-0017); the branch is pushed and
  a pull request is created on the organization's Git server; a person in one of the roles in
  `approvers` (role holders: TASK-0023) approves it, and it is merged. The approval itself is
  always given by a person, never by the AI. The steps must work with every Git server.
- **Without a Git server** (TASK-0039): instead of the pull request, a person in one of the roles in
  `approvers` approves the branch, and it is merged with `git merge --no-ff`; the merge commit names
  the approver, their role and the date (policy section 5 of such an AIMS).
- **Form of the guidance** (user decision, 2026-12-26): an AIMS skill `review-documents`. It covers
  the first approval, the later regular reviews and the entries of the register of AI systems. The
  setup files cannot be used, because `finish` has removed them.
- **One pull request for all documents** (user decision, 2026-12-26), even if their approvers
  differ, because several would conflict in `reports/reviews.md`. Its description lists which role
  approves which document; it is merged only when every document has its approval.
- **Approver who created the pull request** (user decision, 2026-12-26): some Git servers do not let
  people approve their own pull request. Then the approver writes a comment in the pull request
  with their role and the documents they approve. The policy gets a sentence that allows this.
- **Role without a holder** (user decision, 2026-12-26): the setup allows "not assigned yet". The
  skill checks first that every role in `approvers` has a holder, and has missing ones entered in
  the role catalog; this change is part of the same approval.
- **Entries of the register of AI systems** (`approval: no`, created as `draft` by the setup,
  TASK-0053, or by the skill `add-ai-system`): they need no approval. The first review by the AI
  system owner sets them to `active` with `reviewed` and `next_review`, committed directly to the
  main branch (user decision, 2026-12-26). The guidance names this step, too.
- **Start:** the end of the setup (the final setup task `finish-setup`, the report of the skill
  `setup/skills/setup-aims/SKILL.md` and the message of `setup_aims.py finish`) tells the user
  that the documents are still drafts and how to start the first approval.
- **Script** (user decision, 2026-12-26): `scripts/review.py` changes the front matter (`status`,
  `reviewed`, `next_review`) and refuses invalid dates and withdrawn documents. It also calculates
  the next review date, because a script does this more reliably than an AI. Therefore, the review
  interval of the policy is a number of months that the script can read, and the setup task for
  the documented information asks for it in this form. The owner may choose an earlier date
  (policy, section 5).
- Out of scope: approving documents automatically; a script for the pull request.

## Acceptance criteria

- [x] The skill `skills/review-documents/SKILL.md` covers all steps of the task description, from
      the review to the merged pull request, without depending on a specific Git server, and the
      approval in the merge commit for an AIMS without a Git server. It is registered in
      `AGENTS.md`.
- [x] The skill describes how the first review by the AI system owner sets the entries of the
      register of AI systems to `active`.
- [x] `scripts/review.py` calculates `next_review` from the review interval of the policy; tests
      cover the end of a month, an earlier date chosen by the owner, and refused input (invalid
      dates, withdrawn documents), which changes nothing.
- [x] The setup accepts only a whole number of months as the review interval; a test checks this.
- [x] The policy "Control of documented information" allows the approval by a comment if the
      approver created the pull request, and `setup/no-git-server.md` still fits.
- [x] The decisions are recorded in `aims-development/doc/architecture.md`.
- [x] At the end of the setup, the user is told that the documents are drafts and how to start
      the first approval; a test checks the message of `finish`.
- [x] A test applies the changes of the front matter to a temporary copy of the repository
      after the setup, in which the documents have different `approvers`: every document
      with `approval: yes` has `status: active` and valid dates in `reviewed` and `next_review`,
      an entry of the register of AI systems is `active` after its first review,
      `reports/reviews.md` is up to date, and
      `aims-development/scripts/check.sh` passes.
- [x] The rows of `iso42001-map.md` affected by the changes (at least 7.5) are updated (status
      and links).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-24T17:26+0100 | open   | Task created  |
| 2026-12-26T20:28+0100 | in-work | Implementation started |
| 2026-12-26T20:32+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
