# TASK-0034: First approval of the AIMS documents after the setup

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0034 |
| **Short description** | First approval of the AIMS documents after the setup |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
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

- **Documents:** all AIMS documents with `approval: yes` and the status `draft`, today
  `policy/control-of-documented-information.md`, `policy/roles.md` and `iso42001-map.md`.
- **Steps the AI guides through:** the organization reviews the documents (suitable and
  adequate, policy section 5); in a branch, `status: active`, `reviewed` and `next_review` are
  set, the latter from the review interval of the policy (TASK-0017); the branch is pushed and
  a pull request is created on the organization's Git server; a person in one of the roles in
  `approvers` (role holders: TASK-0023) approves it, and it is merged. The approval itself is
  always given by a person, never by the AI. The steps must work with every Git server.
- **Without a Git server** (TASK-0039): instead of the pull request, a person in one of the roles in
  `approvers` approves the branch, and it is merged with `git merge --no-ff`; the merge commit names
  the approver, their role and the date (policy section 5 of such an AIMS).
- **Form of the guidance:** propose options to the user and let the user decide, e.g. a
  development task that the final setup task creates in `aims-development/aitasks/` of the new
  AIMS, or an AIMS skill that also covers later approvals and reviews. The setup files cannot be
  used, because `finish` has removed them.
- **Entries of the register of AI systems** (`approval: no`, created as `draft` by the setup,
  TASK-0053, or by the skill `add-ai-system`): they need no approval. The first review by the AI
  system owner sets them to `active` with `reviewed` and `next_review`, committed directly to the
  main branch (user decision, 2026-12-26). The guidance names this step, too.
- **Start:** the end of the setup (the final setup task and the message of `finish`) tells the
  user that the documents are still drafts and how to start the first approval.
- **Changes of the front matter** are made by a script where possible
  (`aims-development/doc/architecture.md`, topic 4); propose the script to the user.
- Out of scope: approving documents automatically; the approval of documents that later tasks
  or the organization add, unless the user chooses a form that covers it.

## Acceptance criteria

- [ ] The form of the guidance is decided by the user and recorded in
      `aims-development/doc/architecture.md`.
- [ ] The guidance exists in this form and covers all steps of the task description, from the
      review to the merged pull request, without depending on a specific Git server, and the
      approval in the merge commit for an AIMS without a Git server.
- [ ] The guidance describes how the first review by the AI system owner sets the entries of the
      register of AI systems to `active`.
- [ ] At the end of the setup, the user is told that the documents are drafts and how to start
      the first approval; a test checks the message of `finish`.
- [ ] A test applies the changes of the front matter to a temporary copy of the repository
      after the setup: every document with `approval: yes` has `status: active` and valid dates
      in `reviewed` and `next_review`, `reports/reviews.md` is up to date, and
      `aims-development/scripts/check.sh` passes.
- [ ] The rows of `iso42001-map.md` affected by the changes (at least 7.5) are updated (status
      and links).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-24T17:26+0100 | open   | Task created  |
