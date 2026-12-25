# TASK-0015: Configurable external source of the ISO/IEC 42001 text

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0015 |
| **Short description** | Configurable external source of the ISO/IEC 42001 text |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

It is helpful to have the ISO/IEC 42001 specification available to the AI, e.g. to check what a
chapter or an Annex A control requires when writing conformance questions, AIMS documents or
conformity assessments. But the usage license of the standard is restricted: its text must not
be included in this project or in the generated AIMS, neither completely nor partially (see
`doc/context.md`, *Legal and regulatory requirements*). Users who have a licensed copy can keep
it outside the repository, e.g. converted to Markdown. If a reference to such an external
source can be configured, the AI can use the actual text where necessary instead of relying on
its own knowledge of the standard, which improves correctness, while the text stays out of the
repositories.

The user has the specification converted to Markdown in a local directory, e.g.
`<path-to>/ISO_42001_AI_Readable` (one file per chapter and annex, e.g. `00_INDEX.md`,
`04_CONTEXT_OF_ORGANIZATION.md` … `10_IMPROVEMENT.md`, `ANNEX_A_CONTROLS.md` …
`ANNEX_D_CROSS_DOMAIN.md`, `BIBLIOGRAPHY.md`).

## Task description

Adapt this project so that a reference to an external source of the specification can be
configured and is then used by the AI where necessary.

1. Scope (decided by the user): the reference is mainly for this project, i.e. the
   development of aica-ai-ms (e.g. when writing the template documents and conformance
   questions). The generated AIMS uses the reference too, so it is a parameter of the AIMS
   generation that the generator passes on to the generated AIMS.
2. Decide with the user where and in which form the reference is configured (e.g. a local
   directory path, possibly also a URL), both for this project and as a generation parameter
   (e.g. a command line option of `python3 -m generator` or a key in the organization's input
   data). The configured value is specific to a user or an organization, so it must not be
   committed with a personal default into this project, the generator or `aims-template/`;
   in this project it is kept out of Git (e.g. an environment variable or a local file listed
   in `.gitignore`). For the generated AIMS, also decide whether the reference is committed
   into the AIMS repository (shared by all its users, which only works if the source is
   reachable for all of them, e.g. a URL or a shared drive) or kept as a local setting of each
   user there as well. Record the decision in `doc/architecture.md`.
3. Implement the configuration as decided, following `doc/architecture.md` (Python standard
   library only, front matter subset for Markdown documents).
4. Instruct the AI to use the configured source where necessary: in `AGENTS.md` of this
   project (none of the current skills in `skills/` writes content about the standard, so
   adapt a skill only if it needs the source), and in `aims-template/AGENTS.md` (and the
   AIMS skills, once they exist) of the generated AIMS. The instructions say when to consult
   the source (e.g. to look up a chapter or control by its number) and how to find the
   relevant part (e.g. via the index file), so that only the needed parts are read.
5. Everything must still work without a configured source (in this project and as a
   generation parameter); the AI then works as before. A generated AIMS without a reference
   contains no unreplaced placeholder (e.g. `{{...}}`) and no instruction that refers to a
   missing source.
6. The text of the standard read from the source must never be copied into this project or
   the generated AIMS; only references by chapter or control number and derived texts in
   our own words are allowed (`doc/context.md`). State this rule in the instructions next to
   the use of the source.
7. Update the documentation affected by the change, in particular `doc/buildAndTest.md`
   (generator call with the new parameter, how to configure the source for this project) and
   `doc/context.md` (*3rd party systems*: the optional external source of the standard).

Related tasks: TASK-0009 (validation of the AIMS template documents) and TASK-0011 (token
budget of the AIMS skills) will check the template changes of this task; keep the new
instructions in `aims-template/AGENTS.md` short.

Out of scope: converting the standard to Markdown, and shipping or distributing any part of
its text.

## Acceptance criteria

- [x] The decision about where and how the external source is configured, with the
      alternatives and the rationale, is recorded in `doc/architecture.md`.
- [x] The reference to an external source of ISO/IEC 42001 can be configured for this project
      as decided, and no personal path is committed as a default value.
- [x] The generator accepts the reference as an optional generation parameter and passes it on
      to the generated AIMS as decided.
- [x] The AI instructions of this project (`AGENTS.md`) and of the generated AIMS
      (`aims-template/AGENTS.md`) tell the AI when and how to use the configured source,
      and that its text must not be copied into the repository.
- [x] Without a configured source, the generator works as before, and all tests and checks
      pass (`scripts/check.sh`).
- [x] Unit tests in `tests/` check that a reference given at generation arrives in the
      generated AIMS, and that an AIMS generated without a reference contains no unreplaced
      `{{...}}` placeholder.
- [x] Configuring the source for this project does not change the output of
      `git status --short` (the configured value stays out of Git).
- [x] `doc/buildAndTest.md` describes the new generation parameter and how to configure the
      source for this project; `doc/context.md` mentions the optional external source.
- [x] With the user's local directory `ISO_42001_AI_Readable` configured, the AI can look up
      a given chapter or Annex A control (e.g. `6.1.2`, `A.5.2`) in the source; checked
      manually with the user. *Confirmed by the user.*

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-11T09:27+0100 | open   | Task created  |
| 2026-12-11T14:17+0100 | in-work | Implementation started |
| 2026-12-11T14:27+0100 | waiting | Waiting for the user's check of the lookup of 6.1.2 and A.5.2 in the configured source |
| 2026-12-11T14:41+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
