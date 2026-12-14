# TASK-0016: Policy: control of documented information (7.5)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0016 |
| **Short description** | Policy: control of documented information (7.5) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0018 |

## Motivation

The first step to build the AIMS is to organize the management of information, i.e. the
management of documents (ISO/IEC 42001, chapter 7.5). Every later AIMS document (AI policy,
processes, registers, the ISO/IEC 42001 requirements map) is created, reviewed, approved and kept according to
these rules, so they must be defined first. aica-ai-ms manages all AIMS documents as Markdown
files in Git (see `README.md`, feature "Documents as code", and `doc/architecture.md`, topics
3 and 9); the generated AIMS needs a policy that states this and makes it auditable.

## Task description

Add the policy **"Control of documented information"** to the AIMS template
(`aims-template/policy/`) that describes how documented information is managed in the
generated AIMS:

- **Markdown files managed by Git:** the AIMS documents are Markdown files in the Git
  repository of the AIMS; Git provides versioning and history, the organization's Git server
  provides access control (see `doc/context.md` and `doc/architecture.md`, topic 9).
- **Meta information in Git:** meta information of a document, such as the date of the next
  review, is stored in Git with the document (in its front matter, `doc/architecture.md`,
  topic 3). Because the front matter is part of the file, the meta information is visible
  in the document itself, without substitution or a special display, and it **can be used by
  scripts to create reports** (e.g. documents whose review is due).
- **Approvals by pull request:** documents which need approvals are managed by pull request
  (merge request) on the organization's Git server; the approval is the approval of the pull
  request.
- Cover what chapter 7.5 requires (creating and updating documented information, its control,
  identification, review and approval, availability, protection, retention and documented
  information of external origin) in our own words; reference ISO/IEC 42001 only by chapter
  number, never by its text (see `doc/context.md`). Consult the configured ISO source, if any
  (see `AGENTS.md`).

Constraints and notes:

- The policy follows the document conventions of `doc/architecture.md`, topic 3 (front matter
  subset, stable `id` with the prefix `POL-`, e.g. `POL-0001`, `iso: [7.5, ...]`). Its own
  front matter uses the meta information keys defined below, as the first example of them.
  Remove `aims-template/policy/.gitkeep` once the directory contains the policy.
- Define the front matter keys for the meta information (e.g. owner, status, last review,
  next review, approval needed) and record them in `doc/architecture.md`, topic 3, so that all
  later documents use them. The front matter is the only place of the meta information: no
  substitution (e.g. Git filters) and no generated header in the body (user decision); record
  this in `doc/architecture.md`, topic 3.
- Add the policy to the repository layout or index in `aims-template/AGENTS.md` where it
  helps the AI find it. In addition, state the rules briefly in the section *Conventions* of
  `aims-template/AGENTS.md`, with a link to the policy: the meta information (with its keys)
  is kept in the front matter of each document, and documents that need approval are
  approved by pull request (user decision).
- Content that depends on the organization (e.g. the Git server, who approves, review
  intervals) is kept generic; asking the organization for these values and filling them in is
  **TASK-0017**. The generated AIMS must not contain unfilled placeholders: the generator
  fills placeholders only in the files listed in `PLACEHOLDER_FILES` in
  `generator/__main__.py` (today only `AGENTS.md`), so if the policy uses an existing
  placeholder such as `{{organization_name}}`, add the policy to that list.
- Out of scope: the report scripts themselves (they can be separate tasks); the policy only
  states that the meta information can be used for them.
- Update the row for chapter 7.5 in the ISO/IEC 42001 requirements map of the AIMS template
  (created by TASK-0018): applicability, status and a link to the policy.

## Acceptance criteria

- [ ] `aims-template/policy/` contains the policy "Control of documented information" as a
      Markdown document with a valid front matter (`id` with prefix `POL-`, `iso` contains
      `7.5`).
- [ ] The policy states that AIMS documents are Markdown files managed by Git.
- [ ] The policy states that meta information such as the date of the next review is stored
      in the front matter of the document (thus in Git and visible in the document) and can
      be used by scripts to create reports.
- [ ] The policy states that documents which need approvals are managed by pull request.
- [ ] The policy covers the aspects of chapter 7.5 listed in the task description, in our own
      words, without text of ISO/IEC 42001.
- [ ] The front matter keys for meta information, and the decision that the front matter is
      their only place (no substitution), are recorded in `doc/architecture.md`.
- [ ] The front matter of the policy uses the defined meta information keys.
- [ ] The section *Conventions* of `aims-template/AGENTS.md` links the policy, names the meta
      information keys of the front matter and states that documents that need approval are
      approved by pull request.
- [ ] A test in `tests/test_generator.py` checks that an AIMS generated with
      `python3 -m generator` contains the policy with its `id` and `7.5` in `iso`, and no
      unfilled `{{` placeholder; the test passes.
- [ ] The row for chapter 7.5 in the requirements map links the policy and has the
      applicability and status set.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T10:28+0100 | open   | Task created  |
