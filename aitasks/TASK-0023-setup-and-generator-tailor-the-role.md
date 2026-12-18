# TASK-0023: Setup and AIMS skill: tailor the role catalog

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0023 |
| **Short description** | Setup and AIMS skill: tailor the role catalog |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0022, TASK-0029, TASK-0032 |

## Motivation

The role catalog of the AIMS template (TASK-0022) contains generic roles and an empty column
of the current role holders, because the template does not know the organization. Every
organization names and staffs its roles differently. Without a guided way to tailor the role
catalog, the organization has to edit the catalog by hand, and the roles used in the documents
(e.g. `owner` and `approvers`) may not fit the organization. Roles and their holders change
during operation, so tailoring the role catalog is an AIMS skill that a setup task runs for
the first time (TASK-0029, project template set up in place).

## Task description

Tailor the role catalog during the setup and during operation (user's wording "set up the
role catalog", adapted to the project template of TASK-0029): an AIMS skill asks the
organization for its roles and changes the role catalog `policy/roles.md` in place.

- **AIMS skill:** an AIMS skill in `skills/` (format of `doc/architecture.md`, topic 4,
  listed in the section "Operating the AIMS" of `AGENTS.md`) that tailors the role catalog;
  it can be run again during operation when roles or their holders change.
- **Setup task:** add the setup task that runs this skill for the first time in
  `setup/tasks/` (layout of TASK-0032). The setup task of TASK-0017 does not ask who
  approves; the approvers are roles of the catalog (`approvers`), so this setup task may also
  ask which roles approve the template documents. Propose to the user where the setup task
  goes (e.g. before or after the setup task of TASK-0017) and let the user decide; adapt the
  order of the setup tasks (TASK-0017, TASK-0020) accordingly.
- **Questions:** derive the questions from the role catalog of TASK-0022, e.g. which roles
  of the template the organization uses, their names in the organization, additional roles,
  their descriptions and the current role holders. Propose the list of questions to the user
  and let the user decide.
- **Changes in place:** the skill changes the catalog (every role row with its anchor, id
  rule of TASK-0022, description and current role holders) by a script, following topic 4.
  Documents that refer to a role of the catalog (`owner`, `approvers` and links to the
  catalog) must still refer to an existing role; if the organization renames a role, the
  script adapts these references, or the skill prevents the renaming of roles that documents
  use. Propose the approach to the user and let the user decide.
- **Validation:** the script reports a clear error if a change violates the rules of
  TASK-0022: a role name with characters other than letters, digits, spaces and hyphens, a
  duplicate role name, or an `owner` or `approvers` value that is not a role of the catalog.
- **Tests** on a temporary copy of the repository with fixed roles and role holders. If the
  scenario tests of TASK-0010 exist, extend their sample organizations with roles.
- Document the questions in the skill and the setup task.
- Personal data: the current role holders are personal data; the skill asks only for what
  the catalog needs (names or functions of the persons), in line with the policy "Control of
  documented information", section 7.
- Out of scope: changes of the content or form of the role catalog in the template beyond
  what the skill needs (TASK-0022); a script that checks the conformity of roles beyond the
  validation above.

## Acceptance criteria

- [ ] An AIMS skill tailors the role catalog in place with the list of questions agreed with
      the user; it is listed in the section "Operating the AIMS" of `AGENTS.md`.
- [ ] A setup task in `setup/tasks/` runs this skill, at the position agreed with the user.
- [ ] A test runs the script of the skill with fixed roles and role holders on a temporary
      copy of the repository and checks that the catalog contains these roles with anchors
      following the id rule of TASK-0022, their descriptions and role holders.
- [ ] A test checks that after a change every `owner` and `approvers` value is a role of the
      catalog and every link to the catalog with a fragment points to an existing anchor,
      including the agreed handling of renamed roles.
- [ ] Tests check that the script reports a clear error for an invalid role name, a
      duplicate role name and an `owner` or `approvers` value that is not in the catalog.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T15:14+0100 | open   | Task created  |
