# TASK-0068: Trial of objectives, impact assessments and risks

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0068 |
| **Short description** | Trial of objectives, impact assessments and risks |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0041, TASK-0043, TASK-0044, TASK-0045, TASK-0054 |

## Motivation

The skills for the AI objectives, the impact assessments, the risks and the statement of applicability
(TASK-0043, TASK-0044, TASK-0041, TASK-0045) are tested only through their scripts. Whether the AI guides a person well through them, and whether the
questions and proposals are understandable and useful, shows only a real conversation. Later tasks build on
the same pattern, so problems should be found early.

## Task description

Use the skills `add-objective`, `assess-impacts`, `manage-risks` and `select-controls` in a new trial AIMS with a real AI
assistant. As the trials before (TASK-0036, TASK-0054), **this task is mainly done by the user**: the user
carries out the trial and judges the results. The AI assistant working on this task records the results and
conclusions in this task and proposes follow-up tasks. While the user carries out the trial, the task has the
status `waiting`.

**Steps of the user**

1. Set up a new AIMS from the current AIMS template and finish its first approval, as in the steps 1 to 6 of
   TASK-0054; the interruption and the missing role holder need not be tried again. An AIMS from an earlier
   trial cannot be used, because it has neither these skills nor one directory per AI system. Never push the
   trial AIMS to a public repository.
2. Start a new session in the directory of the trial AIMS and ask the AI to "define our AI objectives". Define
   one objective and approve it.
3. Ask the AI to "assess the impacts of our AI systems". Choose an AI system that affects people, so that the
   full assessment is needed and leads to at least one risk. Approve the assessment and the risks.
4. If possible, assess a second AI system for which the short questions are enough.
5. Ask the AI to "assess our AI risks". Add one risk of the AIMS itself, with a mitigation activity.
6. Set this activity to done and ask the AI to evaluate the risk again.
7. Ask the AI to "create the statement of applicability" and decide on all controls. Exclude at least one
   control, add one of the organization, and approve the statement.
8. Report the observations to the AI assistant working on this task, and give it the path of the directory of
   the trial AIMS.

**Fictitious organization:** the profile in TASK-0036. Do not show it to the AI as a whole, only answer its
questions. The user decides on everything that is not given there.

**Examination by the AI assistant:** the AI assistant working on this task examines the trial AIMS and changes
nothing in it: the commits, the issues of the setup, the objective, the assessments, the risks with their
history, the statement of applicability, the reports, how the approvals are recorded, and the result of `aims-development/scripts/check.sh` in a
copy.

**What to observe**

- Start: do the issues of the setup lead to these steps in the right order? Does the AI choose the right
  skill?
- Impact assessment: are the short questions easy to answer? Does the full assessment find consequences that
  the user had not thought of? Is it too long?
- Risks: are the numbers for probability and damage easy to choose? Are the proposed risks and measures
  useful and marked as proposals? Is it clear what the risk owner does?
- Connection: is it understandable how consequences lead to risks, and is anything asked twice?
- Statement of applicability: are the proposals and reasons for the controls understandable without knowing the
  standard by heart? Do they refer to the risks and assessments? Is going through all groups too long?
- Approval: is it clear who approves what? Does the AI wait for the approval of a person?
- Evaluation: is it clear why the class changes or stays the same, and whether an approval is needed?
- Reports: do they show what the organization needs to know?
- Effort: how long did each step take, and where did it get stuck?

**Recording:** add a section "Results and conclusions" to this task with the conditions of the trial, a table
with the columns Topic, Observation, Rating (good, improve, error, not tested) and Follow-up task, and the
conclusions. This repository is public: record no confidential or personal information.

**Out of scope:** correcting the findings; each one that needs a change becomes a task of its own (skill
`add-task`) or is added to an existing open task.

## Acceptance criteria

- [ ] In a trial AIMS set up from the template, an AI objective, a full impact assessment and at least one risk
      of an AI system and one of the AIMS itself were created with the skills and approved.
- [ ] A risk was evaluated again after a finished activity.
- [ ] The statement of applicability was completed with the skill and approved, with at least one excluded and one
      additional control.
- [ ] The AI assistant has examined the trial AIMS without changing it, and `check.sh` was run in a copy.
- [ ] The section "Results and conclusions" contains the conditions, the table and the conclusions, without
      confidential or personal information.
- [ ] The user has confirmed the results, and every finding that needs a change is in a task.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-29T16:00+0100 | open   | Task created  |
