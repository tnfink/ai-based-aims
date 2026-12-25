# TASK-0018: ISO/IEC 42001 requirements map in the AIMS template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0018 |
| **Short description** | ISO/IEC 42001 requirements map in the AIMS template |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The organization and its auditors need to see at a glance which part of the AIMS implements
which requirement of ISO/IEC 42001 and how far each requirement is implemented, and to
navigate there directly. A single map with links makes the AIMS easier to understand, to audit and to
keep complete. It replaces the per-requirement conformity files planned so far
(`conformity/CONF-<number>.md`, `doc/architecture.md`, topic 6) as the place of the conformity
tracking (user decision), so it must stay current: it has to be updated with every change of
the AIMS, and the development process must make sure of that.

## Task description

1. **Create the map in the AIMS template.** Add a file "Mapping of the ISO 42001 requirements
   to the AIMS" (or a better fitting title, e.g. "ISO/IEC 42001 requirements map") to
   `aims-template/`. It is a Markdown document with a valid front matter
   (`doc/architecture.md`, topic 3: a stable `id` with a new prefix for this document type,
   recorded in topic 3) and mainly consists of tables that only map requirements to their
   implementation (user decisions):
   - one table for the chapters 4 to 10 and one for the Annex A controls, one row per
     chapter or control (whether chapters are split into subchapters is decided during
     implementation);
   - three columns: the **requirement** (chapter or control number, optionally a topic in our
     own words), the **status** (`open`, `partial`, `implemented`, `verified`, as in
     `doc/architecture.md`, topic 6) and the **implementation**: the parts of the AIMS that
     implement it (documents, processes, registers, skills, scripts) as **relative Markdown
     links that navigate directly to these parts**; these links are the evidence;
   - there is **no applicability column**: if an Annex A control is not applicable to the
     organization, this is just mentioned in its implementation cell, with the reason;
   - rows without an implementation yet have the status `open` and an empty implementation
     cell.
   Fill the tables with the parts that exist in the template when this task is implemented.
   TASK-0016 (policy for chapter 7.5) depends on this task and fills its row itself.
2. **Replace the per-requirement conformity files** in the architecture: the map replaces the
   files `conformity/CONF-<number>.md` (user decision); their fields `applicable` and the
   conformance questions are dropped, `evidence` becomes the implementation links. Update
   `doc/architecture.md`, topic 6 (decision, alternatives, rationale; the alternative "one
   conformity matrix file" was rejected there and is now the chosen one, record why; the
   conformity-level script planned there reads the status column of the map) and the
   directory overview in topic 2. Decide where the map lives (e.g. in `conformity/` or at the
   top level of the AIMS) and update or remove `aims-template/conformity/` accordingly (if it
   is removed, also update `SKELETON` in `tests/test_generator.py`).
3. **Link the map** from the repository layout in `aims-template/AGENTS.md` (replace the row
   "One file per ISO/IEC 42001 requirement and Annex A control"), so the AI and the users find
   it.
4. **Make sure the map is always updated when the AIMS is changed** (user decision):
   - update the `add-task` skill (`skills/add-task/SKILL.md`): when a new task changes the AIMS
     template (`aims-template/`), the skill adds an acceptance criterion that the map (status
     and implementation links) is updated accordingly;
   - add a criterion to `doc/aiTaskDefinitionOfDone.md` (checked by `implement-task` for every
     task): if a task changed `aims-template/`, the map is updated accordingly.

Constraints:

- Reference ISO/IEC 42001 only by chapter or control number; topics and reasons, if shown, are
  written in our own words, never with text of the standard (see `doc/context.md`). Consult
  the configured ISO source, if any (see `AGENTS.md`), e.g. for the list of chapters and
  Annex A controls.
- The generated AIMS must not contain unfilled placeholders: if the map uses a placeholder such
  as `{{organization_name}}`, add it to `PLACEHOLDER_FILES` in `generator/__main__.py`.
- Out of scope: the script that calculates the conformity level and checks the map (topic 6),
  a script that generates the map, and deciding which Annex A controls are not applicable
  (organization-specific; later tasks).

## Acceptance criteria

- [x] `aims-template/` contains the map as a Markdown document with a valid front matter (`id`
      with a prefix recorded in `doc/architecture.md`, topic 3), a table for the chapters 4
      to 10 and a table for the Annex A controls.
- [x] Both tables have exactly the columns requirement, status (`open`, `partial`,
      `implemented` or `verified`) and implementation; there is no applicability column.
- [x] Every part of the AIMS named in the tables is a relative link that resolves to an
      existing file or directory of the generated AIMS.
- [x] The map contains no text of ISO/IEC 42001, only chapter and control numbers and texts in
      our own words.
- [x] `doc/architecture.md`, topic 6, describes the map as the replacement of the
      per-requirement conformity files, as a user decision, and states that non-applicable
      Annex A controls are noted in the implementation cell; the directory overview in topic 2
      matches.
- [x] Apart from the discussed alternatives in `doc/architecture.md`, no document in `doc/` or
      `aims-template/` still describes `conformity/CONF-<number>.md` files
      (`grep -rn "CONF-" doc aims-template` shows no other hit).
- [x] The repository layout in `aims-template/AGENTS.md` links the map.
- [x] `skills/add-task/SKILL.md` instructs to add an acceptance criterion "update the map" to
      every task that changes `aims-template/`.
- [x] `doc/aiTaskDefinitionOfDone.md` requires that a task that changed `aims-template/` has
      updated the map.
- [x] A test in `tests/test_generator.py` checks that an AIMS generated with
      `python3 -m generator` contains the map, that its relative links resolve, and that it has
      no unfilled `{{` placeholder; the test passes.
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T10:59+0100 | open   | Task created  |
| 2026-12-14T12:07+0100 | in-work | Implementation started |
| 2026-12-14T12:08+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
