# TASK-0062: Planned changes of the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0062 |
| **Short description** | Planned changes of the AIMS |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0058 |

## Motivation

Larger changes of the AIMS must be planned, so that they do not weaken it (ISO/IEC 42001, chapter
6.3). The AIMS does not describe this yet. It has two places where a change could be planned, the issues
and the AI tasks, and it must be clear which one is used.

## Task description

- **Decisions of the user (2026-12-28);** record them in `aims-development/doc/architecture.md`:
  - *One place:* changes of the AIMS are planned and decided only as issues in `issues/`, because issues
    are for humans.
  - *Larger change:* a change that affects the scope, the roles, the approval rules, or a whole process,
    policy or register.
  - *Plan:* the issue names the purpose of the change, its consequences, the resources and the
    responsible role.
  - *Agreement:* the AI Officer agrees to the plan before the work starts. The history of the issue
    records it, e.g. as the comment of the change to `in-work`.
- **AI tasks** in `aims-development/aitasks/` stay, but only for the technical implementation, i.e.
  scripts, skills, tests and tooling. If a planned change needs one, the AI task and the issue refer to
  each other, and the issue is done only when the AI task is done. Purely technical changes that do not
  change the rules of the AIMS need no issue.
- **Policy:** describe this in a short section in "6. The AIMS" of
  `policy/context-of-the-organization.md`. The approval of the changed documents stays as described in
  `policy/control-of-documented-information.md`.
- **Other texts:** `AGENTS.md` (section "Issues"), the help of `scripts/issues.py`,
  `setup/starter/README.md` and the skill `add-task` say that every change of the AIMS is a development
  task. Adapt them, so that the AI proposes an issue for a larger change and asks for the parts of the
  plan. Search for further places.
- The development of the AIMS template itself still uses only AI tasks, because the template contains
  no issues.
- The texts must be correct with and without a Git server, or their passages are added to
  `setup/no-git-server.md`. ISO/IEC 42001 is referenced only by number, never copied.
- Out of scope: the corrective actions (TASK-0049) and the collection of improvements (TASK-0051).

## Acceptance criteria

- [ ] The policy describes when a change is planned, what the plan contains, and who agrees to it.
- [ ] No text of the AIMS contradicts the rule on issues and AI tasks.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.3).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:41+0100 | open   | Task created  |
