# TASK-0040: Setup answers must fit into the sentences of the documents

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0040 |
| **Short description** | Setup answers must fit into the sentences of the documents |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0020 |

## Motivation

In the trial setup (TASK-0036), two answers did not fit into the text around their placeholder:

- The retention period reads "3 years; longer if legal or contractual requirements demand it, if
  nothing else is defined", because the proposed answer in `SETUP-03` contains a condition that
  the overview table and section 8 of the policy already add.
- The scope statement ends without a period. `SETUP-03` tells the AI to leave out a period at the
  end, but `SETUP-04` does not say how its answers should end.

Every organization that accepts the proposals would get these flaws in its policies.

## Task description

- Correct the proposal for the retention period in `SETUP-03` to "3 years"; section 8 of the policy
  already covers legal and contractual requirements.
- Check every placeholder of `policy/control-of-documented-information.md` and
  `policy/context-of-the-organization.md` with its proposed answer: the sentence or table cell
  must read correctly with it, including the punctuation.
- State in `SETUP-04` which answers are complete sentences and which are parts of sentences, or
  change the text around the placeholders so that no such rule is needed.
- Out of scope: changing answers automatically by script.

## Acceptance criteria

- [ ] The proposal for the retention period contains no condition that the policy already adds.
- [ ] Every placeholder of both policies has been read with its proposed answer or, if there is
      none, with an example, and the sentence or table cell is correct.
- [ ] `SETUP-03` and `SETUP-04` make clear for every answer how it ends, or the text around the
      placeholders makes this unnecessary.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:08+0100 | open   | Task created  |
