# TASK-0026: Setup skill and setup script for the generator

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0026 |
| **Short description** | Setup skill and setup script for the generator |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

`doc/architecture.md` decides that an organization sets up its AIMS with "a setup skill backed
by a script" (topic 1) and that "the setup skill and script create the input repository and
the AIMS repository as new Git repositories" (topic 9). Today only the generator exists
(`python3 -m generator --input DIR --output DIR`): the organization has to create the input
repository and its `organization.md` by hand and to know the generator's options. The split
agreed with the user is: the **script** does everything deterministic (creating the
repositories, generating the AIMS), so it is repeatable and tested, also without an AI; the
**skill** conducts the conversation with the user (asks the questions, proposes answers,
writes them into the input repository) and calls the script. The setup steps of TASK-0017,
TASK-0020 and TASK-0023 extend this skill, so it must exist first.

## Task description

Create the skill and the script for the generator (user's wording): the setup skill and the
setup script of `doc/architecture.md`, topics 1 and 9.

- **Setup script:** a script that the setup skill calls for every step that changes files
  (`doc/architecture.md`, topic 4), in Python 3.12 with the standard library only (topic 5),
  e.g. as subcommands of the generator (`python3 -m generator init-input ...` and the
  existing generation) or as a separate script in `scripts/`. Propose the form, the
  command names, the default directory names and whether the new input repository gets an
  initial commit (as the generated AIMS does) to the user and let the user decide. If the
  existing command line `python3 -m generator --input DIR --output DIR` changes, update its
  tests and documentation. "Next to the generator" means in the parent directory of the
  generator repository (`doc/architecture.md`, topic 9). It provides at least:
  - **create the input repository:** a new Git repository with an `organization.md` that
    contains the organization's name (format of `doc/buildAndTest.md`), by default next to
    the generator; an existing directory that is not empty is an error, and so is a name
    that cannot be stored as a flat front matter value (empty or with a line break,
    `doc/architecture.md`, topic 3);
  - **generate the AIMS:** from the input repository into a new AIMS repository, by default
    next to the generator, with the optional ISO/IEC 42001 source (`--iso-source`); this
    reuses the existing generator.
  It prints what it did and the next steps (e.g. pushing both repositories to the
  organization's Git server), and reports errors clearly as the generator does.
- **Setup skill:** a skill in `skills/` of this repository (not in `aims-template/`, because it
  sets up the generator's input and is not part of the generated AIMS; user decision recorded
  in TASK-0017), e.g. `skills/setup-aims/SKILL.md`, in the format of
  `doc/architecture.md`, topic 4 (`name`, `description`, short and imperative). It
  - asks the user for the organization's name, the locations of the input repository and of
    the AIMS (proposing the defaults) and the optional ISO/IEC 42001 source;
  - creates the input repository with the setup script;
  - contains a clearly marked place for the setup steps that ask for the input data (the
    first step is added by TASK-0017, further steps by TASK-0020 and TASK-0023), so that
    these tasks only add their steps;
  - generates the AIMS with the setup script and reports the result and the next steps.
  The skill never writes the AIMS files itself and keeps the user's answers as given.
- **Registration and documentation:** register the skill in the skills table of `AGENTS.md`
  and in `README.md`; describe the setup (skill and script) in `doc/buildAndTest.md` (section
  "Run the generator" or a new section) and update `doc/architecture.md`, topics 1 and 9, with
  the decided form of the script.
- **Tests:** unit tests in `tests/` for every command of the setup script: creating an input
  repository (Git repository, `organization.md` with the name), the errors for an existing
  non-empty directory and for an invalid name, and the generation of an AIMS from a newly
  created input repository with the default and with explicit locations. The tests write
  only into temporary directories, never next to the real generator: for the default
  locations, they replace the parent directory used for the defaults (e.g. by a parameter or
  by patching it).
- Out of scope: the questions of the setup steps and their input data (TASK-0017: management
  of documented information; TASK-0020: context of the organization; TASK-0023: role
  catalog); the named project and its name in the input repository (TASK-0027, which extends
  the setup script and skill of this task); pushing the repositories to a Git server.

## Acceptance criteria

- [x] The setup script exists in the form and with the commands agreed with the user, in
      Python with the standard library only, and has a short header comment or help text
      that explains how to call it.
- [x] The setup script creates a new input repository (a Git repository with an
      `organization.md` with the organization's name), by default in the parent directory
      of the generator repository, and reports an existing non-empty directory and an empty
      or multi-line name as errors; tests check all three, using temporary directories
      only.
- [x] The setup script generates an AIMS from the input repository, by default in the
      parent directory of the generator repository, optionally with an ISO/IEC 42001 source;
      tests create an input repository and generate an AIMS from it with the default and
      with explicit locations.
- [x] After each command, the setup script prints what it did and the next steps (e.g.
      pushing both repositories to the organization's Git server); errors are printed as
      `error: ...` with exit code 1, as by the generator.
- [x] The setup skill exists in `skills/<name>/SKILL.md` with `name` and `description`, asks
      for the organization's name, the locations and the optional ISO/IEC 42001 source,
      calls the setup script for every step that changes files (it never writes the input
      or AIMS files itself), and contains a marked place for the setup steps of TASK-0017,
      TASK-0020 and TASK-0023.
- [x] The skill is registered in `AGENTS.md` and `README.md`; the setup is described in
      `doc/buildAndTest.md`, and `doc/architecture.md`, topics 1 and 9, records the form of
      the script.
- [x] `scripts/check.sh` passes (including the skill check QA-5 and the existing generator
      tests, adapted if the generator's command line changed).

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T17:40+0100 | open   | Task created  |
| 2026-12-17T12:52+0100 | in-work | Implementation started |
| 2026-12-17T12:58+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
