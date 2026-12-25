# TASK-0045: Statement of applicability for the Annex A controls

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0045 |
| **Short description** | Statement of applicability for the Annex A controls |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0041, TASK-0044 |

## Motivation

The statement of applicability lists the necessary controls and says why each control is included
or excluded. It is mandatory and a central document in every audit. So far,
`iso42001-map.md` only tracks how far the controls are implemented and has a note for controls
that do not apply.

## Task description

- **Content:** for every control of Annex A, and for additional controls of the organization:
  included or excluded, the reason, and the status and place of the implementation. Reasons
  refer to risks, impact assessments, legal or other requirements.
- **One source:** avoid a second list to be maintained by hand. Propose to the user how the
  statement and `iso42001-map.md` fit together, e.g. extend the map or generate the statement
  from the map and the risks.
- **Comparison with the risk treatment:** the controls named in the mitigation activities
  (TASK-0041) are compared with the statement: a control that is needed must not be excluded.
- **Approval:** the statement and the plan for the risk treatment, including the remaining
  risks, are approved by the management role the user decides on.
- **Help for the selection:** an AIMS skill goes through the controls with the user and proposes
  reasons from the register of AI systems and the role of the organization, e.g. for an
  organization that only uses purchased AI systems.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

## Acceptance criteria

- [ ] The statement covers all 38 controls of Annex A and can contain additional controls.
- [ ] A check finds a control without a decision or reason, and an excluded control that a
      mitigation activity uses; tests check each case.
- [ ] There is only one place to maintain for each piece of information.
- [ ] The approval of the statement and of the remaining risks is described.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.1.3).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
