# TASK-0046: Life cycle and responsible use of AI systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0046 |
| **Short description** | Life cycle and responsible use of AI systems |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0041, TASK-0043 |

## Motivation

Most problems of AI systems arise during development, introduction and operation. The AIMS needs
processes that say what must be done and documented in each stage, both for AI systems the
organization develops and for those it only uses.

## Task description

- **Process for the life cycle:** the stages of an AI system from the idea to its retirement, with
  requirements, documentation of design and development, verification and validation,
  deployment with release criteria, operation and monitoring, technical documentation and
  event logs. For every stage: what is done, who is responsible, which record is created.
- **Process for the responsible use:** what must be checked and approved before an AI system is
  used, rules for the use, and human oversight.
- **Fitting the organization:** an organization that only uses AI systems of others needs much
  less. Structure the process, so that parts that do not apply can be left out during the
  setup, consistently with the statement of applicability.
- **Control of the operation:** describe how the organization makes sure that the processes are
  followed, how changes of an AI system are controlled, and that a change can lead to a new
  evaluation of its risks.
- **Connection:** the register of AI systems (TASK-0025) shows the stage of each AI system and
  links its records.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: data for AI systems, and suppliers and customers (separate tasks).

## Acceptance criteria

- [ ] The processes describe every stage and the use, each with responsible role and records.
- [ ] Templates for the records exist and reference the AI system by its `AIS-` ID.
- [ ] The user has confirmed which parts apply to an organization that only uses AI systems.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 8.1, A.6.1.3, A.6.2.2 to A.6.2.8 and A.9.2).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
