# TASK-0061: Diagram of the review and approval of documents

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0061 |
| **Short description** | Diagram of the review and approval of documents |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0014 |

## Motivation

The review and the approval apply to all documents of the AIMS. Section 5 of the policy "Control of
documented information" describes them only as text, which is hard to follow for people who do not work
with the AIMS every day. A diagram shows the steps at a glance.

## Task description

- **Rule on a refused approval:** section 5 of `policy/control-of-documented-information.md` does not say
  what happens if an approval is refused; only the skill `review-documents` does (end of step 4, and
  step 5 for exceptions). Add the rule to the policy before the diagram is drawn (decided by the user on
  2026-12-28): the document is corrected in its branch and submitted for approval again, or the change
  is dropped; until an approval, the version on the main branch stays valid. This means that a document
  in force stays in force unchanged, and a draft stays a draft. Check that the skill does not contradict
  the rule, and add there what is missing.
- **Diagram:** add it as a Mermaid flowchart in a fenced `mermaid` block (decided in TASK-0014) to
  section 5, after an introductory sentence and before the list of the rules. It has two starting
  points, because the text requires a review by the owner only for drafts and for due reviews, not for
  every change:
  1. *Start A:* a draft. It goes to the review by the owner.
  2. *Start B:* a change of the meaning of a document in force. It goes directly to the question in 4.
  3. *Review by the owner,* with or without changes of the content; then the question in 4
  4. *Question:* does the document need an approval (`approval`)?
     - `yes`: approval by a person in one of the roles in `approvers`. If it is given, the branch is
       merged into the main branch. If it is refused, the rule above applies: correct and submit again,
       or drop the change (end).
     - `no`: no approval; the document can be committed directly to the main branch.
  5. *The document is in force* (`status: active`).
  6. *The next review* is due, at the latest on the date in `next_review`; it leads back to 3.
- **Not in the diagram,** to keep it simple: minor changes, the change of the approvers, the withdrawal,
  and the end of exceptions. The text describes them.
- The diagram only illustrates the text and contains no additional rules. The text stays complete, so
  that it can be understood without the diagram, e.g. in an export that does not show diagrams. Say so
  in the introductory sentence.
- **With and without a Git server:** use only words that are correct in both cases, i.e. "branch",
  "approval" and "main branch", but not "pull request" or "Git server". Then the diagram and the new
  rule need no passage in `setup/no-git-server.md`. The passages of section 5 that are listed there must
  still occur exactly once in the policy.
- **Record the decision:** describe the rule on a refused approval and the diagram in
  `aims-development/doc/architecture.md`, topic 3 ("Reviews and first approval"), and adapt the
  sentence in topic 1 that announces the diagram ("A diagram belongs there (TASK-0061)").
- Out of scope: diagrams in other documents, e.g. in the AI policy (decided by the user on
  2026-12-28).

## Acceptance criteria

- [x] Section 5 of the policy contains the rule on a refused approval, including what it means for a
      document in force and for a draft, and the skill `review-documents` does not contradict it.
- [x] Section 5 contains the diagram with both starting points and the steps above. Every step and every arrow has its rule in
      the text of the policy, and the diagram contains neither "pull request" nor "Git server".
- [x] The diagram is displayed correctly on GitHub: after the push, the user opens the policy there and
      confirms that the diagram is complete and readable. Until then, the task is `waiting`.
      *Result:* confirmed by the user on 2026-12-28.
- [x] The setup with and without a Git server works, and a test in
      `aims-development/tests/test_setup_aims.py` checks that both versions of the policy contain the
      diagram.
- [x] The rows of `iso42001-map.md` affected by the change are updated, if their status or links
      change (at least 7.5 is checked).
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:18+0100 | open   | Task created  |
| 2026-12-28T17:29+0100 | in-work | Implementation started |
| 2026-12-28T17:34+0100 | waiting | Waiting for the user's check of the diagram on GitHub after the push |
| 2026-12-28T17:39+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
