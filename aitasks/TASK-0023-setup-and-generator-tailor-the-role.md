# TASK-0023: Setup task: tailor the role catalog

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0023 |
| **Short description** | Setup task: tailor the role catalog |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0019, TASK-0020, TASK-0022, TASK-0029, TASK-0032 |

## Motivation

The role catalog of the AIMS template (TASK-0022) contains the AI Officer, with an empty column
of the current role holders, because the template does not know the organization. ISO/IEC 42001,
chapter 5.3, requires that the responsibilities are assigned. Without a guided way to tailor
the role catalog, the organization has to work out by itself who holds the roles and who
approves the documents. A setup task is sufficient, and neither an AIMS skill nor a script for
roles is needed (user decisions, 2026-12-24 and 2026-12-25): during operation, the role catalog
is changed like every other document, and the tests that stay in the AIMS check its rules.

## Task description

Tailor the role catalog during the setup (user's wording "set up the role catalog", adapted to
the project template of TASK-0029): a setup task asks the organization for its roles and
changes the role catalog `policy/roles.md` in place.

- **Setup task:** add the setup task in `setup/tasks/` (layout of `setup/README.md`) directly
  after the context of the organization (`SETUP-04`), because the AI then knows the organization
  and can make better proposals, and renumber the final setup task.
- **Questions** (user decision, 2026-12-25), documented only in the setup task:

  | Question | Proposal |
  |---|---|
  | Who is the AI Officer? | function, e.g. "Head of Quality"; or "not assigned yet" |
  | Who is the top management? | function, e.g. "Managing directors" |
  | Who approves the documents? | top management for the role catalog and the context of the organization; otherwise the AI Officer |
  | Does the AIMS need further roles? | none; they can be added later with the processes |

  The proposals name functions instead of persons, because names are personal data and hard to
  remove from the Git history. The user may still give names (policy "Control of documented
  information", section 7).
- **The role name "AI Officer" is fixed** (user decision, 2026-12-25): renaming it should happen
  very rarely, so the setup does not offer it, and scripts and tests may rely on the name. The
  catalog can refer to another role of the organization that holds it, such as Head of Quality,
  in the column *Current role holders*. State both in the rules of the catalog.
- **New role "Top management":** add it to the role catalog of the template, with an anchor and a
  description in our own words (e.g. directs the organization, assigns the role holders,
  provides the resources, receives the reports of the AI Officer). Link the places in the AIMS
  documents that name top management to its row.
- **Role holders:** the cells of the AI Officer and of top management contain placeholders, which
  the existing command `setup_aims.py set` fills in. Add them to `EXPECTED_PLACEHOLDERS` in
  `tests/test_template_content.py`.
- **Approvers and further roles:** the AI changes `approvers` in the front matter of the documents
  and adds the rows of further roles by hand. Adapt the rule of the setup skill
  `setup/skills/setup-aims/SKILL.md` that all changes are made by scripts or AIMS skills. The
  completion check of the setup task runs `python3 -m unittest tests.test_role_catalog`, which
  checks role names, anchors, `owner`, `approvers` and the links to the catalog.
- **Roles of the organization for AI systems** (AI provider, AI producer, AI customer, AI partner;
  TASK-0019): they are the same in every AIMS and have no role holders, so the setup does not
  ask about them. Which of them apply is recorded per AI system (TASK-0025).
- **Adapt the tests that stay in the AIMS:** `tests/test_role_catalog.py` expects the current role
  holders to be empty and fails as soon as they are filled in. Keep this check only for the
  roles of the organization for AI systems, which stay without role holders in every AIMS.
- **Documentation:** record the decisions in `doc/architecture.md` (topics 1 and 3) and update the
  sentence of `README.md` that lists what the setup asks for.
- If the scenario tests of TASK-0010 exist, extend their sample organizations with roles.
- Out of scope: a script or an AIMS skill for changing roles; renaming the AI Officer; roles
  that later processes need.

## Acceptance criteria

- [x] A setup task directly after the context of the organization asks the four questions with
      their proposals; the IDs of the setup tasks are consecutive.
- [x] The role catalog of the template contains the role "Top management", placeholders for the
      role holders of the AI Officer and of top management, and the rule that the name "AI
      Officer" is fixed and can refer to another role of the organization.
- [x] `tests/test_setup_aims.py` completes the new setup task with role holders, changed
      `approvers` and one further role; afterwards the catalog contains them and no placeholder,
      and `scripts/check.sh` passes in the states `in-setup` and `operational`.
- [x] A test shows that `tests/test_role_catalog.py` fails in a temporary copy if `approvers`
      names a role that is not in the catalog.
- [x] The setup skill allows changes by hand where a setup task describes them.
- [x] `doc/architecture.md` records the user decisions of this task.
- [x] The rows 5.3 and A.3.2 of `iso42001-map.md` have the correct status and links.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T15:14+0100 | open   | Task created  |
| 2026-12-25T17:17+0100 | in-work | Implementation started |
| 2026-12-25T17:19+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
