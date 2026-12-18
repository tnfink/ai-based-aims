# TASK-0010: Add scenario tests with sample organizations (QA measure M2)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0010 |
| **Short description** | Add scenario tests with sample organizations (QA measure M2) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007, TASK-0029 |

## Motivation

In TASK-0007 the user decided the QA measure **M2 (scenario tests)**, see `doc/qameasures.md`.
Flexibility is the highest-rated quality objective (5): the AIMS must be tailored to the exact
needs of each organization (processes, tools, domain, competences of the users). Today the
generator is tested with a single minimal input only.

## Task description

Implement the QA measure M2 of `doc/qameasures.md` (measurement QA-11):

- Add at least two sample input repositories as test data in `tests/` (e.g. a small company
  and a company in a regulated domain), following the conventions of `doc/architecture.md`,
  topic 3. They contain only the input the generator currently reads (`organization.md`), and
  are extended by every later tailoring feature.
- Add `unittest` tests that generate an AIMS from each sample input and check the result.
- Document in `doc/qameasures.md` (measure M2) that every tailoring feature must extend the
  sample inputs and the scenario tests.
- Set the row QA-11 in `skills/perform-qa-measurements/SKILL.md` to `active` with its command.

Creating the demo organization is out of scope (a later task).

## Acceptance criteria

- [ ] At least two sample input repositories exist in `tests/`, and a scenario test generates
      and checks an AIMS for each of them; the tests pass.
- [ ] `doc/qameasures.md` states that every tailoring feature extends the sample inputs and
      the scenario tests.
- [ ] The row QA-11 in the table of measurements of `skills/perform-qa-measurements/SKILL.md`
      has a command and the status `active`, and the skill runs it successfully.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
