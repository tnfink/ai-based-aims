# TASK-0063: Readable file names for all register entries

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0063 |
| **Short description** | Readable file names for all register entries |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0060 |

## Motivation

The file name of an entry in a register is only its ID, e.g. `registers/ai-systems/AIS-0001.md`. In
the file list, in a commit or in a pull request, nobody can see which AI system it is about without
opening the file. With a short human readable name in the file name, people find and recognize the
entries directly. The AI tasks and the issues already have such names.

## Task description

Change the file names of all register entries, so that they also contain a short name or a short
description of the entry:

- **Name:** `<ID>-<short name>.md`, e.g. `registers/ai-systems/AIS-0001-support-chat.md`. The short name
  is formed from the `title` of the entry by the script `scripts/registers.py new`; the user is not
  asked for it.
- **All registers:** this applies to every register in `REGISTERS`, i.e. the AI systems and the exceptions
  (TASK-0060), so that later registers (e.g. the risks) get it without further changes.
- **Forming the short name:** as for the issues (`slug` in `scripts/issues.py`): lower case, hyphens
  instead of other characters, at most 40 characters, cut at a word. German umlauts and accents stay
  readable: `Prüfung der Größe` becomes `pruefung-der-groesse` and `Café` becomes `cafe`; so far, these
  letters are replaced by hyphens. This also applies to letters that Unicode does not split into a
  letter and an accent, e.g. `Łódź` becomes `lodz`, and to umlauts that are stored as two characters.
  Both scripts use the same function, so new issues get the readable names, too. If nothing is left of
  a title (e.g. only Chinese characters), the file name is only the ID.
- **The ID stays the identifier:** it is unique, never changes, and other documents, commits and
  scripts refer to it. The next ID is still found if the names contain a short name, and so are the
  entries another entry refers to: `entry_ids` in `scripts/registers.py`, which checks the key
  `ai_systems` of an exception, uses the whole file name as the ID so far.
- **The file name does not change** when the title is changed later, as for the AI tasks, so that links
  to the entry stay valid.
- **Check:** `registers.py check` compares the ID in the file name with the key `id`. It accepts every
  short name of lower case letters `a` to `z`, digits and hyphens. It reports an
  entry whose name has no short name although one can be formed from its title, and names the expected
  file name.
- **Duplicate IDs after a merge** (decided by the user on 2026-12-28): two branches can create the same
  ID. So far, Git reports a conflict, because both files have the same name; with different short names,
  it merges both without a warning. The skill `review-documents` therefore runs
  `python3 scripts/registers.py check` after every merge. If an ID exists twice, the entry that was
  merged last gets the next free ID (file name and key `id`), references to it are corrected, and the
  reports are generated again; the skill describes this. Discussed: the check in the pre-commit hook; it
  does not help, because merges on the Git server do not run the hook.
- **Existing entries:** the AIMS template contains no entries, so nothing has to be renamed there. An
  AIMS that was created before renames its files by hand after the message of the check; the links to
  them are found by the link check (QA-6), and the reports are generated again. Renaming does not change
  the meaning of an entry, so it needs no approval, also for an exception.
- **Documents:** update the places that describe the file names, e.g. `scripts/registers.py --help`,
  `aims-development/doc/architecture.md` (topic 3; the examples `AIS-0001.md` in topic 2 and
  `SYS-0003.md` in topic 7) and `setup/starter/aims-development/doc/architecture.md`, if necessary.

Out of scope: the names of the policies, the reports and the AI tasks, new registers, and renaming
existing issues.

## Acceptance criteria

- [x] `python3 scripts/registers.py new ai-system ...` creates a file `AIS-<NNNN>-<short name>.md` with
      the short name formed from the title; tests cover umlauts (also stored as two characters), accents,
      letters such as `Ł`, special characters, a long title and a title of which nothing is left. An
      exception gets such a name, too.
- [x] The next ID is correct if entries with and without a short name exist; a test covers it.
- [x] `python3 scripts/registers.py check` reports a file name whose ID does not match the key `id`, a
      duplicate ID and a missing short name, and accepts an entry whose title was changed later; tests
      cover these cases.
- [x] An exception can refer to an AI system whose file name contains a short name, and to one without; a
      test covers it.
- [x] The skill `review-documents` runs the check after every merge, with and without a Git server, and
      describes how a duplicate ID is resolved. The decision is recorded in
      `aims-development/doc/architecture.md`, topic 3.
- [x] `scripts/registers.py` and `scripts/issues.py` use the same function to form the short name, and
      existing issues still pass `python3 scripts/issues.py check`.
- [x] The links in `reports/ai-systems.md` and `reports/exceptions.md` lead to the new file names. The AI
      systems are still sorted by their ID, and the exceptions by their end and then by their ID.
- [x] An AIMS that was set up from the template contains entries with readable file names
      (`aims-development/tests/test_setup_aims.py`).
- [x] No document in the main directory, `setup/` or `aims-development/doc/` says any more that the file
      name of an entry is only its ID.
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects.
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:51+0100 | open   | Task created  |
| 2026-12-28T17:11+0100 | in-work | Implementation started |
| 2026-12-28T17:14+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
