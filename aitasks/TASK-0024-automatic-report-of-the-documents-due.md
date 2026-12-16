# TASK-0024: Automatic report of the documents due for review

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0024 |
| **Short description** | Automatic report of the documents due for review |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The policy "Control of documented information"
(`aims-template/policy/control-of-documented-information.md`, section 5) requires that the
owner reviews every document by the date in `next_review` at the latest, and section 3 states
that the meta information can be used by scripts to create reports, e.g. a list of the
documents whose review is due. Without such a report, the owners and the
[AI Officer](../aims-template/policy/roles.md#ai-officer) have to open every document to find
out which reviews are due, and overdue reviews are easily missed, which an auditor would find
as a nonconformity. A report that lists all documents that need a review, sorted by date, and
that is updated automatically, shows at any time which reviews are due next.

## Task description

Create a report as part of the AIMS about all documented information that needs reviews,
sorted by the date. It should be updated automatically (user's wording).

- **Report:** the Markdown document `reports/reviews.md` in the generated AIMS (in
  `aims-template/reports/reviews.md`; new directory `reports/` for generated reports, user
  decision). It lists all documented information that needs a review, sorted by the date of
  the next review (`next_review`), earliest first. Each entry shows at least the document
  (relative link and `title`), `owner`, `reviewed` and `next_review`. Propose further columns
  to the user if needed.
- **Which documents:** every Markdown document of the AIMS whose front matter contains the
  meta information of `doc/architecture.md`, topic 3 (i.e. the key `next_review`; e.g.
  `AGENTS.md` and `CLAUDE.md` have none and are not listed). An empty `next_review` means the
  first review is due (topic 3); list these documents first. Propose to the user whether
  withdrawn documents (`status: withdrawn`) are left out.
- **Dates only, no "overdue" marking (user decision):** the report does not compare the dates
  with the current date; the reader does. So the report depends only on the documents and
  changes only when their meta information changes, and running the report runner on an
  unchanged AIMS gives the same report. Documents with the same `next_review` are sorted by
  their path, so that the order is deterministic.
- **Report runner (user decision):** all reports of the AIMS are created by one entry script,
  e.g. `aims-template/scripts/reports.py`, in Python 3.12 with the standard library only
  (`doc/architecture.md`, topic 5). Several reports are expected; concentrating them in one
  script keeps adding reports cheap and makes later optimizations simple (user's reasoning).
  No build tool such as Make is used: rebuilding all reports takes milliseconds, most reports
  depend on all documents, and a build tool would be an additional tool for every
  organization.
  - The script keeps a list of reports; each entry names the output file, the input files
    (e.g. a glob pattern such as all Markdown documents) and the function that builds the
    report. The inputs of a report never include the generated reports in `reports/`, so a
    report does not depend on itself. The excluded directories are kept in one list in the
    report runner, so that further directories without real documents can be added; TASK-0025
    will add the central templates directory, whose templates have the meta information keys
    with empty values and would otherwise be listed as due for their first review. The review
    report is its first entry; a new report is one new entry and one build function.
  - Every run builds all reports, but writes a report file only if its content changed, so
    unchanged reports are not rewritten.
  - Option `--check`: writes nothing, reports every report that is not up to date and exits
    with an error code if one is outdated (for tests and a possible later CI job).
  - The hook may pass the staged files (e.g. from `git diff --cached --name-only`) so that the
    script skips reports whose inputs did not change; this is an optional optimization.
  - It is the first AIMS script; give it a short header comment explaining what it does and
    how to call it (`AGENTS.md`, *Conventions*). It must run in the generated AIMS, which does
    not contain the generator package, so it must not import `generator`.
- **Shared front matter parser (user decision):** move the front matter parser
  (`generator/frontmatter.py`) into `aims-template/scripts/` as the single implementation;
  the report runner and the generator both use it. The directory `aims-template` is not a
  Python package name (hyphen), so the generator loads the module from its path (e.g. by
  adding `aims-template/scripts` to `sys.path` or with `importlib`). Adapt
  `tests/test_frontmatter.py` and the other imports, and make sure the stdlib-only check
  (`tests/test_stdlib_only.py`, which today allows `generator` in `aims-template/` via
  `OWN_PACKAGES`) does not let AIMS scripts import `generator`. Record the decision in
  `doc/architecture.md`, topic 5.
- **Updated automatically by a Git pre-commit hook (user decision):** a pre-commit hook,
  versioned in the AIMS repository (e.g. `.githooks/pre-commit`), runs the report runner and
  adds the updated reports to the commit whenever a commit is made. Git does not activate
  versioned
  hooks by itself: `core.hooksPath` is a local setting that is not cloned. Therefore:
  - the hook is a Bash script compatible with Bash 3.2 (`doc/developerInfrastructure.md`)
    that calls the report runner with Python; on Windows, where Python is often installed as
    `python` or `py` instead of `python3`, the hook finds the available command;
  - the generator activates the hook in the generated repository (`git config core.hooksPath
    ...`) before the initial commit, so that the hook runs during the initial commit and the
    initial commit contains an up-to-date report;
  - `aims-template/AGENTS.md` states how to activate the hook after cloning the AIMS
    repository (one command);
  - changes merged on the Git server do not run the hook; because every commit in a branch
    runs it, the merged report is up to date, and if two branches conflict in the report, it
    is regenerated by running the report runner. State this in `aims-template/AGENTS.md`.
  - The report runner reads the documents from the working tree, not only the staged content
    (user decision): if only some changed documents are staged, the committed report can
    contain dates of unstaged changes. This is accepted; `aims-template/AGENTS.md` states that
    changes of documents are committed together (all changed documents staged).
  The hook works with any Git server and on macOS, Linux and Windows (Git for Windows runs
  hooks with its Bash). Record the decision and the alternatives (CI job on the Git server,
  rule for the AI assistant) in `doc/architecture.md`, together with the decision for the
  report runner and its alternatives (Make or another build tool, one script per report).
- **Report as documented information:** decide with the user whether the report has a front
  matter (e.g. an `id` with a new prefix) and whether it is listed in the report itself. The
  report is generated: state in the report that it must not be edited by hand. Changes of the
  report alone are not semantic changes of a document (policy "Control of documented
  information", section 4).
- **Documentation:** add `reports/`, the report runner and the hook to the repository layout
  in `aims-template/AGENTS.md` and to `doc/architecture.md`, topic 2. Mention the report in the
  policy "Control of documented information" (sections 3 and 5) where it states that scripts
  can create reports.
- **Tests:** the report runner is tested by unittest tests in `tests/` of this repository with
  documents with different `next_review` values (empty, past, future) and statuses.
- Out of scope: other reports (e.g. documents without an owner); notifications (e.g. e-mails)
  about due reviews; marking overdue reviews; the HTML/PDF export (TASK-0008).

## Acceptance criteria

- [x] The generated AIMS contains `reports/reviews.md`; it lists all documented information
      that needs a review, sorted by `next_review` (earliest first, documents with an empty
      `next_review` first), with at least link, `title`, `owner`, `reviewed` and
      `next_review`, and the handling of withdrawn documents agreed with the user.
- [x] The report contains no comparison with the current date; running the report runner
      twice on an unchanged AIMS gives an identical report, and documents with the same
      `next_review` are sorted by path (checked by tests).
- [x] The report is created by the report runner in `aims-template/scripts/` (standard
      library only, header comment), which does not import `generator` and keeps the list of
      reports with output, inputs (excluding the directories of one exclusion list, at least
      `reports/`) and build function; the review
      report is its first entry.
      The stdlib-only check fails if a file in `aims-template/` imports `generator`.
- [x] Tests check that the report runner does not rewrite an unchanged report (its file is not
      written again) and that `--check` exits with an error for an outdated report and with
      success for up-to-date reports.
- [x] The front matter parser exists only once, in `aims-template/scripts/`; the generator,
      the report runner and `tests/test_frontmatter.py` use it; the decision is recorded in
      `doc/architecture.md`, topic 5.
- [x] The AIMS contains a versioned pre-commit hook (Bash 3.2 compatible, finds the Python
      command also on Windows) that runs the report runner and adds the updated reports to the
      commit; the generator activates it before the initial commit, and a test commits a
      changed `next_review` in a generated AIMS and checks that the committed report contains
      the new date.
- [x] `aims-template/AGENTS.md` describes the report, the report runner (including how to add
      a report), how to activate the hook after cloning, how to resolve a conflict in the
      report, and that changed documents are committed together; `doc/architecture.md`
      records the decisions for the hook and the report runner with their alternatives and
      lists `reports/` in topic 2.
- [x] The report states that it is generated and must not be edited by hand.
- [x] Tests in `tests/` check the report runner with documents with an empty, a past and a
      future `next_review` and with the statuses agreed with the user, including the sort
      order, and a test checks that an AIMS generated by the generator contains an
      up-to-date report (`--check` succeeds); `scripts/check.sh` passes.
- [x] The policy "Control of documented information" refers to the report.
- [x] The requirements map `aims-template/iso42001-map.md` is updated accordingly: the status
      and the implementation links of every ISO/IEC 42001 requirement or Annex A control the
      change affects (at least 7.5, whose implementation links get the report or the report
      runner).

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T16:17+0100 | open   | Task created  |
| 2026-12-16T17:28+0100 | in-work | Implementation started |
| 2026-12-16T17:37+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
