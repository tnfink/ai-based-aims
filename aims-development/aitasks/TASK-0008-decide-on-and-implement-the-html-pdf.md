# TASK-0008: Decide on and implement the HTML/PDF export of the AIMS

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0008 |
| **Short description** | Decide on and implement the HTML/PDF export of the AIMS |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0005, TASK-0006 |

## Motivation

In TASK-0005 (`aims-development/doc/architecture.md`, topic 8) the user decided that the AIMS is
viewed through the rendering of the Git server (Markdown, front matter, relative links and
Mermaid diagrams), and that an HTML or PDF export is decided later, to keep the tools minimal.
An export can still be needed, e.g. to hand AIMS documents to an auditor or to read them
offline (see `aims-development/doc/context.md`, section "Operations, distribution and hosting").

## Task description

1. Ask the user whether and for which purpose an export of the AIMS is needed (e.g.
   HTML, PDF, the whole AIMS or single documents).
2. If an export is needed, propose a solution together with at least one alternative, with their
   advantages and disadvantages with respect to `aims-development/doc/qualityobjectives.md` and
   `aims-development/doc/context.md` (e.g. minimal tools, Python standard library only,
   permissive licenses for everything that is distributed). Options discussed in TASK-0005 were
   Pandoc as an optional tool (PDF additionally needs a LaTeX engine, Mermaid needs
   `mermaid-cli`) and a static website generator such as MkDocs. The user decides.
3. Record the decision, the alternatives and the rationale in
   `aims-development/doc/architecture.md`, topic 8.
4. Implement the decided export for the AIMS, add new tools to
   `aims-development/doc/developerInfrastructure.md` (as optional tools if they are not needed
   otherwise), and add tests for new scripts.

If the user decides that no export is needed, record this in
`aims-development/doc/architecture.md` and skip step 4.

## Acceptance criteria

- [ ] The user has decided whether an export is needed and, if so, on the export solution.
- [ ] `aims-development/doc/architecture.md`, topic 8, contains the decision, the alternatives
      discussed and the rationale.
- [ ] If an export was decided: a single documented command exports the AIMS in the
      decided format, Mermaid diagrams included, and its automated tests pass.
- [ ] If an export was decided: all tools it needs are listed in
      `aims-development/doc/developerInfrastructure.md`.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T16:11+0100 | open   | Task created  |
