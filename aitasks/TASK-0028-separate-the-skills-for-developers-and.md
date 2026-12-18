# TASK-0028: Separate the skills for developers and generator users

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0028 |
| **Short description** | Separate the skills for developers and generator users |
| **Status**        | aborted <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0026, TASK-0029 |

## Motivation

The generator repository has two kinds of users with different skills: the **developers** of
aica-ai-ms (skills `add-task`, `improve-task`, `implement-task`, `review-documentation`,
`review-ai-specs`, `perform-qa-measurements`) and the **users of the generator**, i.e.
organizations that clone it to set up their AIMS (skill `setup-aims`, TASK-0026; later setup
steps of TASK-0017, TASK-0020 and TASK-0023 extend it). Today all skills are in `skills/` and
in one table in `AGENTS.md` and one list in `README.md`. A user of the generator sees the
development skills (and may run them by mistake), and a developer cannot see at a glance which
skills are part of the product. The skills for developers and for the users of the generator
should therefore be separated (user's wording: "separate the skills for developer and the user
of the generator").

## Task description

Separate the skills for the developers of aica-ai-ms from the skills for the users of the
generator.

- Propose to the user how to separate them and let the user decide, e.g.:
  - separate directories (e.g. `skills/` for the users of the generator and another directory
    for the development skills), or
  - one directory with a marking (e.g. separate tables in `AGENTS.md` and separate lists in
    `README.md`, a naming convention, or a key in the front matter of `SKILL.md`).
  Consider that Claude Code registers the skills natively only via `.claude/skills` (today a
  link to `skills/`, see `AGENTS.md` and `doc/developerInfrastructure.md`): both kinds of
  skills must remain usable as slash commands in Claude Code and readable for assistants
  without native skill support.
- Implement the decided separation for all existing skills, and adapt everything that refers
  to the location or the registration of the skills, e.g. the skills table in `AGENTS.md`, the
  lists in `README.md`, the repository layout in `AGENTS.md` and `README.md`, the consistency
  check QA-5 in `scripts/check-consistency.sh` (and its tests in `scripts/test.sh`),
  `doc/qameasures.md`, `doc/developerInfrastructure.md` (symbolic link), and the references in
  other skills and documents (e.g. `review-ai-specs`, `doc/buildAndTest.md`, `doc/architecture.md`
  topic 1, which records that the setup skill is in `skills/`).
- Record the decision with its alternatives in `doc/architecture.md`.
- Out of scope: the skills of the generated AIMS (`aims-template/skills/`), and changing the
  content of the skills.

## Acceptance criteria

- [ ] The form of the separation is agreed with the user and recorded with its alternatives
      in `doc/architecture.md`.
- [ ] Every existing skill is assigned to either the developers or the users of the
      generator according to the agreed form (`setup-aims` to the users, all others to the
      developers).
- [ ] `AGENTS.md` and `README.md` present the skills for developers and for the users of the
      generator separately, and no document refers to an outdated location of a skill
      (checked with `grep` for the skill names and the old paths).
- [ ] All skills of both kinds are still registered in Claude Code (e.g. `.claude/skills`
      lists them) and every `SKILL.md` is reachable from `AGENTS.md`.
- [ ] The consistency check QA-5 checks the skills of both kinds in their new form; its tests
      in `scripts/test.sh` are adapted and pass.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-17T13:30+0100 | open   | Task created  |
| 2026-12-18T12:00+0100 | aborted | Covered by TASK-0029: AGENTS.md separates operating and changing the AIMS in two sections (implemented by TASK-0030); organizations no longer clone a development repository with foreign skills |
