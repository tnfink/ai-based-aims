# TASK-0047: Management of data for AI systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0047 |
| **Short description** | Management of data for AI systems |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0046 |

## Motivation

The quality and origin of data decide how well and how fairly an AI system works. The AIMS must
show which data is used, where it comes from and how its quality is ensured.

## Task description

- **Process for data management:** rules for data used to develop, improve and operate AI systems:
  selection and acquisition, quality requirements and their check, origin and changes,
  preparation (e.g. cleaning, labelling), and the responsible roles.
- **Documentation of data:** record the data per AI system, e.g. source, rights and restrictions,
  personal data, quality, known bias, preparation. Decide with the user whether data sets get
  a register of their own or are part of the entry of the AI system. The data itself is never
  stored in the AIMS.
- **Connection with the life cycle:** name the stages in which data is checked, and that problems
  with data can lead to a new evaluation of the risks.
- **Fitting the organization:** state what remains for an organization that only uses AI systems
  of others, e.g. rules for the data it enters.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

## Acceptance criteria

- [ ] The process covers acquisition, quality, origin and preparation of data, with responsible
      roles.
- [ ] The data of an AI system can be documented with a template and is linked from its entry in
      the register.
- [ ] The rules for an organization that only uses AI systems are described.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least A.4.3, A.7.2, A.7.3, A.7.4, A.7.5 and A.7.6).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
