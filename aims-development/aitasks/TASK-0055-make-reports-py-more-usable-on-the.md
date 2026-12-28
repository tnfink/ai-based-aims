# TASK-0055: Make reports.py more usable on the command line

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0055 |
| **Short description** | Make reports.py more usable on the command line |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

`scripts/reports.py` tells a person on the command line too little. If all reports are up to date,
it prints nothing, with and without `--check`, so the user cannot see whether it did anything. The
help text does not name the reports that are generated. People who operate the AIMS should
understand what the script does and what the result is without reading its code.

## Task description

Make `scripts/reports.py` more usable for a human using the command line:

- **Output of every run:** print one line per report with its path and its result, also if nothing
  changed, and a short summary at the end. Example (the wording may differ):

  ```text
  unchanged  reports/reviews.md     Documents due for review
  updated    reports/ai-systems.md  AI systems
  2 reports: 1 updated, 1 unchanged
  ```

- **Output of `--check`:** also one line per report (up to date or outdated) and a summary. If a
  report is outdated, name the command that updates it.
- **Help text:** `--help` lists every generated report with its path and one sentence on its content,
  and explains the exit codes (0, 1 and 2). The list is created from `REPORTS`, so that a new report
  appears in the help text and in the output without further changes; extend the class `Report` by
  what is needed for it.
- **Errors:** if a document prevents creating the reports, the message still names the document and
  the problem, and it also says that no report was written.

Constraints:

- The exit codes, the content of the reports and the rule that an unchanged report is not rewritten
  stay as they are: the pre-commit hook, the skills, the setup and the tests rely on them.
- Messages on outdated reports and errors stay on the standard error output. The pre-commit hook
  hides the standard output, so a commit prints nothing new.
- Plain text without colors, so that the output is readable in every terminal and in log files.

Out of scope: new reports, options to create single reports, and the output of the other AIMS
scripts (`scripts/registers.py`, `scripts/review.py`).

## Acceptance criteria

- [ ] `python3 scripts/reports.py` prints one line with path and result for every report and a
      summary, both if reports were updated and if all are unchanged; tests cover both cases.
- [ ] `python3 scripts/reports.py --check` prints the result for every report and a summary; for an
      outdated report, it names the command that updates it. Tests cover both cases.
- [ ] `python3 scripts/reports.py --help` lists every report in `REPORTS` with its path and its
      content, and explains the exit codes; a test checks that no report is missing.
- [ ] An error in a document leads to a message that names the document and says that no report was
      written; a test covers it.
- [ ] The exit codes and the content of the generated reports are unchanged.
- [ ] A commit in which the pre-commit hook updates a report prints no output of `reports.py`.
- [ ] `iso42001-map.md` is checked, and updated if the change affects a requirement.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:28+0100 | open   | Task created  |
