# TASK-0011: Check the token budget of the AIMS skills (QA measure M3)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0011 |
| **Short description** | Check the token budget of the AIMS skills (QA measure M3) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007, TASK-0030 |

## Motivation

In TASK-0007 the user decided the QA measure **M3 (token budget)**, see
`aims-development/doc/qameasures.md`. According to the quality objective Performance efficiency,
the skills and all AI instructions must be optimized for minimum token usage, and the documents
the AI reads must stay small enough to remain in the context window. Today nothing limits their
size.

## Task description

Implement the QA measure M3 of `aims-development/doc/qameasures.md` (measurement QA-12):

- Add a check (a `unittest` test or a Python script with tests) that enforces size limits for
  `AGENTS.md` and every `SKILL.md` in `skills/` and `setup/skills/` (since TASK-0029 and
  TASK-0030, the AIMS content is in the main directory, and `AGENTS.md` contains both the
  sections "Operating the AIMS" and "Changing the AIMS") (e.g. at most 500 lines per
  `SKILL.md`, as the Agent Skills guidance suggests). Propose the concrete limits (lines and/or
  an estimate of tokens, e.g. by words) to the user and let the user decide; record them in
  `aims-development/doc/qameasures.md`.
- The check reports every file over its limit with its size and the limit.
- Set the row QA-12 in `skills/perform-qa-measurements/SKILL.md` to `active` with its command.

## Acceptance criteria

- [ ] The user has decided on the size limits, and `aims-development/doc/qameasures.md` (measure
      M3) records them.
- [ ] A check enforces the limits for `AGENTS.md` and every `SKILL.md` in `skills/` and
      `setup/skills/`; a test shows that a file over its limit is reported with its size and the limit.
- [ ] The row QA-12 in the table of measurements of `skills/perform-qa-measurements/SKILL.md`
      has a command and the status `active`, and the skill runs it successfully.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
