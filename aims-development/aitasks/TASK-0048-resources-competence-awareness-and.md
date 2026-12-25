# TASK-0048: Resources, competence, awareness and communication

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0048 |
| **Short description** | Resources, competence, awareness and communication |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0023, TASK-0042 |

## Motivation

An AIMS only works if the people know it, have the necessary skills and the time for it. The
standard requires evidence of the competence, e.g. in the form of training records.

## Task description

- **Resources:** describe how the resources for the AIMS are determined and provided.
- **Competence:** define the necessary competence per role of the role catalog, compare it with
  the existing one, plan measures such as training, check their effect, and keep the evidence.
  The architecture plans a register of competences (`aims-development/doc/architecture.md`,
  topic 2).
- **Personal data:** training records are personal data and hard to remove from the Git history.
  Propose how the AIMS keeps the evidence without names, e.g. by references to the personnel
  system (see the policy "Control of documented information", section 7).
- **Awareness:** everyone who works with AI knows the AI policy, their own contribution and the
  consequences of not following the rules. Provide a short text or training outline that the
  organization can use.
- **Communication:** a plan of what is communicated about the AIMS, when, to whom, how and by whom,
  internally and externally.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

## Acceptance criteria

- [ ] The necessary competence is defined for every role of the role catalog that a person holds.
- [ ] The AIMS describes how competence is checked and where the evidence is kept, without storing
      unnecessary personal data.
- [ ] The communication plan and the text for the awareness exist.
- [ ] The review report lists the regular evaluation of the competences.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 7.1, 7.2, 7.3, 7.4 and A.4.6).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
