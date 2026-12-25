# TASK-0038: Setup task: language of the AIMS, translate all documents

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0038 |
| **Short description** | Setup task: language of the AIMS, translate all documents |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0032, TASK-0020 |

## Motivation

The AIMS template is in English. It should be possible to use it with every language: the
people of an organization must understand its policies, processes and registers, and in many
organizations they do not work in English. Today, the setup neither asks for the language nor
translates anything, and scripts and tests expect English texts.

## Task description

- **First setup step:** add a setup task that asks for the language of the AIMS and translates
  all documents accordingly. It becomes `SETUP-01` (layout and renumbering of the later setup
  tasks: `setup/README.md`), so that all later setup tasks work on the translated documents and
  write in this language. The proposed answer is the language in which the user talks to the
  AI assistant. Every language is possible, not only a fixed list. If the user chooses English,
  nothing is translated.
- **Translation by the AI assistant:** the AI translates the documents; the user checks the
  result before the commit, like in every setup task. The setup skill
  `setup/skills/setup-aims/SKILL.md` says that all changes are made by scripts or AIMS skills;
  adapt this rule for the translation. An interrupted translation can be continued.
- **Which files:** all documents of the AIMS, i.e. `policy/`, `processes/`, `registers/`,
  `iso42001-map.md`, `README.md` and the starter documents in `aims-development/doc/`. Propose
  to the user how to handle the files for the AI and for the development (`AGENTS.md`,
  `skills/`, the other documents in `aims-development/doc/`, the texts of the scripts), with the
  consequences for the scripts and tests that read them. `setup/` itself is removed at the end
  of the setup and is not translated; the AI asks its questions in the chosen language.
- **What must not change:** everything that scripts, links or other documents refer to, e.g.
  file names, the keys of the front matter and their fixed values (such as `status: draft`),
  IDs, placeholders `TO-BE-SET(<key>)`, link targets, HTML anchors and numbers of chapters and
  controls.
- **Texts that scripts and tests expect in English:** find them and make them independent of the
  language, or keep them unchanged by a documented rule. Known examples:
  - the headings "About this project" (`init_aims.py`) and "Setup of the AIMS"
    (`SETUP_SECTION` in `setup_aims.py`), which the final setup task looks for,
  - the names of the roles, which `owner` and `approvers` use and the role catalog defines,
  - headings, table headers and titles in the tests that stay in the AIMS
    (`aims-development/tests/test_aims_content.py`, `aims-development/tests/test_role_catalog.py`),
  - the texts of the generated reports in `scripts/reports.py`: the reports are AIMS documents,
    too, and are generated again with every commit.
- **Later changes:** record the chosen language in the front matter of `AGENTS.md`, where
  `aims_state` is also stored (user decision, 2026-12-25), e.g. with the key `aims_language`, so
  that the AI writes new and changed documents in this language during operation. The AIMS
  template itself records English.
- **ISO/IEC 42001:** the rule of `aims-development/doc/context.md` also applies to translations:
  use own words, and never copy text from an official translation of the standard.

Out of scope: an AIMS in several languages at the same time, ready-made translations in the
template, and changing the language of an operational AIMS.

## Acceptance criteria

- [ ] `SETUP-01` asks for the language and describes the translation; the later setup tasks are
      renumbered, and `python3 setup/scripts/check_state.py` passes.
- [ ] The front matter of `AGENTS.md` records the language: English in the template, and the
      chosen language after `SETUP-01`; a test checks this.
- [ ] The decisions of the user on the files for the AI and the development, on the texts that
      stay in English and on the place of the language are recorded in
      `aims-development/doc/architecture.md`.
- [ ] A test sets up an AIMS whose documents contain translated headings, table headers and
      texts with non-ASCII characters, up to the state `operational`; afterwards
      `aims-development/scripts/check.sh` passes in this AIMS.
- [ ] The generated reports follow the decision on the language, and
      `python3 scripts/reports.py --check` passes in the translated AIMS.
- [ ] A check finds translations that changed something that must not change, at least front
      matter keys, IDs, placeholders and link targets; a test covers each case.
- [ ] `AGENTS.md` tells the AI to write new and changed AIMS documents in the recorded language.
- [ ] The AI has translated a trial AIMS outside this repository into a language other than
      English chosen by the user, and the user has confirmed that the result is understandable.
- [ ] With English as the answer, the setup changes no document except the recorded language.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T13:56+0100 | open   | Task created  |
