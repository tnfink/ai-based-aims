# TASK-0060: Register of exceptions from the rules of the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0060 |
| **Short description** | Register of exceptions from the rules of the AIMS |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0042 |

## Motivation

The AI policy (TASK-0042) allows exceptions if the AI Officer approves them in advance, but the AIMS
has no place to record them. An exception is a decision that is valid for a certain time, and an
auditor must be able to see it years later. The issue tracker does not fit, because an issue is work
that is finished at some point (decided by the user on 2026-12-28).

## Task description

**Scope:** exceptions from the AI policy and from all other rules of the AIMS, e.g. a team tests an AI
tool for three months before its assessment is finished. Exceptions from legal requirements are not
possible.

**Decisions of the user (2026-12-28);** record them in `aims-development/doc/architecture.md`, topic 3:

- *Approval:* the AI Officer approves an exception. An exception that the AI Officer needs is approved
  by top management, so that nobody approves their own exception.
- *End:* the end of an exception is noticed as a due review: `next_review` of the entry is at the
  latest its end date, so it appears in `reports/reviews.md` and in `python3 scripts/review.py due`.
  An exception that is longer than the review interval is also reviewed in this interval.
- *Skill:* a new AIMS skill `add-exception` creates the entry. The skill `review-documents` leads
  through the approval, the extension and the end.

**Register**

- Create `registers/exceptions/` with one file per entry and the ID prefix `EXC-`. Use the existing
  way for registers (topic 3): a template `templates/registers/exception.md` and an entry in
  `REGISTERS` of `scripts/registers.py`. The AIMS template contains no entry, only `.gitkeep`.
- Front matter, besides the keys of every AIMS document:

  | Key | Content |
  |-----|---------|
  | `rule` | the rule it deviates from: ID of the document and section, e.g. `POL-0004, section Principles` |
  | `applies_to` | for whom it applies, e.g. a department; no names of persons |
  | `ai_systems` | list of the IDs of the AI systems it applies to, e.g. `[AIS-0002]`; `[]` if it concerns none |
  | `start`, `end` | first and last day on which it applies (`YYYY-MM-DD`) |
  | `responsible` | function that is responsible for keeping the conditions |

  `owner` is always `AI Officer` and `approval` is always `yes`. `approvers` is `[AI Officer]`, or
  `[Top management]` for an exception that the AI Officer needs.
- Sections of the entry: "Reason" and "Conditions" (e.g. which data may not be used; "None." is
  possible).
- `scripts/registers.py` so far knows only required text fields and lists, and a fixed owner. Extend it
  in a general way by dates, optional fields, references to entries of another register and the
  approving roles, because the register of risks (TASK-0041) needs dates and references, too. The
  entries of AI systems and their command stay unchanged.

**Life of an exception**

1. *Draft:* `registers.py new exception` creates it with `status: draft`, in the branch of its approval
   (section 4 of `policy/control-of-documented-information.md`), so that an exception that is refused
   never gets into the main branch. It refuses a start date in
   the past, because an exception is approved in advance.
2. *Approval:* like every document with `approval: yes` (section 5 of
   `policy/control-of-documented-information.md`), with and without a Git server. Before the merge, the
   skill checks that the start date has not passed; otherwise the start date is moved.
3. *Review:* `scripts/review.py done` sets `next_review` for an exception to the earlier one of its end
   date and the date calculated from the review interval. The end date may be the day of the review
   itself, e.g. for an exception of one day; after the end date, `done` is refused.
4. *Extension:* a later end date in the same entry. It needs a new approval before the old end date.
5. *End:* after its end date, the exception no longer applies, even if nobody has changed the entry.
   The entry is then set to `status: withdrawn` by hand, after the user has confirmed it.
   This removes it from the due reviews; it stays in the
   register as evidence. This needs no approval, because the approval was valid only until the end date.
   Ending an exception earlier is a change of its meaning and needs an approval.

   State this rule in section 8 of the policy, which otherwise demands an approval for every
   withdrawal. If the passage is also in `setup/no-git-server.md`, change it there, too.

**Report:** `scripts/reports.py` creates `reports/exceptions.md`, an overview of all exceptions with ID,
title, rule, for whom, AI systems, start, end, responsible function and status, the latest end date
first. It also contains the withdrawn ones, because an auditor must be able to see them. It does not
depend on the current date (topic 12).

**Checks** of `registers.py check`: a missing or invalid date, an end before the start, a `next_review`
after the end (e.g. after an exception was shortened by hand), a reference to an
AI system that does not exist, a missing required value, and an approving role other than the two
above.

**Skills and documents**

- `skills/add-exception/SKILL.md`, in the way of `skills/add-ai-system/SKILL.md`: asks for the contents
  above, points out that legal requirements allow no exception, creates the entry, updates the reports
  and then continues with the approval in `review-documents`. It works only in the state `operational`,
  because documents cannot be approved before.
- `skills/review-documents/SKILL.md`: what to do when an exception is due (extend, end, or continue until
  the end date).
- `policy/ai-policy.md`: link the register in the rule on exceptions, and name top management as the
  approver for the AI Officer.
- `AGENTS.md` (skill table), `README.md` (features, skills) and
  `aims-development/doc/architecture.md` (topics 2, 3 and 12).

Rules of the project: `aims-development/doc/architecture.md`, topics 2 to 6; ISO/IEC 42001 is referenced
only by number.

Out of scope: incidents and nonconformities (TASK-0049), exceptions during the setup, and a common
timeline of all events.

## Acceptance criteria

- [x] The decisions listed above are recorded in `aims-development/doc/architecture.md`.
- [x] `scripts/registers.py` creates an exception, also one without AI systems and one approved by top
      management, and refuses a start date in the past. Tests cover this and every error listed under
      "Checks"; the tests of the register of AI systems still pass.
- [x] A test shows that `scripts/review.py done` sets `next_review` to the end date of a short exception
      and to the calculated date of a long one, that it accepts an exception that ends on the day of the
      review and refuses one that has ended, that an exception is due on its end date, and that a
      withdrawn one is not due any more.
- [x] `reports/exceptions.md` shows all exceptions, including the withdrawn ones, with the contents above;
      a test covers it, also without any entry.
- [x] The skill `add-exception` exists and is registered in `AGENTS.md`, and `review-documents` describes
      the approval, the extension and the end of an exception.
- [x] `policy/ai-policy.md` links to the register and names both approvers, and
      `policy/control-of-documented-information.md` contains the rule on the end of an exception; both are
      correct with and without a Git server.
- [x] The AIMS template contains no exception. In an AIMS that was set up from the template, a test
      creates, approves and ends an exception; afterwards `aims-development/scripts/check.sh` passes
      (`aims-development/tests/test_setup_aims.py`).
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least A.2.2, which TASK-0042
      leaves `partial` only because of the missing register).
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:18+0100 | open   | Task created  |
| 2026-12-28T16:54+0100 | in-work | Implementation started |
| 2026-12-28T16:59+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
