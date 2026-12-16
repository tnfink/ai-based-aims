# TASK-0019: Context of the organization in the AIMS template (4)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0019 |
| **Short description** | Context of the organization in the AIMS template (4) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0027 |

## Motivation

ISO/IEC 42001, chapter 4, requires the organization to understand its context before it
builds the AIMS: the issues that affect it, the AI systems it develops, provides or uses and
its roles for them, its interested parties and their requirements, and the scope of the AIMS
that follows from them. These results are the input for the planning (chapter 6) and for most
other AIMS documents. A generated AIMS should therefore start with a document on the context
of the organization that already contains the organization's own information, instead of an
empty template that every organization has to work out alone.

## Task description

In the template add a file with the context of the organization (e.g.
`aims-template/policy/context-of-the-organization.md`; `doc/architecture.md`, topic 2, places
the scope in `policy/`). It should contain placeholders that are substituted by the generator.
The template should contain everything which is needed by the specification in chapter 4
(user's wording).

- **Content:** cover what chapter 4 of ISO/IEC 42001 requires, in our own words (see
  `doc/context.md`); consult the configured ISO source, if any (see `AGENTS.md`). At least:
  - 4.1: the external and internal issues relevant to the purpose of the organization and to
    the intended results of the AIMS, the decision whether climate change is a relevant issue,
    the intended purpose of the AI systems the organization develops, provides or uses, and
    the organization's roles for these AI systems (e.g. AI provider, producer, customer,
    partner);
  - 4.2: the relevant interested parties, their relevant requirements and which of them the
    AIMS addresses;
  - 4.3: the scope of the AIMS (boundaries and applicability), determined from 4.1 and 4.2,
    as documented information;
  - 4.4: how the AIMS is established, implemented, maintained and improved (e.g. a reference
    to the AIMS repository, its processes and the requirements map).
- **Placeholders:** the organization-specific content is written as placeholders (e.g.
  `{{organization_name}}`, as in `aims-template/AGENTS.md`) that the generator substitutes
  with values from the named project (the input repository, `doc/architecture.md`, topic 1;
  introduced by TASK-0027). Add the file to
  `PLACEHOLDER_FILES` in `generator/__main__.py`. Define the input keys (or input files) for
  these values and document them in `doc/buildAndTest.md` together with `organization.md`.
  Several values are lists or multi-line texts (e.g. issues, interested parties), while the
  front matter subset of `doc/architecture.md`, topic 3, allows only flat values and simple
  lists; propose to the user how the input stores them and record the decision in
  `doc/architecture.md`.
- **No unfilled placeholders:** the generated AIMS must not contain unfilled placeholders; a
  missing input value is reported as a clear error or replaced by a documented default (as in
  TASK-0017).
- **Document conventions:** the file follows `doc/architecture.md`, topic 3: front matter with
  the meta information keys (`id` with a prefix per document type, `iso` with the chapters it
  implements, owner, status, approval, review dates) and is managed according to the policy
  `aims-template/policy/control-of-documented-information.md`. Link it from the repository
  layout or conventions in `aims-template/AGENTS.md`.
- Out of scope: asking the organization for the values with the setup skill (TASK-0026
  creates the setup skill, TASK-0017 adds the step for chapter 7.5; the questions for
  chapter 4 are added by TASK-0020), registers for AI systems or interested parties with one
  file per entry, and the risk assessment (chapter 6).

## Acceptance criteria

- [ ] `aims-template/` contains the document on the context of the organization with a valid
      front matter that uses the meta information keys of `doc/architecture.md`, topic 3, and
      `iso` contains `4.1`, `4.2`, `4.3` and `4.4`.
- [ ] The document covers the content of 4.1 to 4.4 listed in the task description (issues,
      climate change decision, intended purpose of the AI systems, roles of the organization,
      interested parties and their requirements, requirements addressed by the AIMS, scope,
      establishment of the AIMS), in our own words, without text of ISO/IEC 42001.
- [ ] The organization-specific content is given by placeholders that the generator
      substitutes; the file is listed in `PLACEHOLDER_FILES`.
- [ ] The input keys or files for the placeholders, and how lists and multi-line texts are
      stored, are documented in `doc/buildAndTest.md` and recorded in `doc/architecture.md`.
- [ ] The test project "SW Vendor" (TASK-0027) is extended with fixed values for all
      placeholders of the document.
- [ ] A test in `tests/test_generator.py` generates an AIMS from the test project "SW Vendor"
      and checks that the document contains its values and no unfilled `{{` placeholder; a test
      checks that a missing value leads to a clear error or the documented default.
- [ ] `aims-template/AGENTS.md` links the document.
- [ ] The rows 4.1 to 4.4 in `aims-template/iso42001-map.md` link the document and have their
      status set (`implemented` or `partial`); every other row the document implements is
      updated the same way.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T17:30+0100 | open   | Task created  |
