# TASK-0022: Role catalog in the AIMS template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0022 |
| **Short description** | Role catalog in the AIMS template |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0021 |

## Motivation

The documented information of the AIMS refers to roles in many places: the front matter keys
`owner` and `approvers` (`doc/architecture.md`, topic 3, TASK-0021) name roles, and the policy
"Control of documented information" refers to roles in its text (e.g. "the roles with write
access to the AIMS repository"). Today these roles are not defined anywhere, so the same role
can be named differently in different documents, and nobody can check whether a name in
`owner` or `approvers` denotes an existing role with known responsibilities and authorities.
A role catalog in the template defines every role once, and all documents use only these
roles. This also prepares ISO/IEC 42001, chapter 5.3 (roles, responsibilities and
authorities) and Annex A control A.3.2 (assigned AI roles).

## Task description

Add a role catalog to the template (`aims-template/`). Ensure that all roles used in the
documented information are conform to the role catalog (user's wording).

- **Role catalog:** add an AIMS document with the role catalog, e.g.
  `aims-template/policy/roles.md` (`doc/architecture.md` places roles and responsibilities in
  `policy/`). It follows the document conventions of `doc/architecture.md`, topic 3 (front
  matter with the meta information keys, stable `id`, `iso` with the chapters and controls it
  implements).
- **Form (user decision):** the catalog consists of a table with the columns role name (as
  used in the documents), a description (e.g. the responsibilities and authorities of the
  role) and the current role holders if available (the persons who currently hold the role;
  the column is called "current role holders" instead of "current role owners" to avoid
  confusion with the front matter key `owner`, user decision).
  The table must be readable by a test or script (one row per role, the role name in the
  first column).
- **Anchors per role (user decision):** Markdown creates link targets only for headings, so
  the role name cell of every row starts with an HTML anchor, e.g.
  `| <a id="aims-owner"></a>AIMS owner | ... |`. The id follows a fixed rule: the role name in
  lower case, with spaces replaced by hyphens (`AIMS owner` -> `aims-owner`). Role names
  contain only letters, digits, spaces and hyphens (user decision), so that the id is
  unambiguous. Record the rule and the allowed characters in the catalog and in
  `doc/architecture.md`, topic 3.
- **Links to roles (user decision):** roles named in the text of the documents are linked to
  their row in the catalog with a relative link, e.g. a link with the text `AIMS owner` to
  `roles.md#aims-owner` (path relative to the linking document). The front
  matter keys `owner` and `approvers` stay plain role names, because the front matter subset
  allows only simple values; they are checked against the first column of the table.
- **Roles:** the catalog contains at least every role the template already uses, today
  `AIMS owner` (`owner` and `approvers` of the policy and of the requirements map) and the
  roles referred to in the text of the policy "Control of documented information" (e.g. the
  roles with write access to the AIMS repository, the reviewers and approvers). Propose the
  list of roles and their names to the user and let the user decide; do not add roles that no
  document needs yet.
- **Conformity:** every role used in the documented information of the template conforms to
  the role catalog: every value of `owner` and `approvers` is the name of a catalog role, and
  roles named in the text of the documents use the names of the catalog and are linked to
  their row. This applies to mentions of a specific role (e.g. "the AIMS owner"), not to the
  general term "role" (e.g. "a list of roles" in `aims-template/AGENTS.md`). Adapt the
  existing documents where they do not conform.
- **Automated check:** add a test in `tests/` that checks for every Markdown document in
  `aims-template/` with the key `owner` or `approvers` (not every document has them, e.g.
  `aims-template/AGENTS.md` has its own front matter and `CLAUDE.md` none) that its `owner`
  and every entry of `approvers` is a role of the catalog,
  that every role name contains only the allowed characters, that every role row has an
  anchor whose id follows the rule, and that every link to the
  catalog with a fragment (`roles.md#...`) points to an existing anchor.
- **Conventions:** state in `doc/architecture.md`, topic 3, in the policy "Control of
  documented information" (sections 3 and 4) and in the section *Conventions* of
  `aims-template/AGENTS.md` that `owner` and `approvers` must name roles of the catalog and
  that new roles are added to the catalog first, and that roles in the text are linked to
  the catalog. Add the catalog to the repository layout in `aims-template/AGENTS.md` and to
  the requirements map.
- Organization-specific content stays generic: in the template, the column of the current
  role holders stays empty, because the persons are only known to the organization; it is
  filled in the generated AIMS by the organization. Asking the organization for the role
  holders and organization-specific role names in the setup is not part of this task (e.g.
  TASK-0017 for the approvers). The generated AIMS must not contain unfilled placeholders
  (see `PLACEHOLDER_FILES` in `generator/__main__.py`).
- The existing link check (QA-6 in `scripts/check-consistency.sh`) checks only that the file
  of a relative link exists, not its fragment; the fragment check of the new test closes this
  gap for links to the catalog. QA-6 also reads link syntax inside code spans, so an example
  link in a document (e.g. in `doc/architecture.md`) must point to an existing file or be
  written without link syntax.
- Out of scope: a script of the generated AIMS that checks the conformity (it can be a
  separate task); the general validation of the front matter of all template documents
  (TASK-0009, which should then also check the roles).

## Acceptance criteria

- [x] The template contains a role catalog document with a front matter according to
      `doc/architecture.md`, topic 3, and a table with one row per role and the columns role
      name, description and current role holders; the column of the role holders is empty
      in the template.
- [x] The catalog contains every role used in the template documents, with the role list
      agreed with the user.
- [x] Every `owner` and `approvers` value of every document in `aims-template/` that has
      these keys is a role of the catalog, and a test in `tests/` checks this;
      `scripts/test.sh` passes.
- [x] Every role row of the catalog starts with an anchor `<a id="..."></a>` whose id
      follows the rule (role name in lower case, spaces replaced by hyphens); the rule and
      the allowed characters of role names are recorded in the catalog and in
      `doc/architecture.md`, topic 3.
- [x] Roles named in the text of the template documents use the names of the catalog and are
      linked to their anchor (checked by inspection of every document in `aims-template/`).
- [x] A test in `tests/` checks that every role name contains only letters, digits, spaces
      and hyphens, that every role row has an anchor following the rule, and that every link
      to the catalog with a fragment points to an existing anchor.
- [x] `doc/architecture.md`, topic 3, the policy "Control of documented information" and the
      section *Conventions* of `aims-template/AGENTS.md` state that `owner` and `approvers`
      name roles of the catalog and that roles in the text are linked to the catalog;
      `aims-template/AGENTS.md` lists the catalog in its repository layout.
- [x] A test in `tests/` generates an AIMS and checks that it contains the role catalog
      without unfilled `{{` placeholders.
- [x] The requirements map `aims-template/iso42001-map.md` is updated accordingly: the status
      and the implementation links of every ISO/IEC 42001 requirement or Annex A control the
      change affects (at least 5.3 and A.3.2, presumably `partial`).

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T15:05+0100 | open   | Task created  |
| 2026-12-16T15:16+0100 | in-work | Implementation started |
| 2026-12-16T15:32+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
