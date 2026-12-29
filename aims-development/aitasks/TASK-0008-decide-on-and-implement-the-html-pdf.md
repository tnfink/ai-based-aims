# TASK-0008: HTML export of the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0008 |
| **Short description** | HTML export of the AIMS |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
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
- Links to other documents (`*.md`) were not adapted.

## Task description

1. Create the AIMS script `scripts/export.py` (Python standard library only; it calls `pandoc` and
   `mermaidx` as commands):
   - Called with the paths of documents, it exports these documents, in the given order. With the
     option `--all`, it exports the whole AIMS: `iso42001-map.md` and all Markdown files in `policy/`,
     `processes/`, `registers/` and `reports/`. Without either, it shows a usage error.
   - It writes one HTML file. The option `-o FILE` sets its name; the default is `export/aims.html`.
     `export/` is added to `.gitignore`, because exports are not versioned.
   - The file starts with the name of the organization, the date of the export, the commit it was made
     from, a note if one of the exported documents has uncommitted changes, and the note that the file
     is a copy for information only and that only the main branch is valid (policy "Control of
     documented information", section 2). A table of contents follows.
   - The meta information of every document (its front matter) is shown as a table at the beginning of
     the document, because the documents do not repeat it in their text.
   - Links between exported documents, also to a section, lead to the right place in the file, even if
     several documents have sections with the same heading. For links to files that are not in the
     export, only the text is kept, so that there are no dead links. Links to websites stay unchanged.
   - The file loads nothing from the internet. When it is printed, every document starts on a new
     page.
   - If `pandoc` is missing, or `mermaidx` is missing and a document contains a diagram, or a document
     does not exist, the script reports what is wrong (for a missing tool, with a hint how to install
     it), returns an exit code other than 0 and leaves an existing export unchanged.
   - `--help` explains the script with examples and how to make a PDF.
2. Add unit tests that work without Pandoc and mermaidx (with stubs, as in
   `aims-development/tests/test_check_diagrams.py`), and one test with the real tools that is skipped
   if they are missing. `aims-development/scripts/check.sh` must also pass without Pandoc.
3. Record the decisions, the alternatives and the rationale in
   `aims-development/doc/architecture.md`, topic 8, and adapt topic 8 of
   `setup/starter/aims-development/doc/architecture.md`. Adapt the sentence on exports in
   `aims-development/doc/context.md`, section "Operations, distribution and hosting".
4. Add Pandoc to the optional tools in `aims-development/doc/developerInfrastructure.md`, with
   installation notes for macOS, Linux and Windows and the lowest version that has the options used.
5. Name the script where the AIMS refers to an export: the section "Operating the AIMS" of `AGENTS.md`,
   section 6 of `policy/control-of-documented-information.md`, `setup/no-git-server.md` and
   `skills/review-documents/SKILL.md`. The proposed answer in
   `setup/tasks/SETUP-03-documented-information.md` stays.

Out of scope: creating the PDF by script, a website of the AIMS, exporting issues, templates, skills
or development files, and exporting automatically, e.g. with every commit.

## Acceptance criteria

- [x] The user has decided whether an export is needed and, if so, on the export solution (see
      "Decisions of the user").
- [ ] `aims-development/doc/architecture.md`, topic 8, contains the decisions, the alternatives
      discussed and the rationale; the starter version and `context.md` match it.
- [ ] `python3 scripts/export.py --all` creates one HTML file with the whole AIMS, and
      `python3 scripts/export.py policy/ai-policy.md policy/roles.md` one with exactly these two
      documents.
- [ ] Tests check: the start of the file (organization, date, commit, uncommitted changes, note on
      copies), the meta information of the documents, links between documents and to sections with the
      same heading in two documents, links to files that are not exported, and that the file loads
      nothing from the internet.
- [ ] Tests check that a missing tool and a missing document are reported with an exit code other than
      0, and that an existing export is then unchanged.
- [ ] The Mermaid diagram of the policy "Control of documented information" is complete and readable in
      the HTML file and in a PDF printed from it; the user has confirmed the look of both.
- [ ] `git status` does not show an export written to the default place.
- [ ] Pandoc is listed as an optional tool in `aims-development/doc/developerInfrastructure.md`, and
      `aims-development/scripts/check.sh` passes with and without Pandoc.
- [ ] All places named in step 5 of the task description name the script.
- [ ] `iso42001-map.md` is updated accordingly: the script is linked in the row 7.5 "Managing documents
      and records".

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T16:11+0100 | open   | Task created  |
