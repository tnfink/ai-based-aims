# TASK-0007: Define automated QA measures based on quality objectives

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0007 |
| **Short description** | Define automated QA measures based on quality objectives |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0003, TASK-0006 |

## Motivation

The quality objectives defined in TASK-0003 state which quality characteristics matter most for
the application. To make sure the application actually meets them, they must be translated into
concrete QA measures, such as automated tests and code analysis. Once the core application
exists (TASK-0006), these measures can be planned for its actual build system and code base.
Deciding them together with the user and turning them into tasks makes quality assurance an
explicit, traceable part of the development.

## Task description

After the core application has been created in TASK-0006, use the quality objectives defined in
TASK-0003 (`doc/qualityobjectives.md`) to define QA measures, such as automated tests and code
analysis:

1. The AI lists the QA measures already in place, each with the quality objectives it
   addresses: the measurements QA-1 to QA-6 in `skills/perform-qa-measurements/SKILL.md`
   (tests of the scripts and consistency checks) and the measures from TASK-0006 (unit tests
   with `unittest`, Ruff lint and format check, all run by `scripts/check.sh`, see
   `doc/buildAndTest.md`).
2. The AI creates a suggestion for additional automated QA measures, based on the quality
   objectives and the existing measures, and names the gaps they close (in particular for the
   highest-rated quality objectives).
3. The suggestion is discussed with the user.
4. A decision must be made. The user decides which QA measures are implemented. Ask the user
   for the reason of each decision. If the user gives no reason of their own, tell the user
   that the arguments of the suggestion will be recorded as the rationale, and mark it in
   `doc/qameasures.md` as "proposed by the AI, accepted by the user".
5. Document the result in `doc/qameasures.md`, including:
   - the existing QA measures (step 1) and which quality objectives each addresses,
   - the decided QA measures and which quality objectives each of them addresses,
   - the suggested measures that were not chosen,
   - the rationale for each decision, as given by the user, or marked as "proposed by the AI,
     accepted by the user".
6. As result of this task, additional tasks are created, using the skill `add-task`, that
   implement the decided QA measures.
7. Adapt the skill `perform-qa-measurements` (`skills/perform-qa-measurements/SKILL.md`) to
   all QA measures: add a row with its command and the status `active` for every existing
   measure, and a row for every decided measure with the status `planned (TASK-<NNNN>)` naming
   the task that implements it. Keep the measurements QA-1 to QA-6 that still apply (remove
   the others). Each new task from step 6 includes the acceptance criterion that its
   measure's row in the skill has a command and the status `active`, and that the skill runs
   it successfully.
8. Remove the references to the template from the skill `perform-qa-measurements` (e.g. "It
   starts with the measurements of the template itself") and from its row in the skills table
   of `doc/swDevelopmentProcess.md` ("In the template, it checks the template itself"), so
   that both describe the QA measures of aica-ai-ms as documented in `doc/qameasures.md`.

Implementing the QA measures is out of scope; it is done in the newly created tasks.

## Acceptance criteria

- [x] `doc/qameasures.md` lists the existing QA measures (QA-1 to QA-6 and the measures from
      TASK-0006), each with the quality objectives it addresses.
- [x] The AI has created a suggestion for additional automated QA measures based on the
      quality objectives in `doc/qualityobjectives.md` and the existing measures.
- [x] The suggestion has been discussed with the user, and the user has decided which QA
      measures are implemented.
- [x] `doc/qameasures.md` exists and lists the decided QA measures, each with the quality
      objectives it addresses.
- [x] `doc/qameasures.md` lists the suggested measures that were not chosen.
- [x] `doc/qameasures.md` states the rationale for each decision, as given by the user, or
      marks it as "proposed by the AI, accepted by the user".
- [x] For the decided QA measures, additional tasks have been created with the skill `add-task`;
      `scripts/tasks.sh list open` shows them.
- [x] The table of measurements in `skills/perform-qa-measurements/SKILL.md` has a row with a
      command and the status `active` for every existing QA measure, a row for every decided QA
      measure with the status `planned (TASK-<NNNN>)` naming an existing task, and lists only
      those of the measurements QA-1 to QA-6 that still apply.
- [x] Each new task contains the acceptance criterion that its measure's row in the skill
      `perform-qa-measurements` has a command and the status `active`, and that the skill
      runs it successfully.
- [x] Each new task states which decided QA measure it implements, refers to
      `doc/qameasures.md`, and depends on this task.
- [x] `skills/perform-qa-measurements/SKILL.md` and `doc/swDevelopmentProcess.md` no longer
      describe the skill as checking the template
      (`grep -n "template" skills/perform-qa-measurements/SKILL.md` finds no such statement).

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-12T10:16+0100 | open   | Task created  |
| 2026-11-25T20:47+0100 | in-work | Implementation started |
| 2026-11-25T20:56+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
