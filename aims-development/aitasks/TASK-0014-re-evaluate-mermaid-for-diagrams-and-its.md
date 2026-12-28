# TASK-0014: Re-evaluate Mermaid for diagrams and its syntax check

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0014 |
| **Short description** | Re-evaluate Mermaid for diagrams and its syntax check |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007 |

## Motivation

In TASK-0007 the user rejected the QA measure M8 (Mermaid syntax check with `mermaid-cli`),
because `mermaid-cli` needs Node.js, which conflicts with minimal tools (see
`aims-development/doc/qameasures.md`). The user asked to check later whether Mermaid is the best
solution for diagrams in the AIMS, and then to recheck whether the diagram syntax should be
checked, with `mermaid-cli` or any other tool. Mermaid is currently prescribed by
`aims-development/doc/architecture.md`, topic 3, and its rendering on the Git server by topic 8.

## Task description

1. Evaluate whether Mermaid is the best solution for diagrams in aica-ai-ms and the AIMS.
   Present Mermaid and at least one alternative (e.g. PlantUML, D2, Graphviz, or diagrams as
   images), with their advantages and disadvantages with respect to
   `aims-development/doc/qualityobjectives.md` and `aims-development/doc/context.md` (e.g.
   rendering by GitHub and GitLab, minimal tools, permissive licenses, editing by the AI). The
   user decides.
2. Then recheck whether the syntax of the diagrams should be checked automatically, with
   `mermaid-cli` or any other tool (for the decided diagram solution), with the advantages and
   disadvantages of each option. The user decides.
3. Record both decisions with the alternatives and the rationale: the diagram solution in
   `aims-development/doc/architecture.md` (topic 3, and topic 8 if the rendering changes), the
   syntax check in `aims-development/doc/qameasures.md`.
4. If the user decides on a syntax check, create a task for its implementation with the skill
   `add-task`. If the user changes the diagram solution, create a task for adapting the
   existing documents and diagrams.

Related: TASK-0008 (export) also has to handle diagrams.

## Acceptance criteria

- [x] The user has decided on the diagram solution after a comparison of Mermaid with at least
      one alternative; `aims-development/doc/architecture.md` records the decision, the
      alternatives and the rationale.
- [x] The user has decided whether and with which tool the diagram syntax is checked;
      `aims-development/doc/qameasures.md` records the decision, the alternatives and the rationale.
- [x] For each resulting piece of work (syntax check, adaptation to another diagram solution) a
      task exists, created with the skill `add-task`.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
| 2026-12-28T17:11+0100 | in-work | Implementation started |
| 2026-12-28T17:23+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
