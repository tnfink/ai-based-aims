# TASK-0055: Make reports.py more usable on the command line

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0055 |
| **Short description** | Make reports.py more usable on the command line |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

`scripts/reports.py` tells a person on the command line too little. If all reports are up to date,
it prints nothing, with and without `--check`, so the user cannot see whether it did anything. The
help text does not name the reports that are generated. People who operate the AIMS should
understand what the script does and what the result is without reading its code.

## Task description

Make `scripts/reports.py` more usable for a human using the command line:

- **Output of every run:** print one line per report with its result, path and title, also if nothing
  changed, and a short summary at the end. A report that did not exist before counts as updated.
  Example:

  ```text
  unchanged: reports/reviews.md (Documents due for review)
  updated: reports/ai-systems.md (AI systems)
  2 reports: 1 updated, 1 unchanged
  ```

- **Output of `--check`:** also one line per report and a summary. If a report is outdated, name the
  command that updates it. Example:

  ```text
  up to date: reports/reviews.md (Documents due for review)
  outdated: reports/ai-systems.md (AI systems)
  2 reports: 1 outdated, 1 up to date
  To update them, run: python3 scripts/reports.py
  ```

- **Help text:** `--help` lists every generated report with its path and one sentence on its content,
  and explains the exit codes:
  - 0: all reports are up to date, or were updated
  - 1: only with `--check`: at least one report is outdated
  - 2: an error in a document or a wrong option; no report was written
- **One source:** the list in the help text and the lines of the output are created from `REPORTS`, so
  that a new report appears in both without further changes. Extend the class `Report` by a title and
  a description. The title is also the title in the report itself; it must exist only once in the
  code, so the build functions use the one of the entry.
- **Errors:** if a document prevents creating the reports, the message still names the document and
  the problem, and it also says that no report was written. This is true, because all reports are
  built before the first one is written.

Constraints:

- The exit codes, the content of the reports and the rule that an unchanged report is not rewritten
  stay as they are: the pre-commit hook, the skills, the setup and the tests rely on them.
- **Output streams:** errors, the lines `outdated: ...` and the command that updates the reports go to
  the standard error output, everything else to the standard output. If all reports are up to date,
  the standard error output stays empty. The pre-commit hook hides the standard output, so a commit
  prints nothing new.
- Plain text without colors, so that the output is readable in every terminal and in log files, and in
  UTF-8 on every system, as in `scripts/registers.py`.
- Update the texts that explain how to add a report: the comment at the beginning of the script, the
  section "Generated reports" of `AGENTS.md` and `aims-development/doc/architecture.md`, topic 12.

Out of scope: new reports, options to create single reports, and the output of the other AIMS
scripts (`scripts/registers.py`, `scripts/review.py`, `scripts/issues.py`).

## Acceptance criteria

- [x] `python3 scripts/reports.py` prints one line with result, path and title for every report and the
      summary. Tests cover a run that updates reports and one in which all are unchanged.
- [x] `python3 scripts/reports.py --check` prints the result for every report and the summary; if a
      report is outdated, it names the command that updates it. Tests cover both cases, including the
      output streams.
- [x] `python3 scripts/reports.py --help` lists every report in `REPORTS` with its path and its
      description, and explains the three exit codes; a test compares it with `REPORTS`.
- [x] An error in a document leads to a message that names the document and says that no report was
      written; a test covers it, also with `--check`, and checks that no report file was created.
- [x] The exit codes are unchanged, and `git diff reports/` is empty after running the new version on the
      unchanged documents.
- [x] A test in `aims-development/tests/test_aims_content.py` (`PreCommitHookTest`) shows that a commit in
      which the hook updates a report prints no output of `reports.py`.
- [x] The texts on adding a report name the title and the description.
- [x] `iso42001-map.md` is checked, and updated if the change affects a requirement.
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:28+0100 | open   | Task created  |
| 2026-12-28T16:45+0100 | in-work | Implementation started |
| 2026-12-28T16:50+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
