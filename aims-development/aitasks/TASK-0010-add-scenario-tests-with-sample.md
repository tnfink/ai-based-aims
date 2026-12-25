# TASK-0010: Add scenario tests with sample organizations (QA measure M2)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0010 |
| **Short description** | Add scenario tests with sample organizations (QA measure M2) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007, TASK-0029, TASK-0032 |

## Motivation

In TASK-0007 the user decided the QA measure **M2 (scenario tests)**, see
`aims-development/doc/qameasures.md`.
Flexibility is the highest-rated quality objective (5): the AIMS must be tailored to the exact
needs of each organization (processes, tools, domain, competences of the users). Since
TASK-0029, aica-ai-ms is a project template that an organization sets up in place
(`aims-development/doc/architecture.md`, topics 1 and 9), so the scenarios are sample organizations
that set
up a copy of the template with their own answers.

## Task description

Implement the QA measure M2 of `aims-development/doc/qameasures.md` (measurement QA-11):

- Add at least two sample organizations as test data in `aims-development/tests/` (e.g. a small
  company and a
  company in a regulated domain): each consists of fixed answers for every setup task of
  `setup/tasks/` (TASK-0032), in a form the tests can feed to the scripts the setup tasks
  use. They are extended by every later setup task.
- Add `unittest` tests that, for each sample organization, set up a temporary copy of the
  repository from `template-development` via the initialization script (TASK-0031) and the
  setup tasks to the state `operational`, and check the result (e.g. the answers are in the
  tailored documents, the final setup task and `aims-development/scripts/check.sh` pass).
- Document in `aims-development/doc/qameasures.md` (measure M2) that every setup task and every
  tailoring
  feature must extend the sample organizations and the scenario tests.
- Set the row QA-11 in `skills/perform-qa-measurements/SKILL.md` to `active` with its command.

Creating the demo organization is out of scope (a later task).

## Acceptance criteria

- [ ] At least two sample organizations with fixed answers for every setup task exist in
      `aims-development/tests/`, and a scenario test sets up and checks a copy of the repository for
      each of
      them up to the state `operational`; the tests pass.
- [ ] `aims-development/doc/qameasures.md` states that every setup task and every tailoring feature
      extends
      the sample organizations and the scenario tests.
- [ ] The row QA-11 in the table of measurements of `skills/perform-qa-measurements/SKILL.md`
      has a command and the status `active`, and the skill runs it successfully.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
