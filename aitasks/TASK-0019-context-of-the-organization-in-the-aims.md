# TASK-0019: Context of the organization in the AIMS template (4)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0019 |
| **Short description** | Context of the organization in the AIMS template (4) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0029, TASK-0030 |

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
- **Placeholders:** the organization-specific content is written as placeholders in the
  format of TASK-0030 (valid in the front matter subset of `doc/architecture.md`, topic 3),
  which the setup fills in place (TASK-0020). Lists and multi-line texts (e.g. issues,
  interested parties) are written into the body of the document, so they need no special
  input format; mark where they go.
- **Document conventions:** the file follows `doc/architecture.md`, topic 3: front matter with
  the meta information keys (`id` with a prefix per document type, `iso` with the chapters it
  implements, owner, status, approval, review dates) and is managed according to the policy
  `policy/control-of-documented-information.md`. Link it from the repository layout or the
  conventions in the section "Operating the AIMS" of `AGENTS.md`.
- Out of scope: asking the organization for the values (TASK-0020), registers for AI systems
  or interested parties with one file per entry, and the risk assessment (chapter 6).

## Acceptance criteria

- [ ] The main directory contains the document on the context of the organization with a
      valid front matter that uses the meta information keys of `doc/architecture.md`,
      topic 3, and `iso` contains `4.1`, `4.2`, `4.3` and `4.4`.
- [ ] The document covers the content of 4.1 to 4.4 listed in the task description (issues,
      climate change decision, intended purpose of the AI systems, roles of the organization,
      interested parties and their requirements, requirements addressed by the AIMS, scope,
      establishment of the AIMS), in our own words, without text of ISO/IEC 42001.
- [ ] The organization-specific content is given by placeholders in the format of
      TASK-0030, and the test that lists the placeholders (TASK-0030) finds them.
- [ ] `AGENTS.md` links the document.
- [ ] The rows 4.1 to 4.4 in `iso42001-map.md` link the document and have their status set
      (`implemented` or `partial`); every other row the document implements is updated the
      same way.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T17:30+0100 | open   | Task created  |
