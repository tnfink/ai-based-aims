# TASK-0043: AI objectives

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0043 |
| **Short description** | AI objectives |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0042, TASK-0060 |

## Motivation

Without objectives, the organization cannot show whether its AIMS achieves anything, and the risk
assessment has no reference: AI risks are effects on the objectives.

## Task description

- **AI objectives:** document the AI objectives of the organization consistently with the AI
  policy, one entry per objective (planned in `aims-development/doc/architecture.md`, topic 2:
  register of objectives). An objective is measurable where practicable and contains at least:
  what is to be done, resources, responsible role, due date, how the result is evaluated, and
  the current status. Every objective names the goal or the principle of `policy/ai-policy.md` it
  serves (sections 1, 2 and 4 of the policy).
- **Register:** use the existing way for registers (`aims-development/doc/architecture.md`, topic 3):
  a template in `templates/registers/`, an entry in `REGISTERS` of `scripts/registers.py`, and a report
  of `scripts/reports.py`. TASK-0060 extends `registers.py` by dates, optional fields, references to AI
  systems and approving roles, which the objectives need, too. The AIMS template contains no entry.
- **Objectives for responsible development and use:** the objectives also cover the responsible
  development (A.6.1.2) and use (A.9.3) of AI systems, e.g. fairness, safety, transparency.
  Provide a list of examples in own words to choose from. An objective shows whether it concerns the
  development, the use, or the AIMS itself. The life cycle process (TASK-0046) takes up the objectives
  for the development and the use; until then, A.6.1.2 and A.9.3 are `partial`.
- **Monitoring:** objectives are reviewed regularly; an overview shows all objectives with their
  status. The people concerned know the objectives, and objectives are updated when the AI policy, the
  requirements or the AI systems change.
- **Decisions of the user (2026-12-28);** record them in `aims-development/doc/architecture.md`:
  - *Register:* `registers/objectives/`, one file per objective, ID prefix `OBJ-`.
  - *Approval:* top management approves an objective, and every change of its target or due date.
    Recording an evaluation needs no approval, because it does not change what was approved; state this
    in the policy "Control of documented information". Add the approval of the objectives to the
    evidence of top management in `policy/roles.md`.
  - *Progress:* a key with the values `open`, `achieved`, `not achieved` and `dropped`, and in every
    entry a table of the evaluations with date, measured value and conclusion.
  - *Evaluation:* all objectives are evaluated as part of the management review (TASK-0051). They can be
    evaluated more often: the owner chooses an earlier next review, and the skill `review-documents`
    guides through the evaluation. Until the management review exists, the regular review of the
    entries is the evaluation.
  - *Skill:* a new AIMS skill `add-objective` helps to word a measurable objective, offers the examples
    and creates the entry.
  - *Setup:* one short question in the setup task for the AI policy: which objectives does the
    organization already have in mind? "None yet" is a regular answer. The setup creates no objective,
    but an issue in `issues/` with these ideas, so that the objectives are not forgotten. Its text is
    prepared in `setup/`. The final setup task names the open issues, as it already does for the AI
    tasks.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: the management review and the regular evaluation of the whole AIMS (TASK-0051), and the
planning of changes of the AIMS (TASK-0062).

## Acceptance criteria

- [ ] An objective can be created with all contents above; a test checks this in a temporary
      copy. Missing or invalid values are found by `python3 scripts/registers.py check`.
- [ ] The overview of the objectives is generated and lists their status and due date.
- [ ] The AIMS describes how the objectives are evaluated, made known and updated.
- [ ] A list of examples covers the development and the use of AI systems.
- [ ] The skill `add-objective` exists, and `review-documents` guides through the evaluation.
- [ ] The setup asks the question and creates the issue; a test checks that the issue is well-formed and
      still exists after the end of the setup.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 5.1, 6.2, A.6.1.2 and A.9.3).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
