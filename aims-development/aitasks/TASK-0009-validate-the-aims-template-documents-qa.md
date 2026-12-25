# TASK-0009: Validate the AIMS template documents (QA measure M1)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0009 |
| **Short description** | Validate the AIMS template documents (QA measure M1) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007, TASK-0030 |

## Motivation

In TASK-0007 the user decided the QA measure **M1 (template validation)**, see
`aims-development/doc/qameasures.md`. The generated AIMS must never be corrupted and must stay
consistent (Reliability, rated 4), and its documents must follow the conventions of
`aims-development/doc/architecture.md`, topic 3. Today nothing checks the Markdown documents of
the AIMS content. Since TASK-0029 (project template), the AIMS content is in the main directory
of the repository (moved there by TASK-0030).

## Task description

Implement the QA measure M1 of `aims-development/doc/qameasures.md` (measurement QA-10):

- Add `unittest` tests in `aims-development/tests/` that check every Markdown document of the
  AIMS content in the main directory (`aims-development/doc/architecture.md`, topics 1 and 2):
  - the front matter is valid according to the subset of `aims-development/doc/architecture.md`,
    topic 3 (use `scripts/frontmatter.py`),
  - every document has an `id`, and the IDs are unique,
  - every relative link points to an existing file,
  - every value of the key `iso` is a chapter or control number of ISO/IEC 42001 (e.g.
    `6.1.2`, `A.5.2`), never text.
- Files that are not AIMS documents (e.g. `CLAUDE.md`, which only imports `AGENTS.md`, the
  `.gitkeep` placeholders, and the development and setup files in `aims-development/aitasks/`,
  `aims-development/doc/`, `aims-development/tests/`, `setup/` and `README.md`) are excluded
  explicitly; document the exclusions in the tests.
- Set the row QA-10 in `skills/perform-qa-measurements/SKILL.md` to `active` with its command,
  and update `aims-development/doc/qameasures.md` if the implementation differs from the
  description there.

## Acceptance criteria

- [ ] Tests in `aims-development/tests/` check front matter, unique IDs, relative links and
      `iso` values of all AIMS documents in the main directory, and pass.
- [ ] A test with a deliberately broken document (e.g. missing `id`, duplicate `id`, broken
      link, `iso` value with text) shows that each check detects the error.
- [ ] The row QA-10 in the table of measurements of `skills/perform-qa-measurements/SKILL.md`
      has a command and the status `active`, and the skill runs it successfully.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
