# TASK-0044: Impact assessment of AI systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0044 |
| **Short description** | Impact assessment of AI systems |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0041, TASK-0067 |

## Motivation

An AI system can harm people who have nothing to do with the organization. The impact assessment
looks at these consequences for individuals, groups and society, positive and negative ones, for a
whole AI system. The risk management (TASK-0041) looks at single risks; its number for the damage
already counts the damage for individuals and society, but nothing yet helps to find and justify it.
The standard requires both, and the results of the impact assessment must be considered in the risk
assessment.

## Task description

Create the impact assessment of AI systems in the AIMS template: a process, a template, records in the
directories of the AI systems (TASK-0067), a report and an AIMS skill.

**Decisions of the user (2026-12-29);** record them in `aims-development/doc/architecture.md`:

- *Form:* the assessments of an AI system are in the subdirectory `impact-assessments/` of its directory,
  one file per assessment. The subdirectory is created with the first assessment. The status shows which
  assessment is valid; there are no further levels, e.g. for old assessments:

  ```
  registers/ai-systems/
    AIS-0001-support-chat/
      AIS-0001-support-chat.md
      impact-assessments/
        IMP-0001-first-assessment.md     withdrawn, replaced by IMP-0004
        IMP-0004-new-use-in-sales.md     active
  ```

  The IDs `IMP-<NNNN>` are unique in the whole AIMS.
- *Depth:* every AI system is assessed, in two steps. A few short questions come first, e.g. on rights,
  health, sensitive data and automated decisions. If all answers are "no" with a reason, this is enough.
  Otherwise, the full assessment follows.
- *Rating:* each negative consequence gets the same number for the damage (1 to 3) as in
  `processes/ai-risk-management/ai-risk-management.md`; the highest one counts. A consequence with 2 or 3
  must lead to at least one risk in `registers/risks/`. Measures are handled only there.
- *Result:* `acceptable`, `acceptable with measures` or `not acceptable`. With the last one, the AI system
  must not be used.
- *When:* before an AI system is used, before important changes, and at least every 12 months, or earlier
  if the general review interval (`review_interval_months`) is shorter. AI systems already in use are
  assessed after the setup.
- *Who:* the AI system owner makes the assessment and involves experts and, where possible, people
  affected. The AI Officer approves it, so that nobody approves their own assessment.
- *Repeated assessment:* if the rating or the result changes, a new file is created and approved, and the
  old one is withdrawn. Otherwise, a row is added to a table in the existing file, without an approval;
  state this in the policy "Control of documented information".
- *Retention:* the general retention period of the policy applies (section 8), starting when the AI system
  is retired. No additional setting.
- *Skill:* one AIMS skill, `assess-impacts`.
- *Setup:* no question, but the setup always creates an issue "Assess the impacts of the AI systems", in the
  way of `setup/risks-issue.md`. It is to be done before "Assess the AI risks", because the risks use the
  results.

**Parts to create**

- **Process** `processes/ai-impact-assessment/ai-impact-assessment.md` (planned in
  `aims-development/doc/architecture.md`, topic 2) with the rules above, the responsible roles of the
  role catalog, and the interval as a key in its front matter, as in the risk management.
- **Template** with questions in own words, in the same depth as an assessment (architecture, topic 2). An
  assessment contains the AI system by its `AIS-` ID, its intended use and foreseeable misuse, the
  technical and social context including the legal area, the affected individuals and groups, also those
  who need special protection, positive and negative consequences for them and for society with their
  numbers, the result with its reason, the persons involved as functions, and the IDs of the risks.
- **Scripts:** create an assessment with the next free ID, record a repeated assessment without a change,
  and set `reviewed` and `next_review`, so that due assessments appear in `reports/reviews.md`. An invalid
  value changes nothing.
- **Checks** of `python3 scripts/registers.py check`: an invalid number or result, an `AIS-` ID that does
  not match the directory, more than one active assessment of an AI system, an unknown risk, and an
  active assessment with a rating of 2 or 3 that names no risk.
- **Overview** in a report of `scripts/reports.py`: every AI system that is not retired, with its valid
  assessment, the rating, the result and the date of the next assessment; those without a valid
  assessment come first. The reports do not depend on the current date (architecture, topic 12).
- **Connection with the risks:** the process of the risk management names the impact assessments as a
  source, and the skill `manage-risks` uses their numbers for the damage.
- **Entry of the AI system:** adapt the section "Related documents" of its template, so that nothing is
  maintained twice.

**Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). The template contains no invented
facts about an organization. ISO/IEC 42001 is referenced only by number, never copied; consult the
configured source. The texts are correct with and without a Git server (`setup/no-git-server.md`).

Out of scope: legal assessments, e.g. a data protection impact assessment; the template can refer to them.
The release of an AI system for use is part of TASK-0046, which can use the result of the assessment.

## Acceptance criteria

- [ ] The process states when an assessment is made, who makes, supports and approves it, how consequences
      are rated, what each result means, when a new file is needed, and how long the records are kept.
- [ ] The template covers the short questions and the full assessment, with individuals, groups and
      society, positive and negative consequences, and foreseeable misuse.
- [ ] A test creates an assessment by script in the directory of its AI system and checks that the IDs are
      unique across several AI systems.
- [ ] A test shows that a repeated assessment without a change adds a row to the same file, and that after
      a changed rating the new file is active and the earlier one is still there as withdrawn.
- [ ] A test shows that the next assessment is at the latest after 12 months, and earlier if the general
      review interval is shorter.
- [ ] Tests cover all checks listed above; an assessment with the rating 1 and no risk is accepted.
- [ ] A test shows that the overview lists AI systems with and without a valid assessment, and no retired
      ones.
- [ ] The process of the risk management names the impact assessments as a source, and the skill
      `manage-risks` uses their numbers for the damage.
- [ ] The policy "Control of documented information" states which repeated assessments need no approval; it is
      correct with and without a Git server.
- [ ] The setup creates the issue "Assess the impacts of the AI systems", and the issue on the AI risks says
      that the impacts are assessed first.
- [ ] The skill `assess-impacts` guides the user through both steps and is listed in `AGENTS.md`, section
      "Operating the AIMS".
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.1.4, 8.4, A.5.2, A.5.3,
      A.5.4 and A.5.5).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template, in
      which an AI system was assessed (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
