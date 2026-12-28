# TASK-0051: Measuring, internal audit, management review, improvement

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0051 |
| **Short description** | Measuring, internal audit, management review, improvement |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0043, TASK-0045, TASK-0049 |

## Motivation

The organization must check regularly whether its AIMS works, and improve it. For a certification,
the internal audit and the management review must have been carried out. The template can
prepare much of this, because most of the data is already in the AIMS.

## Task description

- **Measuring:** define what is measured, how, when and by whom, and keep the results. Propose
  measures that scripts can derive from the AIMS, e.g. overdue reviews, open risks by class,
  open corrective actions, status of the objectives and of the requirements.
- **Internal audit:** an audit programme with interval, scope, criteria, methods and roles, and the
  records of every audit. Auditors do not audit their own work: propose how a small organization
  can achieve this, and what the AI may do in an audit and what must be done by a person.
- **Conformity:** an audited requirement can become `verified` in `iso42001-map.md`; findings become
  nonconformities.
- **Management review:** top management reviews the AIMS regularly. An AIMS skill prepares the input
  from the AIMS (status of earlier actions, changes of the context and of the interested
  parties, nonconformities, measurements, audit results, opportunities for improvement); the
  decisions are recorded and lead to tasks. Add the management review to the evidence of top
  management in `policy/roles.md` and check that the review of the AI policy uses its results
  (TASK-0042). The management review evaluates all AI objectives and records the result in their
  entries (TASK-0043).
- **Continual improvement:** describe how improvements are collected and implemented, based on the
  existing workflow with tasks.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

## Acceptance criteria

- [ ] The measures are defined, and those that can be derived are created by the report runner; a
      test checks them.
- [ ] The audit programme and the templates for the audit plan and report exist; independence of the
      auditors is addressed.
- [ ] The skill for the management review collects all inputs above; a test checks its script in a
      temporary copy.
- [ ] Decisions and findings can be followed to their tasks or corrective actions.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 9.1, 9.2, 9.3 and 10.1).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
