# TASK-0066: Opportunities for the AI systems and the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0066 |
| **Short description** | Opportunities for the AI systems and the AIMS |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0041 |

## Motivation

ISO/IEC 42001, chapter 6.1.1, asks not only for risks, but also for opportunities: what could help the
organization to reach its AI objectives and to improve its AIMS? The risk management (TASK-0041) does not
cover them, because risk classes do not apply to opportunities (split off from TASK-0041 by the user on
2026-12-28).

## Task description

- **Content:** an opportunity contains a description, what it concerns (at least one AI system,
  referenced by its `AIS-` ID, or explicitly the AIMS itself), the decision whether to pursue it with
  its reason, the activities, and the date and result of its evaluations.
- **Register:** use the existing way for registers (`aims-development/doc/architecture.md`, topic 3): a
  directory in `registers/` with a template, an entry in `REGISTERS` of `scripts/registers.py`, and an
  overview by `scripts/reports.py`.
- **Activities** are issues in `issues/`, as for the risks (TASK-0041): there is only one place for work
  that people carry out.
- **Process:** describe in the process document of TASK-0041 how opportunities are identified, decided,
  pursued and evaluated. The sources are the same as for the risks: the issues and the interested
  parties of `policy/context-of-the-organization.md`, the intended use of the AI systems and the AI
  objectives.
- **Skill:** the AI proposes opportunities with reasons and asks the user; the user decides. Propose
  whether the skill `manage-risks` of TASK-0041 is extended or a skill of its own is created.
- **Decisions of the user:** propose options for the open points: who decides on an opportunity and is
  responsible for it, how often opportunities are evaluated, and the skill. Record the decisions in
  `aims-development/doc/architecture.md`.
- **Rules:** the template contains no real opportunities. The texts must be correct with and without a
  Git server (`setup/no-git-server.md`). ISO/IEC 42001 is referenced only by number, never copied.

## Acceptance criteria

- [ ] The process describes how opportunities are identified, decided, pursued and evaluated; it names
      the sources and a role of the role catalog for every step.
- [ ] The register exists with its template and without entries in the AIMS template.
- [ ] Tests check that an opportunity that names neither an AI system nor the AIMS itself, or that names
      an unknown AI system or an unknown issue, is reported as an error.
- [ ] The overview of the opportunities is generated, and `reports/reviews.md` lists the next evaluation of
      every opportunity that is not withdrawn.
- [ ] In an AIMS that was set up from the template, a test creates an opportunity with an activity and
      evaluates it; afterwards `aims-development/scripts/check.sh` passes
      (`aims-development/tests/test_setup_aims.py`).
- [ ] The skill is listed in `AGENTS.md`, section "Operating the AIMS", and the decisions of the user are
      recorded in `aims-development/doc/architecture.md`.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.1.1).
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T17:43+0100 | open   | Task created  |
