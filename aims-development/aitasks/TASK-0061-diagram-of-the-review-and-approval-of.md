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

- Add a diagram to section 5 of `policy/control-of-documented-information.md`: draft, review, approval,
  in force, next review. It shows that documents with `approval: no` need no approval, and what
  happens if an approval is refused.
- Use the diagram format decided in TASK-0014.
- The diagram only illustrates the text and contains no additional rules. The text stays complete, so
  that it can be understood without the diagram.
- The diagram must be correct with and without a Git server, or its passage is added to
  `setup/no-git-server.md`.
- Out of scope: diagrams in other documents, e.g. in the AI policy (decided by the user on
  2026-12-28).

## Acceptance criteria

- [ ] Section 5 of the policy contains the diagram, and it matches the text.
- [ ] The diagram is displayed correctly on GitHub.
- [ ] The setup with and without a Git server works (`aims-development/tests/test_setup_aims.py`).
- [ ] The rows of `iso42001-map.md` affected by the change are updated, if their status or links
      change (at least 7.5 is checked).
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:18+0100 | open   | Task created  |
