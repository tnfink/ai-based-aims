# TASK-0043: AI objectives and planned changes of the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0043 |
| **Short description** | AI objectives and planned changes of the AIMS |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0042 |

## Motivation

Without objectives, the organization cannot show whether its AIMS achieves anything, and the risk
assessment has no reference: AI risks are effects on the objectives. Changes of the AIMS must be
planned, too, so that they do not weaken it.

## Task description

- **AI objectives:** document the AI objectives of the organization consistently with the AI
  policy, one entry per objective (planned in `aims-development/doc/architecture.md`, topic 2:
  register of objectives). An objective is measurable where practicable and contains at least:
  what is to be done, resources, responsible role, due date, how the result is evaluated, and
  the current status.
- **Objectives for responsible development and use:** the objectives also cover the responsible
  development (A.6.1.2) and use (A.9.3) of AI systems, e.g. fairness, safety, transparency.
  Provide a list of examples in own words to choose from.
- **Monitoring:** objectives are reviewed regularly; an overview shows all objectives with their
  status.
- **Planned changes:** describe how larger changes of the AIMS are planned (purpose, consequences,
  resources, responsibilities), based on the existing workflow with tasks and approvals.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: the regular evaluation of the whole AIMS (separate task).

## Acceptance criteria

- [ ] An objective can be created with all contents above; a test checks this in a temporary copy.
- [ ] The overview of the objectives is generated and lists their status and due date.
- [ ] The AIMS describes how changes of the AIMS are planned.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.2, 6.3, A.6.1.2 and A.9.3).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
