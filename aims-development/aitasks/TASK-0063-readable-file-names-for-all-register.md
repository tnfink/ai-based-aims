# TASK-0063: Readable file names for all register entries

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0063 |
| **Short description** | Readable file names for all register entries |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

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
- **All registers:** this applies to every register in `REGISTERS`, not only to the AI systems, so that
  later registers (e.g. the risks and the exceptions) get it without further changes.
- **Forming the short name:** as for the issues (`slug` in `scripts/issues.py`): lower case, hyphens
  instead of other characters, at most 40 characters, cut at a word. German umlauts and accents stay
  readable: `Prüfung der Größe` becomes `pruefung-der-groesse` and `Café` becomes `cafe`; so far, these
  letters are replaced by hyphens. Both scripts use the same function, so new issues get the readable
  names, too. If nothing is left of a title (e.g. only Chinese characters), the file name is only the
  ID.
- **The ID stays the identifier:** it is unique, never changes, and other documents, commits and
  scripts refer to it. The next ID is still found if the names contain a short name.
- **The file name does not change** when the title is changed later, as for the AI tasks, so that links
  to the entry stay valid.
- **Check:** `registers.py check` compares the ID in the file name with the key `id`. It reports an
  entry whose name has no short name although one can be formed from its title, and names the expected
  file name.
- **Existing entries:** the AIMS template contains no entries, so nothing has to be renamed there. An
  AIMS that was created before renames its files by hand after the message of the check; the links to
  them are found by the link check (QA-6), and the reports are generated again.
- **Documents:** update the places that describe the file names, e.g. `scripts/registers.py --help`,
  `aims-development/doc/architecture.md` (topic 3; the examples `AIS-0001.md` in topic 2 and
  `SYS-0003.md` in topic 7) and `setup/starter/aims-development/doc/architecture.md`, if necessary.

Out of scope: the names of the policies, the reports and the AI tasks, new registers, and renaming
existing issues.

## Acceptance criteria

- [ ] `python3 scripts/registers.py new ai-system ...` creates a file `AIS-<NNNN>-<short name>.md` with
      the short name formed from the title; tests cover umlauts, accents, special characters, a long
      title and a title of which nothing is left.
- [ ] The next ID is correct if entries with and without a short name exist; a test covers it.
- [ ] `python3 scripts/registers.py check` reports a file name whose ID does not match the key `id`, a
      duplicate ID and a missing short name, and accepts an entry whose title was changed later; tests
      cover these cases.
- [ ] `scripts/registers.py` and `scripts/issues.py` use the same function to form the short name, and
      existing issues still pass `python3 scripts/issues.py check`.
- [ ] The links in `reports/ai-systems.md` lead to the new file names, and the entries are still sorted by
      their ID.
- [ ] An AIMS that was set up from the template contains entries with readable file names
      (`aims-development/tests/test_setup_aims.py`).
- [ ] No document in the main directory, `setup/` or `aims-development/doc/` says any more that the file
      name of an entry is only its ID.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T16:51+0100 | open   | Task created  |
