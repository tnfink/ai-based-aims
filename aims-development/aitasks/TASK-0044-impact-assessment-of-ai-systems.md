# TASK-0044: Impact assessment of AI systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0044 |
| **Short description** | Impact assessment of AI systems |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0041 |

## Motivation

An AI system can harm people who have nothing to do with the organization. The impact assessment
looks at these consequences for individuals, groups and society, while the risk assessment
(TASK-0041) mainly looks at the objectives of the organization. The standard requires both, and
the results of the impact assessment must be considered in the risk assessment.

## Task description

- **Process:** describe when an impact assessment is made (before the use of an AI system, at
  planned intervals, before important changes), who makes it and who is involved.
- **Content of an assessment:** the AI system, its intended use and foreseeable misuse, the
  technical and social context, the affected individuals and groups, positive and negative
  consequences for them and for society, and measures. Provide a template with questions in
  own words.
- **Records:** every assessment is kept and references the AI system by its `AIS-` ID; earlier
  assessments stay visible. Decide how long they are kept.
- **Connection with the risks:** extend the process and the skills of TASK-0041, so that the
  results are considered in the classification of the risks, and an assessment can lead to new
  risks.
- **Overview:** show for every AI system whether an assessment exists and when the next one is
  due.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: legal assessments, e.g. a data protection impact assessment; the template can
refer to them.

## Acceptance criteria

- [ ] The process and the template for an impact assessment exist and cover individuals, groups
      and society.
- [ ] An AIMS skill guides the user through an assessment and saves it with the reference to the AI
      system; a test creates an assessment in a temporary copy.
- [ ] AI systems without a valid assessment are visible in an overview.
- [ ] The risk process of TASK-0041 considers the results.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.1.4, 8.4, A.5.2, A.5.3, A.5.4 and A.5.5).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
