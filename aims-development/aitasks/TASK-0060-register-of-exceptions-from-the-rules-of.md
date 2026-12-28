# TASK-0060: Register of exceptions from the rules of the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0060 |
| **Short description** | Register of exceptions from the rules of the AIMS |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0042 |

## Motivation

The AI policy (TASK-0042) allows exceptions if the AI Officer approves them in advance, but the AIMS
has no place to record them. An exception is a decision that is valid for a certain time, and an
auditor must be able to see it years later. The issue tracker does not fit, because an issue is work
that is finished at some point (decided by the user on 2026-12-28).

## Task description

- **Register:** create `registers/exceptions/` with one file per entry and the ID prefix `EXC-`. Use
  the existing way for registers (`aims-development/doc/architecture.md`, topic 3): a template in
  `templates/registers/` and an entry in `REGISTERS` of `scripts/registers.py`.
- **Scope:** exceptions from the AI policy and from all other rules of the AIMS, e.g. a team tests an
  AI tool for three months before its assessment is finished. Exceptions from legal requirements are
  not possible.
- **Content of an entry:** the rule it deviates from, the reason, for whom and for which AI systems it
  applies, the start and the end date, the responsible function, and conditions, if there are any.
- **Approval:** an exception is approved before it starts. By default, the AI Officer approves it.
- **End:** an exception ends on its end date. An extension needs a new approval.
- **Report:** `scripts/reports.py` creates an overview of all exceptions with their end dates. Reports
  do not depend on the current date (topic 12).
- **Checks:** a missing or invalid date, an end before the start, and a reference to an AI system that
  does not exist are found automatically.
- Link the register in the rule on exceptions of `policy/ai-policy.md`, and add it to `AGENTS.md`.
- **Decide with the user before the implementation:**
  - who approves an exception that the AI Officer needs;
  - how the end of an exception is noticed, e.g. as a due review in `reports/reviews.md`;
  - whether an AIMS skill creates an exception, or an existing skill is extended.
- The template contains no entry. Rules of the project: `aims-development/doc/architecture.md`, topics
  2 to 6; ISO/IEC 42001 is referenced only by number.
- Out of scope: incidents and nonconformities (TASK-0049), and a common timeline of all events.

## Acceptance criteria

- [ ] The decisions listed above are agreed with the user and recorded in
      `aims-development/doc/architecture.md`.
- [ ] `scripts/registers.py` creates and checks exceptions; tests cover the checks listed above.
- [ ] The overview in `reports/` shows all exceptions with their end dates; a test covers it.
- [ ] `policy/ai-policy.md` links to the register, and `AGENTS.md` describes how to record an exception.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least A.2.2).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:18+0100 | open   | Task created  |
