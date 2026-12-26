# TASK-0025: Register of AI systems in the AIMS template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0025 |
| **Short description** | Register of AI systems in the AIMS template |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0019, TASK-0020, TASK-0022, TASK-0023, TASK-0024, TASK-0030, TASK-0032 |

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
All paths below are relative to the root of the repository. All decisions named here were made
by the user on 2026-12-25; record them in `aims-development/doc/architecture.md` (topics 2 and 3).

- **Register structure:** `registers/ai-systems/` with one file per AI system, e.g.
  `registers/ai-systems/AIS-0001.md`, with the ID prefix `AIS-`. Every entry has the meta
  information keys of `aims-development/doc/architecture.md`, topic 3, and is managed according
  to the policy "Control of documented information".
- **Front matter of an entry:** the usual keys and four additional ones:

  | Key | Content | Required |
  |-----|---------|----------|
  | `title` | name of the AI system | yes |
  | `owner` | always `AI system owner`, a new role of the role catalog | yes |
  | `approval` | `no`, because the entry only records facts; whether an AI system may be used is decided in the process of TASK-0046 | yes |
  | `purpose` | intended purpose in one sentence (4.1) | yes |
  | `organization_roles` | list of the roles of the organization for the AI system: `AI provider`, `AI producer`, `AI customer`, `AI partner` (4.1) | yes, at least one |
  | `life_cycle_state` | `planned`, `development`, `operation` or `retired` (A.6.2) | yes |
  | `responsible` | who holds the role AI system owner for this AI system: any function or person of the organization, e.g. "Head of HR" | yes |

- **Life cycle states:** `planned` (considered or being prepared, not in use yet), `development`
  (being built, adapted or tested, also a purchased system that is being configured),
  `operation` (in use), `retired` (no longer used; the entry stays as evidence). The template
  maps them to the life cycle stages of ISO/IEC 22989:2022, clause 6.2, to which ISO/IEC 42001
  refers (B.6.1.3):

  | State | Stages of ISO/IEC 22989 |
  |-------|-------------------------|
  | `planned` | inception |
  | `development` | design and development; verification and validation; deployment, until the system is in use |
  | `operation` | operation and monitoring; continuous validation; re-evaluation |
  | `retired` | retirement |

  Reason (user): start with a simple approach and check whether it holds. ISO/IEC 42001 allows an
  organization to define its own stages. Alternative discussed: the eight stages as values; they
  are familiar to auditors, but harder to choose from, and a system can be in several of them at
  once. TASK-0046 checks whether the four states are sufficient.
- **Body of an entry:** sections for
  - the description,
  - the intended use and its limits (A.9.4),
  - the resources: data, tools and models, system and computing resources, people (A.4.2 to
    A.4.6),
  - suppliers and customers (A.10.3, A.10.4),
  - related documents, e.g. the risk and impact assessments (6.1.2, 6.1.4, A.5) and the technical
    documentation, once they exist.

  Everything in the body may stay "Not known yet". Keep the sections short: later tasks add
  details, e.g. data (TASK-0047) and suppliers (TASK-0050). Consult the configured ISO source
  (see `AGENTS.md`), but reference it only by number and never copy its text.
- **Role "AI system owner":** add it to the role catalog `policy/roles.md`. It describes what the
  person responsible for an AI system has to do, e.g. keep the entry up to date and make sure
  that the system is used as intended. The column of the role holders refers to the key
  `responsible` of the entries, because everybody in the organization can be responsible for an
  AI system. As in the catalog, functions are preferred to names. `SETUP-05` tells the AI not to
  ask for a holder of this role.
- **All templates in one place (user's wording):** all templates of the AIMS reside in the
  directory `templates/`, with the same structure as the AIMS, e.g.
  `templates/registers/ai-system.md`. The file is at the same depth as an entry, so that
  relative links are valid in both (QA-6 also checks the templates). This changes
  `aims-development/doc/architecture.md`, topic 2, where the templates are placed per process
  (`processes/<process>/`: "procedure, templates, records"): record the decision there and
  update the repository layout in `AGENTS.md` (section "Operating the AIMS"). Later
  templates (e.g. of processes) are placed there as well.
- **Template for new entries:** `templates/registers/ai-system.md` contains all fields with short
  instructions per field, which name the ISO/IEC 42001 chapters or Annex A controls the field
  serves. A finished entry contains no instructions of the template. The register contains no
  entries of a real AI system, because the template does not know the organization. Template
  files are not entries of the register: add `templates` to `EXCLUDED_DIRS` in
  `scripts/reports.py`, so that no report lists a template; the tests of the AIMS documents
  (`aims_documents()`) then skip them, too.
- **Script:** a new entry is created by an AIMS script in `scripts/` (Python, standard library
  only), because "skills call scripts for every step that changes the AIMS"
  (`aims-development/doc/architecture.md`, topic 4). It copies the template to a new entry with
  the next free `AIS-` ID (the highest existing one plus one, also counting withdrawn entries),
  fills in the front matter, and refuses missing or invalid values without changing anything.
  Later registers should be able to use it, too (e.g. the risks of TASK-0041).
- **Skill to create a new AI system (user's wording):** a new AI system is created by a skill
  that uses the template and queries the information from the user using the context of the
  current AIMS. The skill is an AIMS skill in `skills/` in the format of
  `aims-development/doc/architecture.md`, topic 4 (`skills/<name>/SKILL.md` with `name` and
  `description`, short and imperative), and is listed in a skills table in the section
  "Operating the AIMS" of `AGENTS.md`, which replaces "No AIMS skills yet". The skill:
  - asks the user for the information of every field, one topic at a time;
  - uses the context of the current AIMS to propose answers and to keep the entry
    consistent, e.g. the existing entries of the register (to avoid duplicates), the role
    holders of the role catalog and `policy/context-of-the-organization.md`;
  - calls the script, writes the body (status `draft`), runs the report runner so that the
    overview is updated, and follows the policy "Control of documented information" for
    committing the new entry.

  Keep the skill within the token budget of the AIMS skills (QA measure M3, TASK-0011), if
  it is defined.
- **Overview:** the report runner `scripts/reports.py` generates an overview of all AI systems that
  are not withdrawn, as an additional entry of `REPORTS`: ID, name, purpose, roles of the
  organization, life cycle state and responsible. It is empty in the template.
- **Context of the organization:** replace the note in the section "AI systems" of
  `policy/context-of-the-organization.md` by a link to the overview, and adapt the sentence on
  this note in the completion check of `SETUP-04`.
- **Automatic check of the entries:** a test in `aims-development/tests/`, which stays in every
  AIMS, checks that the IDs are unique and match the file names, all required fields are filled
  in, and `organization_roles` and `life_cycle_state` contain only valid values.
- **Tests:** the tests in `aims-development/tests/` stay in every AIMS, whose register has entries.
  Checks that the register is empty therefore belong to `test_template_content.py`, which only
  the template keeps.
- **Documentation:** add the register, `templates/` and the skill to the repository layout in
  `AGENTS.md` (section "Operating the AIMS") or, if TASK-0035 has moved it, in the policy. Adapt
  `README.md` and `setup/starter/` in the same way where they describe the structure.
- Out of scope: creating the entries during the setup (TASK-0053); a skill or script that changes
  or withdraws existing register entries (can be a separate task); moving templates of other
  parts of the AIMS (there are none yet); the risk and impact assessment processes themselves;
  the register of interested parties.

## Acceptance criteria

- [x] `registers/ai-systems/` exists and contains no entry of a real AI system; a test in
      `test_template_content.py` checks this and that the overview lists no AI system.
- [x] `templates/registers/ai-system.md` contains all fields of the task description with their
      instructions; each field names the ISO/IEC 42001 chapters or Annex A controls it serves (by
      number only), and the life cycle states are mapped to the stages of ISO/IEC 22989.
- [x] `aims-development/doc/architecture.md`, topic 2, and the repository layout describe
      `templates/`, and neither places templates in `processes/<process>/` any more. Topics 2
      and 3 record the decisions of the user.
- [x] `templates` is in `EXCLUDED_DIRS`; a test checks that no report of the repository lists a
      template.
- [x] `policy/roles.md` contains the role "AI system owner", and `SETUP-05` does not ask for its
      holder.
- [x] Tests run the script in a temporary copy of the repository: two calls create two entries
      with consecutive IDs from the template, also after an entry was withdrawn; a missing
      required value, an unknown role of the organization and an unknown life cycle state are
      refused without changes.
- [x] A test creates two entries in a temporary copy and checks that the overview lists both with
      purpose, roles of the organization, life cycle state and responsible, that a withdrawn entry
      is not listed, and that `python3 scripts/reports.py --check` succeeds on the copy.
- [x] The automatic check of the entries finds a duplicate ID, an ID that does not match the file
      name, an empty required field, and invalid values of `organization_roles` and
      `life_cycle_state`; a test or a trial with a deliberate error shows each case.
- [x] An AIMS skill in `skills/<name>/SKILL.md` creates a new AI system as described above and is
      listed in the skills table of the section "Operating the AIMS" of `AGENTS.md`, which
      states that a new AI system is created with this skill.
- [x] In a temporary copy of the repository, one AI system is created by following the skill;
      afterwards `aims-development/scripts/check.sh` passes in the copy.
- [x] The section "AI systems" of `policy/context-of-the-organization.md` links the overview.
- [x] The requirements map `iso42001-map.md` is updated accordingly: the status
      and the implementation links of every ISO/IEC 42001 requirement or Annex A control the
      change affects (check at least 4.1, A.3.2, A.4.2 to A.4.6, A.6.2, A.9.4, A.10.3 and
      A.10.4); requirements that are only partly covered are not `implemented`.
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-16T17:06+0100 | open   | Task created  |
| 2026-12-25T22:28+0100 | in-work | Implementation started |
| 2026-12-25T22:32+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
