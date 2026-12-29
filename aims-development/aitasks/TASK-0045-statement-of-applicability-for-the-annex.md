# TASK-0045: Statement of applicability for the Annex A controls

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0045 |
| **Short description** | Statement of applicability for the Annex A controls |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0041, TASK-0044 |

## Motivation

The statement of applicability lists the necessary controls and says why each control is included
or excluded. It is mandatory and a central document in every audit. So far,
`iso42001-map.md` only tracks how far the controls are implemented and has a note for controls
that do not apply, but no reasons for the included ones.

## Task description

Create the statement of applicability in the AIMS template: a document with the decisions, a generated report
for auditors, checks and an AIMS skill.

**Decisions of the user (2026-12-29);** record them in `aims-development/doc/architecture.md` (topic 6, where
they replace the note `Not applicable:` in the map):

- *Form:* the new document `policy/statement-of-applicability.md` contains only the decision and the reason for
  each control. `iso42001-map.md` keeps the status and the implementation, and its note `Not applicable:` is
  removed. A generated report shows both together with the related risks. So there is only one place to
  maintain for each piece of information. Discussed: two more columns in the map; dropped, because the map
  changes with almost every change of the AIMS, and each change would mix with decisions that need approval.
- *Decision:* `included` or `excluded`, always with a reason. In the template, all 38 controls of Annex A are
  undecided. The skill proposes `included` unless there is a good reason against it, e.g. that the
  organization does not develop AI systems.
- *Additional controls* of the organization get their own IDs, `ORG.<number>`, e.g. `ORG.1`, in the statement
  and in the map. Risks can name them like the controls of Annex A.
- *Approval:* by top management, because it decides which controls the organization does without.
- *Time:* after the impact assessments and the risks, because the reasons depend on them. The setup asks
  nothing, but always creates an issue "Create the statement of applicability", after "Assess the AI risks" and
  in the way of `setup/risks-issue.md`. Until then, the statement stays a draft, and the first approval after
  the setup leaves it out.
- *Skill:* one AIMS skill, `select-controls`, goes through the nine groups of Annex A (A.2 to A.10) with one
  table each. It is also used when a risk needs an excluded control.
- *Remaining risks:* the plan for the risk treatment and the remaining risks are already approved risk by risk
  (TASK-0041): by the risk owner, and also by top management if a high risk is accepted. This does not change.

**Parts to create**

- **Statement** `policy/statement-of-applicability.md`: a table with one row per control: the number with a
  short topic in own words as in the map, the decision and the reason. Reasons refer to risks, impact
  assessments, AI objectives, legal or other requirements. An exclusion for single AI systems only is described
  in the reason. The document explains how the statement, the map and the report fit together.
- **Map:** a place for the additional controls with their status and implementation; empty in the template.
- **Report** `reports/statement-of-applicability.md` of `scripts/reports.py`: every control with its decision,
  reason, status and implementation, and the IDs of the risks that name it and are not withdrawn. The status of
  an excluded control is not shown as a gap.
- **Risks:** `scripts/registers.py` so far accepts any number of the form `A.x.y` in the key `controls`; it
  accepts only the controls of the statement, including the additional ones.
- **Checks** by a script that a unit test runs in every AIMS: a decision without a reason, an invalid decision,
  a control missing or listed twice in the statement or the map, a risk that is not withdrawn and names an
  unknown or an excluded control, and an undecided control in a statement that is not a draft.
- **Review:** `scripts/review.py done` refuses the statement as long as a control is undecided. The skill
  `review-documents` leaves it out at the first approval.
- **Skill** `select-controls`: proposes decisions and reasons from the register of AI systems, the roles of the
  organization for them, the impact assessments, the risks and the AI objectives; the user decides. The skill
  `manage-risks` refers to it when a risk needs an excluded or an additional control. If a source of ISO/IEC
  42001 is configured, the skill uses it.
- **Process:** `processes/ai-risk-management/ai-risk-management.md` describes the comparison of the measures
  with the statement.

**Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). The template contains no invented
facts about an organization. ISO/IEC 42001 is referenced only by number, never copied; consult the configured
source. The texts are correct with and without a Git server (`setup/no-git-server.md`).

Out of scope: implementing the controls that are still `open` in the map (TASK-0046 to TASK-0051), and the
calculation of the conformity level.

## Acceptance criteria

- [x] The statement of the template contains all 38 controls of Annex A, all undecided, and explains how to add
      additional controls.
- [x] A test shows for each case of the checks listed above that it is reported, and that a complete statement
      with an excluded and an additional control is accepted.
- [x] A test shows that a risk can name an additional control and that `registers.py new risk` refuses an
      unknown one.
- [x] A test shows that `scripts/review.py done` refuses a statement with undecided controls and changes
      nothing.
- [x] A test shows that the report contains the decision, the reason, the status, the implementation and the
      related risks of a control.
- [x] The decision and the reason are only in the statement, the status and the implementation only in the map;
      the note `Not applicable:` is gone from the map, `aims-development/doc/architecture.md` and `setup/starter/`.
- [x] The statement names top management as its approver; the approval of the remaining risks in the process of
      the risk management is unchanged.
- [x] The setup creates the issue "Create the statement of applicability" after the one on the AI risks.
- [x] The skill `review-documents` says that the first approval leaves the statement out, and the setup test
      shows that all other documents can be approved without it.
- [x] The skill `select-controls` is listed in `AGENTS.md`, section "Operating the AIMS", and `manage-risks`
      refers to it.
- [x] The decisions of the user are recorded in `aims-development/doc/architecture.md`.
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.1.3).
- [x] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template and in which
      the statement was completed and approved (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
| 2026-12-29T16:10+0100 | in-work | Implementation started |
| 2026-12-29T16:15+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
