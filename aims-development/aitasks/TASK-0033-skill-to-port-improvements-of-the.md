# TASK-0033: Skill to port improvements of the central template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0033 |
| **Short description** | Skill to port improvements of the central template |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0029, TASK-0032 |

## Motivation

An AIMS is not updated automatically when the template improves. The user decided (TASK-0029,
`aims-development/doc/architecture.md`, topic 9): "a specific skill can look at the central
AIMS-template for improvements that may be ported." Usually there is only one AIMS per
organization, so updates by AI are sufficient.

## Task description

- Create an AIMS skill (in `skills/`, available in the state `operational`) that looks at
  the central AIMS template (the public repository of aica-ai-ms) for improvements since the
  version the AIMS was created from, and proposes those that may be ported to the AIMS.
- Decide with the user (propose options for each):
  - whether a record of the last template version whose improvements were ported is needed (e.g. a
    front matter key in `AGENTS.md`). The version the AIMS was created from is already recorded:
    the initialization script writes the commit of the template into the message of the initial
    commit (decided by the user on 2026-12-28);
  - how the skill gets the central template (e.g. a clone into a temporary directory, a
    configured URL);
  - how improvements are compared and selected (e.g. by the template's development tasks or
    the Git history between two versions), so that the organization's own changes are kept;
  - how the selected improvements are applied (e.g. as development tasks in
    `aims-development/aitasks/`, or as a branch and merge request for documents that need
    approval);
  - how a setup step that a later template version adds reaches an AIMS that is already
    `operational` (the setup skill and the setup tasks are removed).
- Register the skill in `AGENTS.md` (section "Operating the AIMS" or "Changing the AIMS", as
  agreed) and update the requirements map if the skill implements a requirement (e.g. 10.1).
- Tests for every script the skill uses.
- Out of scope: automatic updates without the organization's decision.

## Acceptance criteria

- [ ] The decisions listed in the task description are agreed with the user and recorded in
      `aims-development/doc/architecture.md`.
- [ ] The skill exists in `skills/<name>/SKILL.md`, is registered in `AGENTS.md`, and
      proposes improvements of the central template without changing the AIMS before the
      user agrees.
- [ ] The skill finds the template version the AIMS was created from in the initial commit; the last
      ported version is recorded as agreed.
- [ ] Every script the skill uses has tests.
- [ ] The rows of `iso42001-map.md` affected by the skill are updated (status and links).
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T11:52+0100 | open   | Task created  |
