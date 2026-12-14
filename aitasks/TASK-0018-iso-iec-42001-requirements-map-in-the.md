# TASK-0018: ISO/IEC 42001 requirements map in the AIMS template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0018 |
| **Short description** | ISO/IEC 42001 requirements map in the AIMS template |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The organization and its auditors need to see at a glance which part of the AIMS implements
which requirement of ISO/IEC 42001, how far each requirement is implemented, and to navigate
there directly. A single map with links makes the AIMS easier to understand, to audit and to
keep complete. It replaces the per-requirement conformity files planned so far
(`conformity/CONF-<number>.md`, `doc/architecture.md`, topic 6) as the place of the conformity
tracking (user decision), so it must stay current: it has to be updated with every change of
the AIMS, and the development process must make sure of that.

## Task description

1. **Create the map in the AIMS template.** Add a file "Mapping of the ISO 42001 requirements
   to the AIMS" (or a better fitting title, e.g. "ISO/IEC 42001 requirements map") to
   `aims-template/`. It is a Markdown document with a valid front matter
   (`doc/architecture.md`, topic 3) and mainly consists of tables (user decisions):
   - one table for the chapters 4 to 10 and one for the Annex A controls, one row per
     chapter or control (whether chapters are split into subchapters is decided during
     implementation);
   - columns for the **applicability** (yes or no, with a justification; for Annex A this
     yields the Statement of Applicability), the **status** (`open`, `partial`,
     `implemented`, `verified`, as in `doc/architecture.md`, topic 6) and the **parts of the
     AIMS that implement it** (documents, processes, registers, skills, scripts) as
     **relative Markdown links that navigate directly to these parts**; these links are the
     evidence;
   - rows without an implementation yet have the status `open` and no links.
   Fill the tables with the parts that exist in the template when this task is implemented.
   TASK-0016 (policy for chapter 7.5) depends on this task and fills its row itself.
2. **Replace the per-requirement conformity files** in the architecture: the map replaces the
   files `conformity/CONF-<number>.md` (user decision); the conformance questions of those
   files are dropped. Update `doc/architecture.md`, topic 6 (decision, alternatives,
   rationale; the alternative "one conformity matrix file" was rejected there and is now the
   chosen one, record why) and the directory overview in topic 3, so that the conformity-level
   script planned in topic 6 reads the map. Decide where the map lives (e.g. in `conformity/`
   or at the top level of the AIMS) and update or remove `aims-template/conformity/`
   accordingly.
3. **Link the map** from the repository layout in `aims-template/AGENTS.md` (replace the row
   "One file per ISO/IEC 42001 requirement and Annex A control" if `conformity/` changes), so
   the AI and the users find it.
4. **Update the `add-task` skill** (`skills/add-task/SKILL.md`) so that this file is always
   updated when the AIMS is changed: when a new task changes the AIMS template
   (`aims-template/`), the skill adds an acceptance criterion that the map (links,
   applicability, status) is updated accordingly.

Constraints:

- Reference ISO/IEC 42001 only by chapter or control number; topics and justifications, if
  shown, are written in our own words, never with text of the standard (see
  `doc/context.md`). Consult the configured ISO source, if any (see `AGENTS.md`), e.g. for the
  list of chapters and Annex A controls.
- The generated AIMS must not contain unfilled placeholders: if the map uses a placeholder such
  as `{{organization_name}}`, add it to `PLACEHOLDER_FILES` in `generator/__main__.py`.
- Out of scope: the script that calculates the conformity level and checks the map (topic 6),
  and a script that generates the map (later tasks).

## Acceptance criteria

- [ ] `aims-template/` contains the map as a Markdown document with a valid front matter, a
      table for the chapters 4 to 10 and a table for the Annex A controls.
- [ ] Every row has the columns applicability (with justification), status (`open`,
      `partial`, `implemented` or `verified`) and implementing parts of the AIMS.
- [ ] Every part of the AIMS named in the tables is a relative link that resolves to an
      existing file or directory of the generated AIMS.
- [ ] The map contains no text of ISO/IEC 42001, only chapter and control numbers and texts in
      our own words.
- [ ] `doc/architecture.md` (topics 3 and 6) describes the map as the replacement of the
      per-requirement conformity files, as a user decision; no document in `doc/` or
      `aims-template/` still describes `conformity/CONF-<number>.md` files.
- [ ] The repository layout in `aims-template/AGENTS.md` links the map.
- [ ] `skills/add-task/SKILL.md` instructs to add an acceptance criterion "update the map" to
      every task that changes `aims-template/`.
- [ ] A test in `tests/test_generator.py` checks that an AIMS generated with
      `python3 -m generator` contains the map, that its relative links resolve, and that it has
      no unfilled `{{` placeholder; the test passes.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T10:59+0100 | open   | Task created  |
