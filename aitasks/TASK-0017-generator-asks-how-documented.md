# TASK-0017: Setup and AIMS skill: management of documented information

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0017 |
| **Short description** | Setup and AIMS skill: management of documented information |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0016, TASK-0021, TASK-0022, TASK-0029, TASK-0032 |

## Motivation

Before the AIMS is set up, the organization must decide how its documented information is
managed (ISO/IEC 42001, chapter 7.5), because every later AIMS document depends on it. As the
first step of the setup, the organization should therefore be asked about it, so that the
policy "Control of documented information" (TASK-0016) fits the organization instead of
staying generic.

Since TASK-0029, aica-ai-ms is a project template that is set up in place
(`doc/architecture.md`, topics 1 and 9): the questions are an AIMS skill, because they must be
asked again when the management of documented information changes, and a setup task runs this
skill for the first time. The input repository, the named project and the test project
"SW Vendor" of TASK-0026 and TASK-0027 are replaced.

## Task description

Ask, as the first setup task about the content of the AIMS (after the name of the organization
and the ISO/IEC 42001 source), how documented information should be managed, and tailor the
policy "Control of documented information" of TASK-0016 in place with the answers.

- **Questions:** determine the questions from the policy "Control of documented
  information" (TASK-0016, changed by TASK-0021 and TASK-0022), e.g. the Git server and its
  URL, and the default review interval. Propose the list of questions to the user and let
  the user decide. Not asked here, because they are decided elsewhere: the meta information
  keys (fixed by `doc/architecture.md`, topic 3, and checked by the tests), and who approves:
  approvals are given by the roles in `approvers`, which name roles of the role catalog
  (TASK-0022); the organization's roles and their holders are set up by TASK-0023.
- **AIMS skill:** an AIMS skill in `skills/` (format of `doc/architecture.md`, topic 4,
  listed in the section "Operating the AIMS" of `AGENTS.md`) asks the questions, proposes
  answers, and tailors the policy in place with the answers; it can be run again during
  operation when the management of documented information changes. Changes of files are made
  by scripts where the skill fills in values (e.g. the placeholders of the format of
  TASK-0030), following topic 4; propose to the user which changes are made by a script.
  Keep the user's answers as given.
- **Setup task:** add the setup task that runs this skill for the first time in
  `setup/tasks/`, in the layout of `setup/README.md`, directly after `SETUP-02` (source of the
  ISO/IEC 42001 text), i.e. as `SETUP-03`, and renumber the later setup tasks.
- **No unfilled placeholders:** after the skill has run, the policy contains no placeholder;
  a missing or invalid answer is reported as an error or replaced by a documented default.
- **Tests:** a test runs the scripts of the skill with fixed answers on a temporary copy of
  the repository and checks that the policy is tailored with the answers and contains no
  placeholder; tests check the error or default for missing or invalid answers. If the
  scenario tests of TASK-0010 exist, extend their sample organizations with answers of this
  setup task.
- Document the questions in the skill and the setup task.

## Acceptance criteria

- [ ] An AIMS skill in `skills/<name>/SKILL.md` asks how documented information should be
      managed, with the list of questions agreed with the user, and tailors the policy
      "Control of documented information" in place; it is listed in the section "Operating
      the AIMS" of `AGENTS.md`.
- [ ] A setup task in `setup/tasks/` runs this skill, directly after `SETUP-02`, and the IDs of the setup tasks are consecutive.
- [ ] A test runs the scripts of the skill with fixed answers on a temporary copy of the
      repository and checks that the policy contains the answers and no placeholder.
- [ ] Missing or invalid answers lead to a clear error message or a documented default, and
      tests check this.
- [ ] The rows of `iso42001-map.md` affected by the changes (at least 7.5) still link the
      policy and have the correct status.
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-14T10:28+0100 | open   | Task created  |
