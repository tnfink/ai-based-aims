# TASK-0049: Incidents, concerns and corrective actions

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0049 |
| **Short description** | Incidents, concerns and corrective actions |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0042, TASK-0058 |

## Motivation

Things go wrong in every organization. The AIMS must make sure that problems with AI systems and
with the AIMS itself are reported, that those affected are informed, and that the causes are
removed, so that the same problem does not happen again.

## Task description

- **Reporting:** a way for employees and external persons to report concerns, incidents and adverse
  effects of AI systems, with protection of the person who reports. Decide with the user how
  confidential reports are kept outside the Git history.
- **Nonconformities and corrective actions:** a process and records for every deviation: what
  happened, immediate reaction, cause, whether it can occur elsewhere, corrective action,
  responsible role, due date and check of the effect. Decide with the user whether these
  actions have the same form as the mitigation activities of TASK-0041, which are issues, and whether they are
  tracked with the issue tracker of TASK-0058.
  *Example from the second trial setup (TASK-0054):* the entry of an AI system that sorts job
  applications says that applicants are not told about the use of AI, but the context document lists
  transparency for applicants as addressed by the AIMS. Such a problem, found e.g. in a review or
  when an entry is changed, must be recorded and tracked until it is solved.
- **Not an incident:** an exception from the rules of the AIMS that was approved in advance; it
  belongs to the register of exceptions. Incidents get a register of their own (decided by the user
  on 2026-12-28).
- **Information for users:** what users of an AI system must know, e.g. purpose, limits, that they
  interact with an AI, and where to get help.
- **Informing others:** when, how and by whom users, authorities and other interested parties are
  informed about incidents and about AI systems. Legal reporting duties are named by the
  organization.
- **Connection:** an incident references the AI system, and leads to a new evaluation of its risks
  where necessary.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

## Acceptance criteria

- [ ] The processes for reports, incidents and corrective actions exist, with responsible roles and
      deadlines.
- [ ] An AIMS skill records a nonconformity with all contents above; a test does this in a
      temporary copy.
- [ ] An overview shows the open corrective actions with their due date.
- [ ] The AIMS describes which information users and other interested parties receive.
- [ ] Confidential reports do not get into the repository.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 10.2, A.3.3, A.8.2, A.8.3, A.8.4 and A.8.5).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
