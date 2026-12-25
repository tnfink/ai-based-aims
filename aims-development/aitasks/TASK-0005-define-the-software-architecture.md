# TASK-0005: Define the software architecture

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0005 |
| **Short description** | Define the software architecture |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0002, TASK-0003, TASK-0004 |

## Motivation

The software architecture is the foundation for all further implementation work. Once the
features of the application (TASK-0002), its quality objectives (TASK-0003) and its context and
constraints (TASK-0004) are known, a fitting architecture can be defined. A documented,
user-approved architecture gives humans and AI agents a common structure to follow and keeps
implementation decisions consistent.

## Task description

After TASK-0002, TASK-0003 and TASK-0004 are done, define a software architecture.

aica-ai-ms does not build on existing application code. The scripts in `scripts/` (e.g.
`scripts/tasks.sh`), the skills in `skills/` and the documents in `doc/` belong to the
development process of this project, not to the application; note this in
`doc/architecture.md`.

aica-ai-ms is a template repository of Markdown documents, AI skills and scripts that generates
an AIMS (see `README.md` and `doc/context.md`). The architecture covers both aica-ai-ms and the
generated AIMS, both the structure and the technology stack, and is decided topic by topic.
It covers at least these topics:

1. the structure: the separation of aica-ai-ms (the generator) and the generated AIMS, and how
   the AIMS is created from the template,
2. the structure of the generated AIMS repository (directories and document types),
3. the document format and conventions (Markdown, metadata, Mermaid diagrams, IDs and links,
   references to the chapters of ISO/IEC 42001),
4. the AI skills: their format and their compatibility with different AI coding assistants
   and models,
5. the scripts for consistent access to the AIMS: the programming language and its runtime,
   including their versions (minimal tools that are easily available on macOS, see
   `doc/context.md`),
6. the conformity tracking: its data model and its reporting,
7. the integration of the organization's systems in the AIMS (references by URL, access e.g.
   through MCP servers),
8. the export (e.g. HTML or PDF) and the rendering on the Git server,
9. the distribution (template repository on GitHub) and the operation,
10. the build tool, the test framework and the tool for the static quality check (needed by
    TASK-0006).

A topic that does not apply to the application (e.g. no export) is skipped with a short note in
`doc/architecture.md`. If the user wants to decide a topic later, create a task for it with
the skill `add-task` and note the task in `doc/architecture.md`. Decide on stable releases; a
pre-release version needs the user's explicit decision.

For each topic:

1. Introduce a fitting architecture to the user, based on the results of the previous tasks:
   - the domain, problems and features in `README.md`,
   - the quality objectives in `doc/qualityobjectives.md`,
   - the context and constraints in `doc/context.md`.
   Present the proposed architecture together with at least one alternative, and state the
   advantages and disadvantages of each with respect to the quality objectives and the
   constraints.
2. Discuss the architecture with the user.
3. The user decides in the end on the software architecture. The AI proposes and discusses,
   but does not decide. Ask the user for the reason of each decision. If the user gives no
   reason of their own, tell the user that the arguments of the proposal will be recorded as
   the rationale, and mark it in `doc/architecture.md` as "proposed by the AI, accepted by
   the user".
4. Save the results in `doc/architecture.md`, with one section per topic, including:
   - the architecture the user decided on,
   - the alternatives that were discussed,
   - the rationale for the decision, i.e. why the user chose this architecture over the
     alternatives (e.g. with respect to the quality objectives and constraints).

Finally, add a rule to `AGENTS.md` that every implementation must follow
`doc/architecture.md`, so AI agents read it before working on a task.

## Acceptance criteria

- [x] `doc/architecture.md` states that aica-ai-ms does not build on existing application code
      and that `scripts/`, `skills/` and `doc/` belong to the development process.
- [x] For each topic listed in the task description, the AI has introduced a fitting
      architecture and at least one alternative to the user, with their advantages and
      disadvantages with respect to the quality objectives and the constraints, and has
      discussed them with the user.
- [x] The user has decided on each topic of the software architecture, or a task has been
      created for each topic the user wants to decide later, and `doc/architecture.md` names it.
- [x] `doc/architecture.md` exists and describes the software architecture the user decided on,
      with one section per topic listed in the task description, including the programming
      language and runtime of the scripts with their versions, the build tool, the test
      framework and the tool for the static quality check. Topics that do not apply are marked as such.
- [x] `doc/architecture.md` reflects the results of the discussion with the user.
- [x] `doc/architecture.md` lists the alternatives that were discussed for each topic.
- [x] `doc/architecture.md` states the rationale for each decision, as given by the user, or
      marks it as "proposed by the AI, accepted by the user".
- [x] `AGENTS.md` contains a rule that every implementation must follow `doc/architecture.md`.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-11T16:25+0100 | open   | Task created  |
| 2026-11-25T11:11+0100 | in-work | Implementation started |
| 2026-11-25T19:39+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
