# TASK-0019: Context of the organization in the AIMS template (4)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0019 |
| **Short description** | Context of the organization in the AIMS template (4) |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0022, TASK-0029, TASK-0030 |

## Motivation

ISO/IEC 42001, chapter 4, requires the organization to understand its context before it
builds the AIMS: the issues that affect it, the AI systems it develops, provides or uses and
its roles for them, its interested parties and their requirements, and the scope of the AIMS
that follows from them. These results are the input for the planning (chapter 6) and for most
other AIMS documents. An AIMS should therefore start with a document on the context of the
organization that already contains the organization's own information, instead of an empty
template that every organization has to work out alone. Since TASK-0029, the template is set
up in place: the document contains placeholders that the setup fills in (TASK-0020).

## Task description

In the template add a file with the context of the organization (e.g.
`policy/context-of-the-organization.md` in the main directory; `doc/architecture.md`, topic 2,
places the scope in `policy/`). It should contain placeholders that are filled in during the
setup (TASK-0020). The template should contain everything which is needed by the
specification in chapter 4 (user's wording).

- **Content:** cover what chapter 4 of ISO/IEC 42001 requires, in our own words (see
  `doc/context.md`); consult the configured ISO source, if any (see `AGENTS.md`). At least:
  - 4.1: the external and internal issues relevant to the purpose of the organization and to
    the intended results of the AIMS, and the decision whether climate change is
    a relevant issue. The intended purpose of the AI systems the organization develops,
    provides or uses, and the organization's roles for each of them, are recorded in the
    register of AI systems (TASK-0025), see section 3 below;
  - 4.2: the relevant interested parties, their relevant requirements and which of them the
    AIMS addresses;
  - 4.3: the scope of the AIMS (boundaries and applicability), determined from 4.1 and 4.2,
    as documented information;
  - 4.4: how the AIMS is established, implemented, maintained and improved (e.g. a reference
    to the AIMS repository, its processes and the requirements map).
- **Sections of the document:**

  | Section | Content | Chapter |
  |---|---|---|
  | 1. Organization | short description and purpose | 4.1 |
  | 2. Issues | tables of the external and the internal issues with their effect on the AIMS; decision on climate change with a reason | 4.1 |
  | 3. AI systems | only a note for now, see below | 4.1 |
  | 4. Interested parties | table with party, requirements, and whether the AIMS addresses them | 4.2 |
  | 5. Scope | scope statement, boundaries, and exclusions with reasons | 4.3 |
  | 6. The AIMS | fixed text with links to the repository, processes and requirements map | 4.4 |

  Examples of typical issues and interested parties belong to the setup task (TASK-0020), not
  to the document, so that they do not stay in an AIMS by mistake.
- **Section 3, AI systems** (user decision, 2026-12-25): the list of the AI systems is a
  generated report of all registered AI systems. This task adds only a note for the later
  task TASK-0025, which creates the register and the report and replaces the note by a link to
  the report. The note is plain text, not a `TO-BE-SET(...)` placeholder, because the setup
  does not fill it in and could not be finished otherwise. It does not name TASK-0025, because
  an AIMS does not contain the tasks of the template.
- **Roles of the organization for AI systems** (user decision, 2026-12-25: there is only one
  role system, and role names are unique): add the roles the organization itself can have for
  an AI system (AI provider, AI producer, AI customer, AI partner) as normal rows to the
  existing table of the role catalog `policy/roles.md`, with an anchor and a description in our
  own words that starts with "Role of the organization for an AI system". All rules of the
  catalog apply to them. Adapt the introduction and the column *Current role holders* of the
  catalog: these roles are held by the organization, so the column stays empty for them.
  Update `doc/architecture.md`, topic 3 ("The template contains one role").
- **Placeholders:** the organization-specific content is written as placeholders in the
  format of TASK-0030 (valid in the front matter subset of `doc/architecture.md`, topic 3),
  which the setup fills in place (TASK-0020). Use one placeholder per text and one per table;
  the placeholder of a table is on a line of its own directly below the header of the table and
  is replaced by the rows. TASK-0020 extends the command `setup_aims.py set` so that it can
  insert several lines.
- **Document conventions:** the file follows `doc/architecture.md`, topic 3: front matter with
  the meta information keys (`id: POL-0003`, the next free ID in `policy/`, `type: policy`,
  `iso` with the chapters it implements, `status: draft`, `approval: yes`; `owner` and
  `approvers` are roles of the role catalog) and is managed according to the policy
  `policy/control-of-documented-information.md`. Link it from the row `policy/` of the
  repository layout in the section "Operating the AIMS" of `AGENTS.md`. The review report
  `reports/reviews.md` lists it (`python3 scripts/reports.py`).
- **Tests:** add the placeholders to `EXPECTED_PLACEHOLDERS` in
  `tests/test_template_content.py` (template-only), and a test of the document to
  `tests/test_aims_content.py`, like those of the other documents in `policy/`; it stays in
  every AIMS, so it must also pass after the setup has filled in the document.
- Until TASK-0020 is done, no setup task fills in the new placeholders, so
  `setup_aims.py finish` refuses to finish the setup of an AIMS. Adapt
  `tests/test_setup_aims.py`, which runs the whole setup, so that it passes until then.
- Out of scope: asking the organization for the values (TASK-0020), registers for AI systems
  or interested parties with one file per entry, and the risk assessment (chapter 6).

## Acceptance criteria

- [x] The main directory contains the document on the context of the organization with a
      valid front matter that uses the meta information keys of `doc/architecture.md`,
      topic 3, and `iso` contains `4.1`, `4.2`, `4.3` and `4.4`.
- [x] The document covers the content of 4.1 to 4.4 listed in the task description
      (organization, issues, climate change decision, interested parties and their requirements,
      requirements addressed by the AIMS, scope, establishment of the AIMS), in our own words,
      without text of ISO/IEC 42001.
- [x] Section 3 contains only the note that the list of AI systems will be generated from the
      register of AI systems, and no `TO-BE-SET(...)` placeholder.
- [x] The table of `policy/roles.md` contains the four roles of the organization for AI systems
      next to the AI Officer; `tests/test_role_catalog.py` passes, incl. the check that role
      names are unique.
- [x] The organization-specific content is given by placeholders in the format of
      TASK-0030; `EXPECTED_PLACEHOLDERS` in `tests/test_template_content.py` lists them.
- [x] A test in `tests/test_aims_content.py` checks the front matter of the document and its
      links in `AGENTS.md` and in the rows 4.1 to 4.4 of `iso42001-map.md`, and does not
      depend on the placeholders.
- [x] The rows 4.1 to 4.4 in `iso42001-map.md` link the document. 4.2 and 4.3 have
      the status `implemented`; 4.1 is `partial` until TASK-0025 adds the AI systems, and 4.4
      is `partial` because most AIMS processes are still missing. Every other row the
      document implements is updated the same way.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T17:30+0100 | open   | Task created  |
| 2026-12-25T13:13+0100 | in-work | Implementation started |
| 2026-12-25T13:14+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
