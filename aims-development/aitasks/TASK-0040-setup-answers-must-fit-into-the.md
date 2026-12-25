# TASK-0040: Setup answers must fit into the sentences of the documents

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0040 |
| **Short description** | Setup answers must fit into the sentences of the documents |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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
- Adapt the text around the placeholders and the instructions of the setup tasks, so that every
  answer fits. The placeholders were read with their proposed answers during the review of this
  task (2026-12-25), with this result:

  | Placeholder | Finding | Change |
  |---|---|---|
  | `git_server`, `git_server_url`, `document_copies` | fit | none |
  | `review_interval` | the cell of the overview table starts in lower case ("every 12 months, at the latest ..."), unlike the other cells | start the cell with fixed text, e.g. "Interval: " |
  | `retention_period` | fits with "3 years" | only the proposal, see above |
  | `organization_description`, `climate_change`, `scope_statement` | are complete sentences, but nothing says so | instruction in `SETUP-04`: complete sentences with a period at the end |
  | `external_issues`, `internal_issues`, `interested_parties` | table rows; fit | instruction in `SETUP-04`: no period at the end of a cell |
  | `scope_boundaries` | a list directly below a line of text is not shown as a list by every Markdown program | add an empty line before the placeholder in the policy |
  | `scope_exclusions` | "none" fits without a period, exclusions with reasons are sentences | instruction in `SETUP-04`: "none", or complete sentences with a period at the end |

- `SETUP-03` already says that its answers are parts of sentences without a period at the end; this
  stays.
- Out of scope: changing answers automatically by script; texts for an AIMS without a Git server
  (TASK-0039).

## Acceptance criteria

- [x] The proposal for the retention period in `SETUP-03` is "3 years", without a condition.
- [x] The changes of the table above are made in both policies and in `SETUP-04`.
- [x] Both policies have been filled in with the proposed answers, or with an example where there
      is none, in a temporary copy of the repository; every sentence, table cell and list with
      an answer reads correctly, including the punctuation.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:08+0100 | open   | Task created  |
| 2026-12-25T17:13+0100 | in-work | Implementation started |
| 2026-12-25T17:14+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
