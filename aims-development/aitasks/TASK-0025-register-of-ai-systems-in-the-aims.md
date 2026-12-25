# TASK-0025: Register of AI systems in the AIMS template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0025 |
| **Short description** | Register of AI systems in the AIMS template |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0019, TASK-0020, TASK-0022, TASK-0024, TASK-0030, TASK-0032 |

## Motivation

Almost every part of an AIMS refers to the AI systems of the organization: the context of the
organization names the AI systems and the organization's roles for them (chapter 4), risk and
impact assessments are made per AI system (6.1.2, 6.1.4, Annex A.5), and the Annex A controls
require documented information about the resources (A.4), the life cycle (A.6), the intended
use (A.9) and the third parties (A.10) of each AI system. Without a register, the
organization has no complete and current list of its AI systems, and the other processes have
nothing to refer to. `aims-development/doc/architecture.md` already plans the AI system inventory in
`registers/` and the ID prefix `AIS-` (topics 2 and 3), but the template does not contain it
yet.

## Task description

Add to the template a register of all AI systems compliant to ISO/IEC 42001 (user's wording).
Since TASK-0029, the template is a project template whose AIMS content is in the main
directory of the repository (moved there by TASK-0030); all paths below are relative to it.

- **Register structure:** a register in `registers/` with one file per AI system, following
  `aims-development/doc/architecture.md`, topic 3 ("Registers keep one file per entry"), e.g.
  `registers/ai-systems/AIS-0001.md` with the ID prefix `AIS-`. Every entry has the meta
  information keys of topic 3 and is managed according to the policy "Control of documented
  information".
- **Content of an entry:** derive the information that ISO/IEC 42001 needs about an AI system
  from the chapters and Annex A controls (consult the configured ISO source, see `AGENTS.md`;
  reference it only by number, never copy its text), e.g.: name and description, intended
  purpose and intended use (A.9.4), the organization's roles for the AI system (e.g.
  provider, producer, customer, user; chapter 4.1), life cycle stage (A.6.2), the responsible
  role (`owner`, a role of the role catalog `policy/roles.md`), resources
  (data, tooling, system and computing, human resources; A.4.2 to A.4.6), suppliers and
  customers (A.10.3, A.10.4), and links to the risk and impact assessments of the AI system
  (6.1.2, 6.1.4, A.5) once they exist. Decide which information is kept in the front matter
  (flat values and simple lists only, e.g. for scripts) and which in the body (e.g. sections
  per topic). Propose the list of fields and their place to the user and let the user decide.
- **All templates in one place (user's wording):** all templates of the AIMS reside in one
  place, a subdirectory of the AIMS called e.g. `templates/` or `blueprints/` ("or something
  else"); propose the name to the user and let the user decide. This changes
  `aims-development/doc/architecture.md`, topic 2, where the templates are placed per process
  (`processes/<process>/`: "procedure, templates, records"): record the decision there and
  update the repository layout in `AGENTS.md` (section "Operating the AIMS"). Later
  templates (e.g. of processes) are placed there as well.
- **Template for new entries:** this directory contains the template of a new entry of the
  register of AI systems, with all agreed fields and short instructions per field. The
  register contains no entries of a real AI system, because the template does not know the
  organization. Template files are not entries of the register: the overview and the tests
  of the role catalog must not treat the template as a document with a real `owner` (e.g.
  the template leaves `owner` to be filled, and the tests skip the templates directory).
  Add the templates directory to the exclusion list of the report runner (TASK-0024), so that
  no report, in particular the review report `reports/reviews.md`, lists a template.
- **Skill to create a new AI system (user's wording):** a new AI system is created by a skill
  that uses the template and queries the information from the user using the context of the
  current AIMS. The skill is an AIMS skill in `skills/` in the format of
  `aims-development/doc/architecture.md`, topic 4 (`skills/<name>/SKILL.md` with `name` and
  `description`, short and imperative), and is listed in the skills table of the section
  "Operating the AIMS" of `AGENTS.md`. The skill:
  - copies the template to a new entry with the next free `AIS-` ID; following topic 4
    ("skills call scripts for every step that changes the AIMS"), this step is done by an
    AIMS script in `scripts/` (Python, standard library only, e.g. a new
    command next to the report runner), which the skill calls;
  - asks the user for the information of every field, one topic at a time;
  - uses the context of the current AIMS to propose answers and to keep the entry
    consistent, e.g. the roles of the role catalog for `owner`, the existing entries of the
    register (to avoid duplicates), the context of the organization (TASK-0019) and the
    systems register, as far as they exist;
  - writes the entry (status `draft`), runs the report runner so that the overview is
    updated, and follows the policy "Control of documented information" for committing the
    new entry (approval as described there, if it needs one).
  Keep the skill within the token budget of the AIMS skills (QA measure M3, TASK-0011), if
  it is defined.
- **Overview:** the register has an overview of all AI systems (e.g. ID, name, life cycle stage,
  owner) generated by the report runner of TASK-0024 as an additional report entry
  (`aims-development/doc/architecture.md`, topic 3: "overview tables are generated by scripts");
  it is empty in the template.
- **Context of the organization** (user decision, 2026-12-25): replace the note in the section
  "AI systems" of the document of TASK-0019 by a link to the generated overview. The overview
  therefore also shows the intended purpose and the organization's roles for every AI system
  (chapter 4.1); these roles are roles of the role catalog (TASK-0019).
- **Setup** (user decision, 2026-12-25, from the trial setup of TASK-0036): the user already lists
  the AI systems of the organization during the setup, but they could not be recorded without a
  register. Adapt the setup, so that it already creates the entries of the AI systems in the
  register:
  - It takes over the AI systems the user has named in `SETUP-04` (context of the organization),
    asks whether the list is complete, and asks only for the information that is still missing.
    An organization without AI systems can answer "none"; the register then stays empty.
  - The entries are created with the same AIMS script as in the skill. It must work in the state
    `in-setup`, too. Information that the user does not know yet may stay open, but the entry
    must not contain a `TO-BE-SET(...)` placeholder, because the setup could not be finished
    otherwise; propose to the user which fields are required during the setup.
  - Propose to the user where the setup asks for it, e.g. in a setup task of its own directly
    after `SETUP-04` (renumber the later ones, `setup/README.md`), or as a further round of
    `SETUP-04`, and let the user decide.
  - Adapt the texts of `SETUP-04` that say that the AI systems are recorded later, and the
    sentence in `README.md` that lists what the setup asks for.
- **Roles:** every role used in the register (e.g. `owner`) is a role of the role catalog
  (TASK-0022); if the register needs a new role (e.g. an owner per AI system), propose it to
  the user and add it to the catalog first.
- **Documentation:** add the register to the repository layout in `AGENTS.md` (section
  "Operating the AIMS", with the skill to add an AI system) and update
  `aims-development/doc/architecture.md`, topic 2 and 3, if the location or the ID prefix differ
  from what is recorded there.
- Out of scope: a skill or script that changes or withdraws existing register entries (can be
  a separate task); moving templates of other parts of the AIMS (there are none yet); the
  risk and impact assessment processes themselves; the register of interested parties.

## Acceptance criteria

- [ ] `registers/` contains the register of AI systems at the location and with
      the ID prefix agreed with the user, and no entry of a real AI system.
- [ ] All templates of the AIMS are in one directory with the name agreed with the user; it
      contains the template for a new AI system with all agreed fields and their
      instructions. `aims-development/doc/architecture.md`, topic 2, and the repository layout in
      `AGENTS.md` (section "Operating the AIMS") describe the directory, and topic 2 no
      longer places templates in `processes/<process>/`.
- [ ] An AIMS skill in `skills/<name>/SKILL.md` (with `name` and
      `description`) creates a new AI system: it uses the template, assigns the next free ID
      by calling an AIMS script,
      asks the user for the information, uses the context of the current AIMS (at least the
      role catalog and the existing entries of the register) and updates the overview; it is
      listed in the skills table of the section "Operating the AIMS" of `AGENTS.md`.
- [ ] A test in `aims-development/tests/` runs the script that creates an entry in a temporary
      copy of the repository twice and checks that it creates two entries with consecutive IDs
      from the template.
- [ ] The setup creates an entry in the register for every AI system the user names, at the
      place agreed with the user, and `SETUP-04` no longer says that they are recorded later.
- [ ] `aims-development/tests/test_setup_aims.py` creates two AI systems during the setup and
      checks that the register and the overview contain both and that
      `aims-development/scripts/check.sh` passes in the states `in-setup` and `operational`; a
      further test finishes the setup without an AI system.
- [ ] The templates directory is in the exclusion list of the report runner; a test checks
      that the review report of the repository does not list the template.
- [ ] The overview and the role catalog tests ignore the template; a test checks that the
      overview of the repository without entries lists no AI system.
- [ ] The fields of an entry and their place (front matter or body) are agreed with the user;
      each field names the ISO/IEC 42001 chapters or Annex A controls it serves (by number
      only), and the front matter follows the subset of `aims-development/doc/architecture.md`,
      topic 3.
- [ ] The report runner of TASK-0024 creates an overview of all AI systems of the register;
      a test creates two entries in a temporary copy of the repository and checks that the
      overview lists both, and `--check` succeeds on the copy.
- [ ] The section "AI systems" of the document on the context of the organization links the
      overview, which shows the intended purpose and the organization's roles for every AI
      system.
- [ ] Every role used in the register is a role of the role catalog; the tests of
      `aims-development/tests/test_role_catalog.py` pass for the new files.
- [ ] A test in `aims-development/tests/` checks that the repository contains the register with
      the template and the overview.
- [ ] `AGENTS.md` (section "Operating the AIMS") lists the register and states that a new AI
      system is created with the skill; `aims-development/scripts/check.sh` passes.
- [ ] The requirements map `iso42001-map.md` is updated accordingly: the status
      and the implementation links of every ISO/IEC 42001 requirement or Annex A control the
      change affects (check at least 4.1, A.4.2 to A.4.6, A.6.2, A.9.4, A.10.3 and A.10.4).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T17:06+0100 | open   | Task created  |
