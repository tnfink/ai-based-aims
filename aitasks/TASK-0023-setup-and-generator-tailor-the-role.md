# TASK-0023: Setup and generator tailor the role catalog

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0023 |
| **Short description** | Setup and generator tailor the role catalog |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0022 |

## Motivation

The role catalog of the AIMS template (TASK-0022) contains generic roles and an empty column
of the current role holders, because the template does not know the organization. Every
organization names and staffs its roles differently. Without a guided way to set up the role
catalog, the organization has to edit the catalog by hand after the generation, and the roles
used in the generated documents (e.g. `owner` and `approvers`) may not fit the organization.
Setting up the role catalog in the generator makes the generated AIMS fit the organization's
roles from the start and keeps all roles conform to the catalog.

## Task description

Set up the role catalog in the generator (user's wording): the setup skill asks the
organization for its roles, writes the answers into the named project, and the generator
creates the role catalog of the generated AIMS from them.

- **Setup step:** extend the setup skill created by TASK-0026 (in `skills/` of this
  repository) with a step that sets up the role catalog. The first step (TASK-0017) does not
  ask who approves; the approvers are roles of the catalog (`approvers`), so this step may
  also ask which roles approve the template documents. Propose to the user where the step
  goes (e.g. before or after the first step) and let the user decide; adapt the documented
  order of the steps (TASK-0017, TASK-0020) accordingly.
- **Questions:** derive the questions from the role catalog of TASK-0022, e.g. which roles
  of the template the organization uses, their names in the organization, additional roles,
  their descriptions and the current role holders. Propose the list of questions to the user
  and let the user decide.
- **Input format:** the setup skill writes the answers into the named project (the input
  repository, `doc/architecture.md`, topic 1; TASK-0027). The front matter subset of
  `doc/architecture.md`, topic 3, allows only flat values and simple lists, so a table of
  roles needs another form (e.g. a Markdown table in the body of an input file such as
  `roles.md`, in the same form as the catalog). Propose the input format to the user and let
  the user decide.
- **Generation:** the generator creates the role catalog of the generated AIMS from the input:
  every role row with its anchor (id rule of TASK-0022), description and current role holders.
  Template documents that refer to a role of the catalog (`owner`, `approvers` and links to
  the catalog) must still refer to an existing role of the generated catalog; if the
  organization renames a role, the generator adapts these references, or the setup prevents
  the renaming of roles the template uses. Propose the approach to the user and let the user
  decide.
- **Validation:** the generator reports a clear error if the input violates the rules of
  TASK-0022: a role name with characters other than letters, digits, spaces and hyphens, a
  duplicate role name, or an `owner` or `approvers` value that is not a role of the catalog.
- **Test project "SW Vendor":** extend the test project of TASK-0027 with the roles of the
  fictitious software vendor, including current role holders.
- Document the setup step, the questions and the input format where the setup and the input
  format are documented (`doc/buildAndTest.md` and the setup skill).
- Personal data: the current role holders are personal data; the setup asks only for what the
  catalog needs (names or functions of the persons), in line with the policy "Control of
  documented information", section 7.
- Out of scope: changes of the content or form of the role catalog in the template beyond
  what the generation needs (TASK-0022); a script of the generated AIMS that checks the
  conformity of roles.

## Acceptance criteria

- [ ] The setup skill contains a step that sets up the role catalog, at the position and with
      the list of questions agreed with the user.
- [ ] The setup skill writes the answers into the named project in the input format agreed
      with the user; the input format is documented in `doc/buildAndTest.md`.
- [ ] The test project "SW Vendor" contains roles with current role holders, and a test in
      `tests/` generates an AIMS from it and checks that the generated role catalog contains
      these roles with anchors following the id rule of TASK-0022, their descriptions and
      role holders, and no unfilled `{{` placeholder.
- [ ] A test checks that in the AIMS generated from "SW Vendor" every `owner` and `approvers`
      value is a role of the generated catalog and every link to the catalog with a fragment
      points to an existing anchor.
- [ ] Tests check that the generator reports a clear error for an invalid role name, a
      duplicate role name and an `owner` or `approvers` value that is not in the catalog.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T15:14+0100 | open   | Task created  |
