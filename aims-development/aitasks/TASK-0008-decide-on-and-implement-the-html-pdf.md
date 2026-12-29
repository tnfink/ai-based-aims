# TASK-0008: HTML export of the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0008 |
| **Short description** | HTML export of the AIMS |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0005, TASK-0006 |

## Motivation

In TASK-0005 (`aims-development/doc/architecture.md`, topic 8) the user decided that the AIMS is
viewed through the rendering of the Git server (Markdown, front matter, relative links and
Mermaid diagrams), and that an HTML or PDF export is decided later, to keep the tools minimal.

An export is needed for people without access to the repository, e.g. to hand AIMS documents to an
auditor, to give a proposed change to an approver, or to read documents offline. The AIMS already
refers to a "PDF export", but there is no script for it:

- `setup/tasks/SETUP-03-documented-information.md`, question 4: the proposed answer is "PDF export on
  request from the AI Officer"; it becomes part of the policy "Control of documented information"
- `setup/no-git-server.md` (rule for approvers without access to the repository)
- `skills/review-documents/SKILL.md` (approval without a Git server)

## Decisions of the user (2026-12-29)

1. **An export is needed**, both for single documents and for the whole AIMS.
2. **Format:** one HTML file that contains everything, including the diagrams, and is readable offline
   in every browser. A PDF is made with the print function of the browser, so no PDF tool is needed.
   Not chosen: HTML and PDF by script, or PDF only (both need a further tool, e.g. a LaTeX engine,
   WeasyPrint or an installed Chrome).
3. **Tool:** Pandoc converts the Markdown. It is an optional tool, needed only by those who export. Its
   GPL license is acceptable, because it is only used and not distributed
   (`aims-development/doc/context.md`). Not chosen: an own converter in Python (no further tool, but
   to be maintained, and it supports only a part of Markdown); MkDocs (a searchable website, but many
   files and several Python packages).
4. **Withdrawn documents:** the export of the whole AIMS contains them only if a switch is given.

mermaidx, already a required tool, draws the diagrams.

## Result of a trial (2026-12-29)

`policy/control-of-documented-information.md` was exported with Pandoc 3.15 and mermaidx 0.11.4, and
printed with Chrome, in about one second:

- Text, tables, the table of contents and links to sections of the same document are correct with the
  options `-f gfm -t html5 --standalone --embed-resources --toc`.
- An SVG diagram written directly into the Markdown text is **broken**: black areas and cropped
  texts. The same diagram is correct as an **image** (SVG or PNG file) that `--embed-resources`
  embeds.
- With the title passed as metadata, the title appears twice: it is also the first heading.
- Links to other documents (`*.md`) were not adapted. The option `--file-scope` does not solve this:
  tried with the whole AIMS, it makes the IDs of the headings unique, but links with `../` stay
  unchanged and links to a document without a section lead nowhere. The script has to adapt the links
  itself, e.g. by converting every document separately with its own `--id-prefix` and then changing the
  links in the HTML. The IDs of the headings match the section links used in the AIMS.
- `--embed-resources` loads pictures and scripts from the internet during the export, and keeps the
  address if this fails.

## Task description

1. Create the AIMS script `scripts/export.py` (Python standard library only; it calls `pandoc` and
   `mermaidx` as commands):
   - With the option `--all`, it exports the whole AIMS: `iso42001-map.md` and all Markdown files in
     `policy/`, `processes/`, `registers/` (with all subdirectories, e.g. the impact assessments of the
     AI systems) and `reports/`, in this order and sorted by path within each directory. Withdrawn
     documents (`status: withdrawn`) are left out; the switch `--withdrawn` includes them.
   - Called with the paths of documents, it exports only these documents, in the given order. Every
     path must be one of the files that `--all --withdrawn` exports: a withdrawn document that is named
     explicitly is exported without the switch.
   - Without paths and without `--all`, with both, or with `--withdrawn` but without `--all`, it shows a
     usage error.
   - It writes one HTML file. The option `-o FILE` sets its name; the default is `export/aims.html`.
     `export/` is added to `.gitignore`, because exports are not versioned.
   - The file starts with the name of the organization (key `organization` in the front matter of
     `AGENTS.md`), the date of the export, the commit it was made
     from, a note if one of the exported documents has uncommitted changes, and the note that the file
     is a copy for information only and that only the main branch is valid (policy "Control of
     documented information", section 2). A table of contents follows.
   - The meta information of every document (its front matter) is shown as a table at the beginning of
     the document, because the documents do not repeat it in their text.
   - Links between exported documents, also to a section, lead to the right place in the file, even if
     several documents have sections with the same heading. For links to files that are not in the
     export, only the text is kept, so that there are no dead links. Links to websites stay unchanged.
   - Neither the script nor the finished file loads anything from the internet. A picture from the
     internet is replaced by a link to it (today, no document contains pictures).
   - When the file is printed, every document starts on a new page.
   - Errors: `pandoc` is missing; `mermaidx` is missing and a document contains a diagram; a diagram has
     an error; a path does not exist or is not a document that can be exported; the front matter of a
     document is invalid. The script then reports what is wrong (for a missing tool, with a hint how to
     install it), returns the exit code 2, like the other AIMS scripts, and leaves an existing export
     unchanged.
   - `--help` explains the script with examples and how to make a PDF.
2. Add unit tests that work without Pandoc and mermaidx (with stubs, as in
   `aims-development/tests/test_check_diagrams.py`), and one test with the real tools that exports the
   whole AIMS and is skipped if they are missing. `aims-development/scripts/check.sh` must also pass without Pandoc.
3. Record the decisions, the alternatives and the rationale in
   `aims-development/doc/architecture.md`, topic 8, and adapt topic 8 of
   `setup/starter/aims-development/doc/architecture.md`. Adapt the sentence on exports in
   `aims-development/doc/context.md`, section "Operations, distribution and hosting".
4. Add Pandoc to the optional tools in `aims-development/doc/developerInfrastructure.md`, with
   installation notes for macOS, Linux and Windows. The minimum version is the lowest one with which the
   test with the real tools has passed (3.15 is installed on the user's Mac).
5. Name the script where the AIMS refers to an export: the section "Operating the AIMS" of `AGENTS.md`,
   section 6 of `policy/control-of-documented-information.md`, `setup/no-git-server.md` and
   `skills/review-documents/SKILL.md`. `setup/no-git-server.md` contains passages of this policy that
   the setup replaces: if such a passage changes in the policy, change it there, too. The proposed answer
   in `setup/tasks/SETUP-03-documented-information.md` stays.

Out of scope: creating the PDF by script, a website of the AIMS, exporting issues, templates, skills
or development files, and exporting automatically, e.g. with every commit.

## Acceptance criteria

- [x] The user has decided whether an export is needed and, if so, on the export solution (see
      "Decisions of the user").
- [x] `aims-development/doc/architecture.md`, topic 8, contains the decisions, the alternatives
      discussed and the rationale; the starter version and `context.md` match it.
- [x] `python3 scripts/export.py --all` creates one HTML file with the whole AIMS, in the order of the
      task description and including an impact assessment in the directory of an AI system (test), and
      `python3 scripts/export.py policy/ai-policy.md policy/roles.md` one with exactly these two
      documents.
- [x] Tests check that `--all` leaves out withdrawn documents, that `--all --withdrawn` includes them, and
      that a withdrawn document named explicitly is exported.
- [x] Tests check: the start of the file (organization, date, commit, uncommitted changes, note on
      copies), the meta information of the documents, links between documents and to sections with the
      same heading in two documents, links to files that are not exported, the page break before every
      document, and that a picture from the internet becomes a link.
- [x] In the export of the whole AIMS with the real tools, no link inside the file leads nowhere, no ID
      occurs twice, and nothing is loaded from the internet (test).
- [x] Tests check every error named in the task description: the message, the exit code 2, and that an
      existing export stays unchanged.
- [x] The Mermaid diagram of the policy "Control of documented information" is complete and readable in
      the HTML file and in a PDF printed from it; the user has confirmed the look of both.
      Result: confirmed by the user on 2026-12-29.
- [x] `git status` does not show an export written to the default place.
- [x] Pandoc is listed as an optional tool in `aims-development/doc/developerInfrastructure.md`, and
      `aims-development/scripts/check.sh` passes with and without Pandoc,
      also in an AIMS that was set up without a Git server (`aims-development/tests/test_setup_aims.py`).
- [x] All places named in step 5 of the task description name the script.
- [x] `iso42001-map.md` is updated accordingly: the script is linked in the row 7.5 "Managing documents
      and records".

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T16:11+0100 | open   | Task created  |
| 2026-12-29T16:09+0100 | in-work | Implementation started |
| 2026-12-29T16:14+0100 | waiting | Waiting for the user's check of the look of the export (HTML file and PDF) |
| 2026-12-29T18:10+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
