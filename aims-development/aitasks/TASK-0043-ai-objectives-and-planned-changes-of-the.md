# TASK-0043: AI objectives

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0043 |
| **Short description** | AI objectives |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0042, TASK-0060, TASK-0063 |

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
  a template `templates/registers/objective.md`, an entry in `REGISTERS` of `scripts/registers.py`, and
  the report `reports/objectives.md` of `scripts/reports.py`. `registers.py` already knows dates, optional
  fields, references to AI systems and approving roles (TASK-0060). The AIMS template contains no entry,
  only `.gitkeep`.
- **Keys** of an entry, besides those of every AIMS document: the goal or principle it serves, the area
  (development, use or AIMS), the AI systems it concerns (optional), the due date, the responsible
  function and the progress. The target and how it is measured, the measures, the resources and the
  evaluations are sections of the body. A new objective always has the progress `open`; the user is not
  asked for it, and a due date in the past is refused.
- **Due date:** use a key of its own, not the key `end` of the exceptions: `scripts/review.py` refuses
  every review after `end`, but an objective is often evaluated only after its due date.
- **Objectives for responsible development and use:** the objectives also cover the responsible
  development (A.6.1.2) and use (A.9.3) of AI systems, e.g. fairness, safety, transparency.
  Provide a list of examples in own words to choose from, as part of the skill `add-objective`; it also
  contains examples of human oversight. An objective shows whether it concerns the
  development, the use, or the AIMS itself. The life cycle process (TASK-0046) takes up the objectives
  for the development and the use; until then, A.6.1.2 and A.9.3 are `partial`.
- **Monitoring:** objectives are reviewed regularly; an overview shows all objectives with their
  status. The people concerned know the objectives, and objectives are updated when the AI policy, the
  requirements or the AI systems change.
- **Decisions of the user (2026-12-28);** record them in `aims-development/doc/architecture.md`:
  - *Register:* `registers/objectives/`, one file per objective, ID prefix `OBJ-`.
  - *Approval:* top management approves an objective, and every change of its target or due date.
    Recording an evaluation needs no approval, because it does not change what was approved; state this
    in the policy "Control of documented information", which so far demands an approval for every review
    of a document with `approval: yes` (section 5), and in the skill `review-documents`. The first
    review, which puts a draft into effect, still needs the approval. The texts must be correct with and
    without a Git server (`setup/no-git-server.md`). Add the approval of the objectives to the
    evidence of top management in `policy/roles.md`.
  - *Progress:* a key with the values `open`, `achieved`, `not achieved` and `dropped`, and in every
    entry a table of the evaluations with date, measured value and conclusion.
  - *Evaluation:* all objectives are evaluated as part of the management review (TASK-0051). They can be
    evaluated more often: the owner chooses an earlier next review, and the skill `review-documents`
    guides through the evaluation. Until the management review exists, the regular review of the
    entries is the evaluation.
  - *Due date:* the next review of an objective is at the latest its due date, so that it appears in the
    list of due reviews; after the due date, the normal review interval applies. `scripts/review.py`
    calculates this.
  - *End:* an objective that is `achieved` or `not achieved` is set to `status: withdrawn`. It is then
    not due any more, but stays in the register and in the report as evidence. This needs no approval;
    state it in section 8 of the policy "Control of documented information". If the organization still
    wants an objective that was not achieved, it extends the due date with an approval instead.
  - *Dropping* an objective (`dropped`, then also `status: withdrawn`) needs the approval of top
    management, because it changes what was approved.
  - *Responsibility:* the owner of every entry is the AI Officer; the key `responsible` names the function
    that works on the objective.
  - *Communication:* after the approval, the AI Officer informs the people concerned in the same way as
    for the AI policy (section 7 of `policy/ai-policy.md`).
  - *Skill:* a new AIMS skill `add-objective` helps to word a measurable objective, offers the examples
    and creates the entry.
  - *Setup:* one short question in the setup task for the AI policy: which objectives does the
    organization already have in mind? "None yet" is a regular answer. The setup creates no objective,
    but always an issue in `issues/`, with these ideas if there are any, so that the objectives are not
    forgotten. It is created with `scripts/issues.py new`; its text is prepared in `setup/`, like
    `setup/automatic-checks-task.md` (also add it to the list in `setup/scripts/check_state.py`). The
    final setup task names the open issues, as it already does for the AI tasks.
- **Policy:** section 4 of `policy/ai-policy.md` links the register and the report.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: the management review and the regular evaluation of the whole AIMS (TASK-0051), and the
planning of changes of the AIMS (TASK-0062).

## Acceptance criteria

- [x] An objective can be created with all contents above; a test checks this in a temporary
      copy. Missing or invalid values are found by `python3 scripts/registers.py check`, and a due date in
      the past is refused for a new objective.
- [x] `reports/objectives.md` is generated and lists the objectives with their progress, due date and
      responsible function; a test covers it, also without any entry.
- [x] Tests show that `scripts/review.py done` sets the next review of an objective at the latest to its
      due date, that an objective can still be evaluated after its due date and then gets the date
      calculated from the review interval, and that a withdrawn objective is not due any more.
- [x] `reports/objectives.md` also contains the withdrawn objectives; a test covers it.
- [x] `policy/control-of-documented-information.md` states which changes of an objective need an approval
      and which do not; it is correct with and without a Git server.
- [x] The AIMS describes how the objectives are evaluated, made known and updated.
- [x] A list of examples covers the development and the use of AI systems.
- [x] The skill `add-objective` exists, and `review-documents` guides through the evaluation, the
      end, the extension and the dropping of an objective.
- [x] The AIMS template contains no objective; a test checks this.
- [x] The setup asks the question and creates the issue; a test checks that the issue is well-formed and
      still exists after the end of the setup.
- [x] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 5.1, 6.2, A.6.1.2 and A.9.3).
- [x] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
| 2026-12-28T17:29+0100 | in-work | Implementation started |
| 2026-12-28T17:33+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
