# TASK-0067: One directory per AI system in the register

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0067 |
| **Short description** | One directory per AI system in the register |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0063 |

## Motivation

Everything that belongs to one AI system should be in one place, so that an AI system owner or an auditor
finds it without searching. Today, the register of AI systems has one file per AI system in one flat
directory. The impact assessments (TASK-0044) and later perhaps the records of the life cycle (TASK-0046)
and of the data (TASK-0047) belong to exactly one AI system and need a place next to it. The change is
easy now, because the AIMS template contains no AI systems yet.

## Task description

Make the AI system the leading entity in the directory structure of its register.

**Decisions of the user (2026-12-29);** record them in `aims-development/doc/architecture.md` (topics 2 and 3):

- Each AI system has a subdirectory in `registers/ai-systems/`, named `<ID>-<short name>`. It contains the
  general information, i.e. today's entry, under its present file name:

  ```
  registers/ai-systems/
    AIS-0001-support-chat/
      AIS-0001-support-chat.md
  ```

- Records that belong to exactly one AI system get a subdirectory per kind in the directory of the AI
  system, e.g. `impact-assessments/` (TASK-0044). There are no further levels below it. Such a
  subdirectory is created with its first record.
- Risks, exceptions, objectives and issues stay in their own directories, because they can concern several
  AI systems or the AIMS itself. They refer to the AI systems by their ID, as before.

**Parts to change**

- **Scripts:** `scripts/registers.py` creates the directory and the entry, and finds the entries for the
  next ID, for references and for the check; `scripts/reports.py` finds them for the report on the AI
  systems. The other registers keep their flat structure. Records in subdirectories of an AI system must
  not be taken for AI systems.
- **Check:** `python3 scripts/registers.py check` reports an entry in the old place, directly in
  `registers/ai-systems/`, with its expected new path, and a directory whose name does not match the name of
  its entry or that contains no entry.
- **Template:** a template has the same depth as the document created from it
  (`aims-development/doc/architecture.md`, topic 2), so the template of the AI systems moves to
  `templates/registers/ai-system/ai-system.md`; its relative links are adapted.
- **Texts:** adapt all places that name the old paths or describe one file per AI system, e.g.
  `policy/context-of-the-organization.md`, `AGENTS.md`, `iso42001-map.md`, `skills/add-ai-system/SKILL.md`,
  `setup/` and `aims-development/doc/`.

Out of scope: the impact assessments themselves (TASK-0044), and moving the files of an AIMS that already
exists; the check names the new paths for this.

## Acceptance criteria

- [x] `python3 scripts/registers.py new ai-system` creates
      `registers/ai-systems/<ID>-<short name>/<ID>-<short name>.md`; a test covers it, also for a title of
      which no short name is left.
- [x] Tests check that the next ID, references from other entries (e.g. of risks) and the report on the AI
      systems work with the new structure, and that a further Markdown file in a subdirectory of an AI system
      is not taken for an AI system.
- [x] Tests check that `registers.py check` reports an entry in the old place with its expected new path, a
      directory whose name does not match its entry, and a directory without an entry.
- [x] The relative links of the template are valid in the template and in a new entry; a test or the
      consistency check covers both.
- [x] No text outside of `aims-development/aitasks/` names the old path of the template or describes the
      old structure as the valid one (check with `grep`).
- [x] The decisions of the user are recorded in `aims-development/doc/architecture.md`.
- [x] The links in `iso42001-map.md` are correct; the status of the requirements does not change.
- [x] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-29T15:22+0100 | open   | Task created  |
| 2026-12-29T15:23+0100 | in-work | Implementation started |
| 2026-12-29T15:26+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
