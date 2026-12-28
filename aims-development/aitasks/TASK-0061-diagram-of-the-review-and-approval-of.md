# TASK-0061: Diagram of the review and approval of documents

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0061 |
| **Short description** | Diagram of the review and approval of documents |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0014 |

## Motivation

The review and the approval apply to all documents of the AIMS. Section 5 of the policy "Control of
documented information" describes them only as text, which is hard to follow for people who do not work
with the AIMS every day. A diagram shows the steps at a glance.

## Task description

- **Rule on a refused approval:** section 5 of `policy/control-of-documented-information.md` does not say
  what happens if an approval is refused; only the skill `review-documents` does (step 4). Add the rule
  to the policy before the diagram is drawn (decided by the user on 2026-12-28): the document is
  corrected in its branch and submitted for approval again, or the change is dropped; until an
  approval, the version on the main branch stays valid. Check that the skill says the same.
- **Diagram:** add it to section 5, after an introductory sentence and before the list of the rules. It
  shows these steps:
  1. a draft, or a change of the meaning of a document that is in force
  2. the review by the owner
  3. with `approval: yes`: the approval by a person in one of the roles in `approvers`, then the merge
     into the main branch; if it is refused, the rule above
  4. with `approval: no`: no approval, the document is committed directly to the main branch
  5. the document is in force (`status: active`)
  6. the next review, at the latest on the date in `next_review`, which leads back to step 2
- **Not in the diagram,** to keep it simple: minor changes, the change of the approvers, the withdrawal,
  and the end of exceptions. The text describes them.
- Use the diagram format decided in TASK-0014.
- The diagram only illustrates the text and contains no additional rules. The text stays complete, so
  that it can be understood without the diagram, e.g. in an export that does not show diagrams. Say so
  in the introductory sentence.
- **With and without a Git server:** use only words that are correct in both cases, i.e. "branch",
  "approval" and "main branch", but not "pull request" or "Git server". Then the diagram and the new
  rule need no passage in `setup/no-git-server.md`. The passages of section 5 that are listed there must
  still occur exactly once in the policy.
- Out of scope: diagrams in other documents, e.g. in the AI policy (decided by the user on
  2026-12-28).

## Acceptance criteria

- [ ] Section 5 of the policy contains the rule on a refused approval, and the skill `review-documents`
      says the same.
- [ ] Section 5 contains the diagram with the six steps above. Every step and every arrow has its rule in
      the text of the policy, and the diagram contains neither "pull request" nor "Git server".
- [ ] The diagram is displayed correctly on GitHub: after the push, the user opens the policy there and
      confirms that the diagram is complete and readable.
- [ ] The setup with and without a Git server works, and both versions of the policy contain the diagram
      (`aims-development/tests/test_setup_aims.py`).
- [ ] The rows of `iso42001-map.md` affected by the change are updated, if their status or links
      change (at least 7.5 is checked).
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:18+0100 | open   | Task created  |
