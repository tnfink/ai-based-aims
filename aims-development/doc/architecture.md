# Software Architecture

This document describes the software architecture of aica-ai-ms, decided by the user topic by
topic. It is based on `README.md`, the quality objectives in
`aims-development/doc/qualityobjectives.md` and the context and constraints in
`aims-development/doc/context.md`. Every implementation must follow it.

**Existing code:** aica-ai-ms does not build on existing application code. The scripts in
`aims-development/scripts/` (e.g. `tasks.sh`), the development skills in `skills/` and the
documents in `aims-development/doc/` belong to the development process of this project. Since aica-ai-ms
is a project template (topic 1), the generic parts of this development process stay in every
AIMS, so that the organization can improve its AIMS with the same task workflow.

## Terms

These terms are used in all documents, tasks and scripts (user decision, 2026-12-24):

| Term | Meaning |
|------|---------|
| **AIMS template** (short: the template) | aica-ai-ms itself, which is developed further in this repository (state `template-development`) |
| **AIMS** | the AI management system of one organization, created from the AIMS template; it evolves on its own. The repository is an AIMS from its initialization on, i.e. in the states `initialized`, `in-setup` and `operational` (topic 1) |
| **Template-only files** | files needed only to develop the AIMS template; the initialization script removes them or replaces them by starter versions for the AIMS |
| **Setup files** | the content of `setup/`; the final setup task removes them |
| **AIMS files** | all other files: they are part of the template and stay in every AIMS |

Write "AIMS template" in full where "template" could also mean the original template for
software development, the template of a task file or a document template in `processes/`.

## 1. Structure: project template, setup and AIMS

**Decision (TASK-0029, user decisions; replaces the generator of TASK-0026 and TASK-0027):**
aica-ai-ms is an **AIMS project template**, like the original template for software
development (https://github.com/tnfink/ai-assisted-project-template). This repository is the
template, and an organization's AIMS is a copy of it that is set up in place. TASK-0030
moved the AIMS content to the main directory and removed the generator; TASK-0031
added the states' checks and the initialization script, TASK-0032 the setup.

- **AIMS content in the main directory:** the AIMS content is in the main directory of the
  repository (`policy/`, `processes/`, `registers/`, `issues/`, `templates/`, `reports/`,
  `iso42001-map.md`, the AIMS scripts in `scripts/` and the AIMS skills in `skills/`, see
  topic 2): the processes and registers are part of the AIMS. The setup tailors them in place; nothing is copied into
  the AIMS. The files of the former `aims-template/` moved there (TASK-0030); where they
  collided with development files of the same name, they were merged: one `AGENTS.md`, one
  `CLAUDE.md`, one `.gitignore`, and both kinds of skills side by side.
- **Development tooling stays:** the organization improves its AIMS and thus does development
  itself. The task workflow (`aims-development/aitasks/`, `aims-development/scripts/tasks.sh`,
  the task skills), the QA checks and the tests of the AIMS scripts stay in the AIMS.
- **Development files in `aims-development/` (TASK-0052, user decision, 2026-12-25):** the files
  used only to change the AIMS are in a directory of their own: `aitasks/`, `doc/`, `tests/` and
  the development scripts (`tasks.sh`, `check.sh`, `test.sh`, `check-consistency.sh`). So humans,
  e.g. employees and auditors, see which files do not belong to the AIMS itself. `scripts/`
  contains only the AIMS scripts. The skills stay together in `skills/`, because
  `.claude/skills` is one symbolic link; files that tools or readers expect in the main
  directory stay there, too. Completed tasks and commits before the move name the old paths
  (`doc/`, `aitasks/`, `tests/`, `scripts/`).
- **Two audiences:** `AGENTS.md` has a section "Operating the AIMS" (AIMS skills,
  conventions of the documents) and a section "Changing the AIMS" (task workflow,
  development skills, QA), each with its own skills table. All skills stay in `skills/`.
- **Template-only files** (the development tasks of the template in `aims-development/aitasks/`,
  `LICENSE`, `aims-development/doc/context.md`, `aims-development/doc/architecture.md`,
  `aims-development/doc/qualityobjectives.md`, the tests of the template) are listed in the
  constant `TEMPLATE_ONLY_FILES` of the initialization script, the only place that uses the list
  (user decision, 2026-12-24). The script removes them and rewrites `README.md` and the section
  "About this project" of `AGENTS.md` (topic 9). `aims-development/doc/context.md`,
  `aims-development/doc/architecture.md` and `aims-development/doc/qualityobjectives.md` are
  replaced by short starter versions for the AIMS, kept in `setup/`, because AIMS files refer to
  them. A list avoids moving these files into separate directories against the convention that
  all documentation is in `aims-development/doc/`; a test checks that every entry matches an
  existing path.
- **Directory `setup/`:** everything used only in the setup phase, each kind in its own
  subdirectory: `setup/tasks/` (setup tasks), `setup/skills/` (the setup skill `setup-aims`),
  `setup/scripts/` (the initialization script `init_aims.py`, the script of the setup
  `setup_aims.py` and the state check `check_state.py`) and `setup/starter/` (the starter
  versions of the documents above and of `README.md`, with the paths of their targets); and
  the files `setup/no-git-server.md` (see "AIMS without a Git server" below) and
  `setup/automatic-checks-task.md` (topic 10).
  `setup/README.md` describes all of it. The final setup task removes `setup/` as a whole.
- **Setup tasks:** the setup steps are setup tasks, separated from the development tasks:
  files `setup/tasks/SETUP-<NN>-<slug>.md` with their own IDs (`SETUP-01`, ...), so they
  never collide with the `TASK-` IDs. The ID gives the order: the IDs are consecutive, the
  final setup task is always the last one, and a new setup task is inserted by renumbering
  the later ones in the template (TASK-0032, user decision; discussed: a separate order number
  with gaps). A setup task has a header table with ID, short description and status (`open`
  or `done`), and the sections *Purpose*,
  *Questions* (with proposed answers), *Steps* (the scripts to run and the changes by hand),
  *Documents tailored* and *Completion check*. The questions are
  documented only in the setup tasks; there is no AIMS skill for asking them again (user
  decision, 2026-12-24, TASK-0017; first planned for the management of documented
  information, the context of the organization and the roles): the documents do not stay
  static but change with the processes of the organization, and during operation they are
  changed like every other document. The setup tasks remain traceable in
  the Git history, and their results in the AIMS documents.
- **Setup skill:** the skill `setup/skills/setup-aims/SKILL.md` works through the setup
  tasks in order. It is not registered natively: `.claude/skills` stays one symbolic link to
  `skills/`, and in the states `initialized` and `in-setup` `AGENTS.md` tells the AI to read and
  follow it, as assistants without native skill support do anyway. The setup is started with
  a plain request (e.g. "start the setup"). The tools for development tasks
  (`aims-development/scripts/tasks.sh`, `add-task`, `improve-task`, `implement-task`) do not change.
- **Script of the setup (TASK-0032, user decisions):** `setup/scripts/setup_aims.py` leads
  through the setup: `next` shows the next open setup task (the first call switches the state
  from `initialized` to `in-setup`), `done` marks a setup task as done, `set` fills in the
  placeholder of a key in all files (TASK-0017; discussed: one command per setup task), with
  `--file` also several lines such as table rows (TASK-0020; a file works the same way on
  every system, incl. Windows), `set-iso-source` configures the source of topic 11,
  `no-git-server` replaces the texts on the Git server (TASK-0039), and
  `finish` completes the final one. Invalid answers lead to an error and change nothing. The
  setup skill makes one commit per setup task after the user has confirmed its result. It asks
  all questions of a setup task in one message, unless the setup task defines several rounds
  because later answers depend on earlier ones (TASK-0020). Discussed: one script per step
  (shorter scripts, but shared code in another file).
- **Role catalog in the setup (TASK-0023, user decisions, 2026-12-25):** a setup task asks who
  holds the roles AI Officer and top management, who approves the documents and whether further
  roles are needed. The role holders are placeholders, which `set` fills in. The AI changes
  `approvers` and adds further roles by hand, and `aims-development/tests/test_role_catalog.py`
  checks the result. Discussed: a script for roles; dropped, because the test already finds the
  errors.
- **AI systems in the setup (TASK-0053, user decisions, 2026-12-25 and 2026-12-26):** a setup task
  after the role catalog records the AI systems with the skill `add-ai-system`, so that the
  questions exist only once. It asks only for the required information, for all AI systems
  together in one table, because the skill asks about every AI system separately, which takes too long for
  several AI systems. The list comes from the conversation and the context of the organization;
  no notes are stored for it. An organization can have no AI systems.
- **AI policy and commitment of top management (TASK-0042, user decisions, 2026-12-28):**
  `policy/ai-policy.md` is a complete standard text with six principles, which the organization
  confirms or changes. Only what differs in every organization is a placeholder: the goals, the other
  policies and the communication.
  - *Setup:* a setup task of its own after the AI systems, because the policy depends on them and on
    the context of the organization.
  - *Tasks of top management:* a table with the evidence in `policy/roles.md`, so that the AI policy
    stays short and can be given to interested parties without internal details. It names only
    evidence that exists; later tasks add more.
  - *Exceptions:* the AI Officer approves them in advance, with a reason and an end date. They get a
    register of their own (TASK-0060). Discussed: the issue tracker; dropped, because an exception is
    a decision that is valid for a certain time and not work to be finished. Also discussed: one
    directory for all important events; dropped, because incidents need other information (TASK-0049).
  - *Review:* the policy only lists the triggers for a review outside the interval and links to the
    policy "Control of documented information" for the rest. That policy also contains
    the diagram of the review and the approval (TASK-0061).
  - *No new AIMS skill:* `review-aims-documents` covers the review and the approval.
  - *AI objectives* (TASK-0043): the setup task asks only for ideas and always creates an issue with
    them, whose text is in `setup/objectives-issue.md`. Good objectives need time and the approved AI
    policy, but they must not be forgotten. The final setup task names the open issues.
  - *AI risks* (TASK-0041): no question, but the same setup task always creates an issue for the
    assessment of the risks, with the text in `setup/risks-issue.md`.
  - *Impacts of the AI systems* (TASK-0044): in the same way, with the text in `setup/impacts-issue.md`. This
    issue is created first, because the risks use the results.
  - *Statement of applicability* (TASK-0045): in the same way, with the text in `setup/statement-issue.md`, as the
    last of these issues.
- **AIMS without a Git server (TASK-0039, user decisions, 2026-12-25):** "no Git server" is a
  regular answer in the setup. The documents contain the texts for a Git server.
  `setup/no-git-server.md` lists every passage on the Git server and pull requests with its
  replacement, and `setup_aims.py no-git-server` replaces all of them at once; if one passage
  is not found exactly once, nothing is changed. A test sets up such an AIMS, so a passage that
  was changed only in the document is found. Discussed: complete second versions of the
  documents (every change to be made twice); both texts in the documents with markers (harder
  to read). An existing AIMS is not moved to or from a Git server by a script.
- **Final setup task:** `finish` requires a working tree without uncommitted changes, so that
  its changes can be undone with Git. It checks that all other setup tasks are done, no
  placeholder is left and the requirements map is consistent, removes the setup sections (see
  below), sets the state `operational`, runs the state check and, if it passes, removes
  `setup/`.
- **Mentions of the setup outside `setup/` (TASK-0032, user decision):** everything about the
  setup is in `setup/`. Only `AGENTS.md` and the `README.md` of the AIMS point to it, each in
  one section "Setup of the AIMS", which `finish` deletes by its heading. Lines in scripts,
  tests and `ruff.toml` that have no effect without `setup/` (e.g. the step in
  `aims-development/scripts/check.sh`) stay. Discussed: comments that mark all setup-only text
  and code for its removal (more mentions, spread over about ten files).
- **States:** the front matter key `aims_state` of `AGENTS.md` records the state of the
  repository:

  | State                  | Meaning                                       | Checks                                            |
  |------------------------|-----------------------------------------------|---------------------------------------------------|
  | `template-development` | development of the template (this repository); the committed state of the template | `setup/` complete and well-formed (setup tasks, setup skill and the reference to it in `AGENTS.md`); placeholders allowed |
  | `initialized`          | AIMS of an organization after the initialization script, setup not started | as `template-development` |
  | `in-setup`             | setup in progress                             | as `template-development`                         |
  | `operational`          | set up and in operation (not: conforming to ISO/IEC 42001) | checked once by the final setup task: no placeholders, no reference to `setup/` in `AGENTS.md` and `README.md`; no check afterwards |

  A fresh clone is still in the state `template-development`; therefore the state after the
  initialization script is called `initialized` (first named `cloned`, renamed by the user's
  decision on 2026-12-24).

  **State check (TASK-0031, user decision):** the script `setup/scripts/check_state.py`, run by
  `aims-development/scripts/check.sh` as long as it exists. It is a setup file: the final setup
  task runs it a last time and removes it with `setup/`, because an operational AIMS cannot go
  back to an earlier state, so the check is not needed any more. Its tests and those of the
  initialization script are template-only files. *Alternatives discussed:* a permanent script in
  `scripts/`; a part of the unit tests, which the setup could not call on its own.

  The removal of the template-only files is verified once, by the initialization script and
  its test, not by the state checks (user decision, 2026-12-24): the organization may add
  files with the same paths, e.g. its own `LICENSE` or `TASK-0001`.

  Transitions: `template-development` -> `initialized` by the initialization script (topic 9),
  `initialized` -> `in-setup` by the setup skill (`next`), `in-setup` -> `operational` by the
  final setup task. Only in the state `template-development`, development tasks may change the
  content of `setup/`; `AGENTS.md` states this rule (a technical check adds little: in
  `operational` there is no `setup/`, and in `in-setup` the setup skill changes it).
- **Placeholders** for the values the setup fills in must be valid in the front matter subset of
  topic 3 (e.g. `organization: TO-BE-SET` instead of `{{organization_name}}`, whose leading `{`
  is not allowed); a check finds the placeholders left. Format (TASK-0030, user decision):
  `TO-BE-SET(<key>)`, e.g. `organization: TO-BE-SET(organization_name)`; it names the value, is
  visible in the rendered Markdown and is found by the regular expression
  `TO-BE-SET\(([a-z_]+)\)` (test `aims-development/tests/test_template_content.py`). Alternative
  discussed: a plain `TO-BE-SET`, shorter but without the name of the value.
- **One `AGENTS.md` for both audiences (TASK-0030, user decision):** the sections "About this
  project", "Operating the AIMS" (reference to the structure of the AIMS, conventions
  of the documents, reports, ISO/IEC 42001 source, AIMS skills) and "Changing the AIMS" (development layout, tools,
  architecture, development skills, conventions, process). The ISO/IEC 42001 source is
  described once, for both ways to configure it (topic 11). Alternative discussed: two
  separate sections on the source, one per way.
- **Overview in the policy (TASK-0017, user decision):** the policy "Control of documented
  information" starts with an overview table of its key features, so that they are quickly
  identified. The table is part of the policy and is changed together with its text.
  Discussed: a table of settings that a script changes; dropped, because the policy itself
  changes with the processes of the organization.
- **Document control:** the policy "Control of documented information" (7.5) covers only
  the files of the AIMS in the state `operational`. A policy always defines the AIMS, not
  the template development or the initial setup: the content of `setup/`, the template-only
  files and the states `template-development`, `initialized` and `in-setup` are outside its
  scope.

**Alternatives discussed:**

- *Generator (decided first, implemented by TASK-0026 and TASK-0027):* this repository is an
  application; a setup skill and the script `python3 -m generator` (`init-input`,
  `generate`) create a separate input repository (a *named project* with
  `organization.md`) and generate a new AIMS repository from `aims-template/` and the input
  data. Clean separation of the generator, its input data and the AIMS, and the generator
  can be updated with `git pull`, but much more complicated; an existing AIMS is not updated
  by a generator update anyway, and the input repository becomes an outdated second copy of
  the AIMS content as soon as the organization changes its AIMS documents.
- *Separately published AIMS template repository:* the development of aica-ai-ms publishes a
  second template repository that contains only the AIMS skeleton. No development files for
  the organization, but an extra repository and a publishing step, and the organization
  lacks the tooling to improve its AIMS.
- *Template-only files in separate directories* instead of a list: easy to find, but against
  the convention that all documentation is in `aims-development/doc/`.
- *List of the template-only files in a separate file* (decided first, in `setup/`): can be
  edited without opening the script, but one more file to parse, used only by the script and
  its test.
- *Setup tasks in `aims-development/aitasks/` with reserved numbers* (as TASK-0001 to TASK-0007
  in the original template): no new layout, but they collide with the development tasks of
  aica-ai-ms and need a different layout anyway.
- *Native registration of the setup skill:* `.claude/skills` as a directory with one
  symbolic link per skill, maintained by a script. A slash command for the setup, but more
  links, more problems on Windows, and the final setup task must remove links.
- *Only a sentence in the policy* that `doc/`, `aitasks/` and `tests/` do not belong to the AIMS
  (TASK-0052): no move, but the directories alone do not show it.
- *Moving only `doc/`, `aitasks/` and `tests/`* (TASK-0052): fewer changes, but `scripts/` would
  still mix AIMS scripts and development scripts.
- *Splitting `skills/`, too* (TASK-0052): complete separation, but one symbolic link per skill.
- *Separate directories for development and AIMS skills* (TASK-0028): clearer separation,
  but two skill directories to register; the two sections of `AGENTS.md` suffice.

**Rationale (user):** "The generator approach makes it much more complicated." The main
reason for the generator, updates, has few use cases, "because usually there is only one AIMS
per organization. And, updates can be included from a central template by AI" (topic 9).
Development files are no problem if they are organized correctly: "The organization will
improve the AIMS. This means they will do development." A policy always defines the AIMS,
not the template development or the initial setup.

## 2. Structure of the AIMS repository

**Decision:** the AIMS is structured by AIMS process. The skeleton is in the main directory of
the template (topic 1, moved there from `aims-template/` by TASK-0030), next to the development
files in `aims-development/` (topic 1, TASK-0052) and, until the end of the setup, `setup/`:

```
AGENTS.md                 rules for the AI
policy/                   AI policy, context, scope, roles and responsibilities
processes/<process>/      one directory per AIMS process (e.g. ai-risk-management,
                          ai-impact-assessment, internal-audit, management-review,
                          incident-handling): procedure, records
registers/                cross-cutting registers: AI system inventory, exceptions, risks,
                          objectives, competences, external systems (URLs, MCP servers); e.g.
                          ai-systems/ with one directory per AI system
issues/                   issue tracker, one file per issue (topic 3)
templates/                all templates of the AIMS, in the same structure as the AIMS, e.g.
                          registers/ai-system/ai-system.md
skills/                   AIMS skills
scripts/                  scripts for consistent access to the AIMS (e.g. the report runner
                          reports.py, topic 12, registers.py for the register entries and
                          issues.py for the issues, topic 3, file_names.py for their short names,
                          risks.py and risk_criteria.py for the risks, impacts.py and
                          impact_criteria.py for the impact assessments, evaluations.py for both,
                          controls.py for the statement of applicability,
                          export.py for the export to HTML, topic 8,
                          and the front matter reader frontmatter.py, topic 5)
reports/                  generated reports, e.g. reviews.md (topic 12); never edited by hand
.githooks/                Git hooks of the AIMS: the pre-commit hook updates the reports
.github/workflows/        GitHub Actions workflow with all tests and checks (topic 10)
iso42001-map.md           requirements map: ISO/IEC 42001 chapters and Annex A controls with
                          their status and links to the implementing parts (see topic 6)
```

**Alternatives discussed:**

- *By ISO/IEC 42001 chapter* (`4-context/` … `10-improvement/`, `annex-a/`): familiar to
  auditors, but processes cut across chapters, so the AI must read several directories for
  one process, and a new version of the standard can force a restructuring.
- *By document type* (`policies/`, `procedures/`, `registers/`, `records/`, `templates/`):
  classic document management, but the documents of one process are spread over several
  directories.

**Rationale (user):** it keeps the AI context small and is easier to understand.

**Description of the structure (TASK-0035, user decisions, 2026-12-25 and 2026-12-26):** the section
"The AIMS" of `policy/context-of-the-organization.md` describes the directories and files of the
AIMS. It is the only description in an AIMS, for humans and for the AI: `AGENTS.md` and the
`README.md` of the AIMS refer to it. Before, it was a table in `AGENTS.md`, a file for the AI. The
policy names the purpose of every directory with a few stable examples, but no single scripts and
nothing that does not exist, so that a new script or register usually needs no new approval of the
policy.

**Templates (TASK-0025, user decision, 2026-12-25):** all templates of the AIMS are in one place,
the directory `templates/`, with the same structure as the AIMS. Before, they were planned in the
directory of each process. A template has the same depth as the document created from it
(`templates/registers/ai-system/ai-system.md`,
`registers/ai-systems/AIS-0001-support-chat/AIS-0001-support-chat.md`), so relative links are valid in
both. Templates are not AIMS documents: `templates/` is in `EXCLUDED_DIRS` of the report
runner (topic 12). Instructions in a template are HTML comments, which the script removes in the
new document.

**One directory per AI system (TASK-0067, user decisions, 2026-12-29):** the AI system is the leading
entity in the structure of its register, so that everything that belongs to it is found in one place:

```
registers/ai-systems/
  AIS-0001-support-chat/
    AIS-0001-support-chat.md      the entry with the general information
    impact-assessments/           one subdirectory per kind of record (topic 3)
```

- Only records that belong to exactly one AI system are in its directory. Risks, exceptions, objectives and
  issues can concern several AI systems or the AIMS itself; they stay in their own directories and refer
  to the AI systems by ID.
- A subdirectory is created with its first record; there are no further levels below it.
- The directory has the name of the entry. `scripts/registers.py check` reports other names, directories
  without an entry, and entries directly in `registers/ai-systems/`, with the expected path. An AIMS created
  before moves its files once by hand; until then, the scripts still find the entries in the old place,
  so that no ID is assigned twice.
- *Discussed:* a flat directory with one file per AI system, as before; dropped, because the records of an
  AI system would be spread over several directories. `README.md` as the name of the entry, which Git
  servers show automatically; dropped, because it would be an exception from the names of all entries.

## 3. Document format and conventions

**Decision:** all documents of the AIMS follow these conventions:

- Markdown with relative links between documents; Mermaid diagrams in fenced `mermaid` blocks
  (confirmed by the user in TASK-0014, 2026-12-28; alternatives below). Their syntax is
  checked automatically (QA-16 in `aims-development/doc/qameasures.md`).
- Every document starts with a YAML front matter, restricted to a simple subset: only flat
  `key: value` pairs and lists in the form `[a, b]`, so that scripts can read it with Python
  without additional libraries. Example:

  ```markdown
  ---
  id: RISK-0007
  type: risk
  title: Bias in applicant scoring
  iso: [6.1.2, A.5.2]
  owner: Risk owner
  status: active
  approval: yes
  approvers: [Risk owner]
  reviewed: 2026-11-25
  next_review: 2027-02-25
  ---
  ```

- Every document has a stable `id` with a prefix per document type (e.g. `POL-`, `PROC-`,
  `RISK-`, `AIS-`, `REC-`; `MAP-` for the requirements map of topic 6; `REP-` for generated
  reports, topic 12).
- **Meta information** of every document of the AIMS is kept in its front matter
  with these keys (defined by the policy "Control of documented information",
  `policy/control-of-documented-information.md`):

  | Key           | Content                                                               |
  |---------------|-----------------------------------------------------------------------|
  | `id`          | stable identifier with a prefix per document type                     |
  | `type`        | document type, e.g. `policy`, `process`, `record`                     |
  | `title`       | title of the document                                                 |
  | `iso`         | implemented ISO/IEC 42001 chapters and Annex A controls (may be `[]`) |
  | `owner`       | role of the role catalog responsible for the content and its review   |
  | `status`      | `draft`, `active` or `withdrawn`                                      |
  | `approval`    | `yes` if the document and its changes need an approval, else `no`     |
  | `approvers`   | list of roles of the role catalog allowed to approve; required and non-empty if `approval: yes`, empty or absent if `approval: no` |
  | `reviewed`    | date of the last review (`YYYY-MM-DD`), empty if never reviewed       |
  | `next_review` | date of the next review (`YYYY-MM-DD`), empty if the first one is due |

  Author and date of each change are not stored: Git records them. Scripts can create reports
  from these keys (e.g. documents whose review is due).
- **Role catalog** (user decisions): `policy/roles.md` defines every role of the AIMS in a table
  with the columns role name, description and current role holders (placeholders in the
  template, topic 1). `owner` and `approvers` contain only role names of the catalog, and a new
  role is added to the catalog before a document uses it. Role names contain only letters,
  digits, spaces and hyphens. Every row starts with an HTML anchor `<a id="..."></a>` whose id
  is the role name in lower case with spaces replaced by hyphens (`AI Officer` -> `ai-officer`),
  because Markdown creates link targets only for headings. Roles named in the text of a document
  are linked to their row (e.g. `policy/roles.md#ai-officer`); the front matter keeps plain role
  names. The template contains the AI Officer (AIO), top management and the roles the
  organization itself can have for an AI system (AI provider, AI producer, AI customer, AI
  partner; ISO/IEC 42001, chapter 4.1). Both kinds are rows of the same table (user decision,
  2026-12-25, TASK-0019): there is only one role system, and role names are unique. Discussed: a
  second table for the roles of the organization; dropped, because it would only add special
  rules. The role name "AI Officer" is fixed (user decision, 2026-12-25, TASK-0023), because
  renaming it should happen very rarely; scripts and tests may rely on it. Its role holder can
  be another role of the organization, e.g. Head of Quality. Functions are preferred to names of
  persons as role holders, because names are personal data and hard to remove from the Git
  history. The roles of the organization for an AI system have no role holders.
- **Context of the organization** (TASK-0019): `policy/context-of-the-organization.md`
  contains the issues, the interested parties and the scope (chapter 4). It does not list the
  AI systems: the list is a report generated from the register of AI systems (user decision,
  2026-12-25; TASK-0025), `reports/ai-systems.md`.
- **The front matter is the only place of the meta information** (user decision): it is not
  substituted into the text (e.g. by Git filters) and not repeated in a generated header of
  the body, so it is visible in the document itself and versioned with it.
- **Changes and approvals** (user decisions): documents that need approval
  (`approval: yes`) are approved by the approval of a pull request on the organization's Git
  server by a person in one of the roles in `approvers`; new documents, changes of their
  meaning and reviews without a change of content are made by pull request. Minor changes
  that do not change the meaning (e.g. typos, wording, formatting, broken links) of any
  document, and every change of a document with `approval: no` (including its reviews), are
  committed directly to the main branch; the roles with write access may push to it, and the
  author is responsible for judging a change as minor. Without a Git server (topic 1), a change
  that needs approval is made in a branch and merged with `git merge --no-ff` after the approval;
  the merge commit names the approver, their role and the date (user decision, 2026-12-25,
  TASK-0039). The name stays in the Git history permanently, which is accepted, because an
  audit must be able to see who approved a document; a Git server records the same. Discussed:
  naming only the role (weaker evidence).
- **Reviews and first approval** (TASK-0034, user decisions, 2026-12-26): the skill
  `review-aims-documents` guides through the first approval after the setup, the regular reviews and the
  reviews of register entries. Discussed: a development task created at the end of the setup; it
  would be used only once.
  - *Script:* `scripts/review.py` lists the documents due and records reviews (`status`, `reviewed`,
    `next_review`). It calculates the next review, because a script does this more reliably than an
    AI. The interval is therefore a number of months in the key `review_interval_months` in the
    front matter of the policy "Control of documented information", the only place that contains it.
  - *One pull request* for all documents, even if the approvers differ: several would conflict in
    `reports/reviews.md`. It is merged when every document has its approval.
  - *Approver who created the pull request:* approves by a comment, because e.g. GitHub does not let
    people approve their own pull requests.
  - *Change of the approvers* (TASK-0056, user decisions, 2026-12-28): if a change also changes
    `approvers`, or `approval` from `yes` to `no`, the roles listed on the main branch before the
    change approve it, also for a draft. Otherwise, a change could choose its own approvers or
    remove the approval without one.
  - *Refused approval* (TASK-0061, user decision, 2026-12-28): the document is corrected in its branch
    and submitted again, or the change is dropped; until an approval, the version on the main branch
    stays valid. Discussed: saying nothing about it in the policy; people who do not use the skill
    would not learn what to do.
  - *Diagram* (TASK-0061): section 5 of the policy shows the review and the approval as a Mermaid
    flowchart. It contains no rules of its own, leaves out special cases (e.g. minor changes and the
    end of exceptions) and uses only words that are correct with and without a Git server, so it
    needs no passage in `setup/no-git-server.md`. A change of these rules also changes the diagram.
  - *Entries of the register of AI systems* need no approval; the first review by the AI system
    owner sets them to `active`.
- Registers keep one file per entry; overview tables are generated by scripts.
  `scripts/registers.py` creates an entry from its template with the next free ID and checks all
  entries (unique IDs that match the file names, required keys, valid values); its list
  `REGISTERS` describes the registers, so that later ones, e.g. the risks, use the same script.
  A unit test that stays in every AIMS runs the check.
- **File names of the entries** (TASK-0063): `<ID>-<short name>.md`, e.g. `AIS-0001-support-chat.md`,
  so that people recognize an entry in a file list, a commit or a pull request.
  - *Short name:* `scripts/file_names.py` forms it from the title, for the entries and the issues:
    lower case, at most 40 characters, umlauts and accents stay readable (`pruefung-der-groesse`). If
    nothing is left of a title, the name is only the ID.
  - *The ID stays the identifier.* The file keeps its name when the title changes, so links stay valid.
    The check only reports a missing short name.
  - *Duplicate IDs* (user decision, 2026-12-28): two branches can create the same ID, and Git merges both
    files without a conflict, because their names differ. The skill `review-aims-documents` therefore runs the
    check after every merge; the entry merged last gets the next free ID. Discussed: the check in the
    pre-commit hook; it does not help, because merges on the Git server do not run the hook.
- **Register of AI systems** (TASK-0025, user decisions, 2026-12-25): `registers/ai-systems/`,
  prefix `AIS-`. The template describes all keys and sections.
  - *Keys:* `title`, `purpose`, `organization_roles`, `life_cycle_state` and `responsible` are
    required; the overview shows them. Everything in the body may stay "Not known yet", because an
    incomplete entry is better than none. Later tasks add details, e.g. on data and suppliers.
  - *Approval:* `approval: no`, because an entry only records facts. Whether an AI system may be
    used is decided in a process of its own (TASK-0046).
  - *Responsible:* everybody in the organization can be responsible for an AI system. The owner
    of every entry is therefore the role "AI system owner" of the role catalog, which describes the
    duties once, and `responsible` names its holder, preferably a function. Discussed: only roles
    of the catalog as owner; dropped, because the catalog would need a role for every function
    with an AI system.
  - *Life cycle:* four states, `planned`, `development`, `operation` and `retired`, mapped in the
    template to the eight stages of ISO/IEC 22989:2022, clause 6.2. Reason (user): start with a
    simple approach and check whether it holds (TASK-0046). Discussed: the eight stages as
    values; familiar to auditors, but harder to choose from, and an AI system can be in several
    of them at once. The key is called `life_cycle_state` (user), so that it is not confused
    with `status`, the status of the document.
- **Register of exceptions** (TASK-0060, user decisions, 2026-12-28): `registers/exceptions/`, prefix
  `EXC-`, for exceptions from the AI policy and from all other rules of the AIMS, but not from legal
  requirements. The template describes all keys and sections. Discussed: the issue tracker; it does not
  fit, because an issue is work that is finished at some point, while an exception is a decision that is
  valid for a certain time and must be visible years later.
  - *Approval:* `approval: yes`. The AI Officer approves an exception; one that the AI Officer needs is
    approved by top management, so that nobody approves their own exception. It is created in the
    branch of its approval, so a refused one never gets into the main branch.
  - *End:* it is noticed as a due review: `scripts/review.py done` sets `next_review` to the earlier one
    of the key `end` and the date calculated from the review interval. An exception that is longer than
    the review interval is thus also reviewed in this interval. After its end, an exception no longer
    applies, and it is set to `withdrawn` without a new approval.
  - *Skill:* `add-exception` creates the entry; `review-aims-documents` leads through the approval, the
    extension and the end.
  - *Script:* `scripts/registers.py` knows dates, optional keys, references to the entries of another
    register, a limited number of values and entries with a period, for the later registers, too.
- **Register of AI objectives** (TASK-0043, user decisions, 2026-12-28): `registers/objectives/`, prefix
  `OBJ-`. The template describes all keys and sections. An objective serves a goal or a principle of the
  AI policy and concerns the development of AI systems, their use, or the AIMS itself.
  - *Approval:* top management approves an objective, every change of its target or due date, and
    dropping it. Recording an evaluation needs no approval, because it does not change what was approved.
  - *Progress:* the key `progress` with the values `open`, `achieved`, `not achieved` and `dropped`, and
    a table of the evaluations in every entry.
  - *Evaluation:* as part of the management review (TASK-0051), or more often; until the management
    review exists, the regular review of the entries is the evaluation. The next review is at the latest
    the due date. The due date has the key `due` and not `end` as in an exception, because an objective
    is often evaluated only after it; from then on, the review interval applies.
  - *End:* an objective that is achieved, not achieved or dropped is set to `withdrawn` and stays in the
    register as evidence.
  - *Responsibility:* the AI Officer is the owner of all entries and informs the people concerned as for
    the AI policy; the key `responsible` names the function that works on the objective.
  - *Skill:* `add-objective` helps to word a measurable objective and contains examples in a file of its
    own, which is read only when needed; `review-aims-documents` guides through the evaluation.
- **Risk management** (TASK-0041, user decisions, 2026-12-25 and 2026-12-28): the process
  `processes/ai-risk-management/ai-risk-management.md` contains the criteria and the steps in one
  document, approved by top management; `registers/risks/`, prefix `RISK-`, contains the risks of the AI
  systems and of the AIMS itself. The opportunities have a task of their own (TASK-0066), because risk
  classes do not apply to them.
  - *Criteria:* probability and damage from 1 to 3; the highest damage for the organization, individuals or
    society counts. The product gives the class: low (1, 2), medium (3, 4) or high (6, 9), so severe damage
    is never low. The classes are evaluated every 12, 6 or 3 months; a shorter review interval of the
    policy applies instead.
  - *Handling:* `mitigate`, `avoid`, `transfer` or `accept`.
  - *Risk owner:* every risk has one, who is responsible and approves the classification, the handling and
    the remaining risk. It is a role of the catalog, as the AI system owner, and the key `responsible` names
    its holder. Accepting a high risk also needs the approval of top management: here, both roles in
    `approvers` must approve. Discussed: approval by the AI Officer for low and medium risks; dropped,
    because the risk owner is responsible.
  - *Approval:* for a new risk and a change of the class or the handling; an evaluation without such a
    change needs none.
  - *Derived values:* `scripts/risk_criteria.py` derives the class and the approving roles, and
    `registers.py check` finds values changed by hand. `scripts/risks.py evaluate` records an evaluation in
    the table of the entry and says whether an approval is needed; `review.py done` refuses risks, so that
    no evaluation is recorded without its result. The intervals are keys in the front matter of the process,
    and a test compares its tables with the script.
  - *Mitigation activities* are issues with an optional due date (key `due`), because people carry them out
    and there should be only one place for such work. Discussed: a register of its own, or a part of the
    risk; an activity can serve several risks.
  - *Skill:* one skill, `manage-risks`, creates and evaluates risks, because `review-aims-documents` is already
    long. The typical sources of risks are in a file of their own, which is read only when needed.
- **Impact assessment** (TASK-0044, user decisions, 2026-12-29): the process
  `processes/ai-impact-assessment/ai-impact-assessment.md`; the assessments, prefix `IMP-`, are in
  `impact-assessments/` in the directory of their AI system (topic 2).
  - *One file per assessment:* the status shows which one is valid; earlier ones are withdrawn and stay
    readable. A new file is needed if the rating or the result changes, or if a negative consequence with
    2 or 3 is added. Otherwise, a row in the table of the valid one is enough, without an approval.
  - *Depth:* short questions for every AI system; the full assessment only if one answer is "yes".
  - *Rating:* the damage from 1 to 3 of the risk management. A consequence with 2 or 3 leads to a risk, so
    that measures are handled in one place. Discussed: ratings and measures of its own; dropped.
  - *Result:* `acceptable`, `acceptable with measures` or `not acceptable`. If an AI system in use is not
    acceptable, the skill creates an issue; the check reports no error, because stopping can take time.
  - *When:* before the use, before important changes and at least every 12 months (key `assessment_months` of
    the process), or earlier with a shorter review interval of the policy.
  - *Approval:* by the AI Officer, or by top management if the AI Officer owns the AI system, so that nobody
    approves their own assessment.
  - *Retirement and retention:* the assessment is withdrawn with the retirement of the AI system; then the
    general retention period of the policy starts.
  - *Derived values:* `scripts/impact_criteria.py` reads the rating and the risks from the table of the
    negative consequences, so that they are entered only once. `scripts/impacts.py evaluate` refuses an
    incomplete assessment and changes that need a new one. It counts the consequences with 2 or 3, so it
    does not notice if one replaces another; the skill checks this.
  - *Check:* `registers.py check` compares the assessments with the AI systems and the risks.
  - *Skill:* one skill, `assess-impacts`.
- **Issue tracker** (TASK-0058, user decision, 2026-12-28): a very simple issue tracker for the
  operation of the AIMS in `issues/`, very similar to the AI tasks, but separated from them in its own
  directory with its own script, because the AI tasks change the AIMS and do not belong to it.
  - *Format:* one file `ISSUE-<NNNN>-<slug>.md` per issue with the same states as an AI task and a
    History. The meta information is in the front matter, so that the AIMS scripts can read it. The
    key is `state`, because `status` is the status of a document.
  - *Script:* `scripts/issues.py` with the commands of `aims-development/scripts/tasks.sh` (`list`,
    `new`, `status`, `check`), in Python as all AIMS scripts (topic 5). It has no lock against
    simultaneous calls of `new`: two branches can create the same ID anyway, and `check`, which a unit
    test runs in every AIMS, finds it.
  - *Not a document:* an issue is a work item without review and approval; `issues/` is in
    `EXCLUDED_DIRS` (topic 12). The policy "Control of documented information" states the exception.
  - No skill and no report for now, to keep it simple. Mitigation activities are issues
    (TASK-0041); TASK-0049 decides this for corrective actions.
- ISO/IEC 42001 is referenced only by chapter or control number (e.g. `6.1.2`, `A.5.2`), never
  by its text (see `aims-development/doc/context.md`).

**Alternatives discussed:**

- *Header table as in the task files of this project:* proven and parseable with Bash, but not
  recognized as metadata by export tools and more fragile to edit.
- *No metadata, conventions only:* minimal, but scripts can hardly check the consistency.
- *Other formats for diagrams* (TASK-0014):
  - *PlantUML:* many diagram types, but GitHub does not show it in Markdown files, a self-managed
    GitLab only after an administrator has enabled it, and it needs Java. GPL license.
  - *D2 or Graphviz:* good automatic layout, but GitHub does not show them in Markdown files, so every
    change needs an additional tool that creates an image.
  - *Images (SVG):* shown almost everywhere, also offline and in most exports, but hard to edit by hand
    and by the AI, and changes are hard to review in Git.

**Rationale:** front matter: *proposed by the AI, accepted by the user*. It is rendered by
GitHub and GitLab, usable by export tools, and checkable by scripts without additional
libraries. One file per register entry (user): smaller files save context and tokens. Mermaid:
*proposed by the AI, accepted by the user*. GitHub and GitLab show it without an additional tool, it is
text that the AI can edit and Git can compare, and it has a permissive license (MIT). Accepted
disadvantages: little control over the layout, and programs without Mermaid show only the source text.

## 4. AI skills: format and compatibility

**Decision:** the AIMS skills use the open Agent Skills format, as in this project: one
directory per skill, `skills/<name>/SKILL.md` with `name` and `description` in the front
matter. `AGENTS.md` is the entry point and lists the skills, so assistants without native
skill support read the `SKILL.md` directly; `CLAUDE.md` imports `AGENTS.md`, and
`.claude/skills` links to `skills/`. Skills are short and imperative, cover one process each,
and call scripts for every step that changes the AIMS instead of editing the files freely.

**Alternatives discussed:**

- *One source translated into the native formats of each assistant* (Claude skills, Cursor
  rules, Copilot instructions, …): native integration everywhere, but a generator per
  assistant whose formats change often.
- *Plain Markdown procedures without a skill format:* maximally universal, but no automatic
  triggering or slash commands, and the AI must look up the right procedure itself.

**Rationale (user):** the format is proven and works with all assistants.

**Setup skill and two audiences (TASK-0029, user decisions):** the setup skill in
`setup/skills/` is not registered in `.claude/skills`; `AGENTS.md` refers to it in the states
`initialized` and `in-setup` (topic 1). The state check (topic 1) checks the format of
`setup/skills/*/SKILL.md` and this reference (TASK-0032; first planned in QA-5). `AGENTS.md`
lists the skills for operating the AIMS and the skills for changing it in two separate tables.

**Rules in one place (user decisions, 2026-12-29):** rules that apply to all work, e.g. on commits, parallel
sessions and confidential information, are only in `AGENTS.md`; the skills do not repeat them. Parts of a
skill that are needed only in some cases are in files of their own in its directory, which `SKILL.md` names
(e.g. `skills/review-aims-documents/exceptions.md`), so that they are read only then.

**Names of the two review skills (TASK-0070, user decision, 2026-12-29):** `review-development-docs` (before:
`review-documentation`) reviews the technical documentation, `review-aims-documents` (before:
`review-documents`) the documents of the AIMS. The old names were easy to confuse; completed tasks still
contain them. Discussed: `review-ai-development-documentation`, which can be misread as the development of AI
systems; `review-ai-ms-documents`, which does not use the term "AIMS".

## 5. Scripts for consistent access to the AIMS

**Decision:** all scripts of the AIMS and of its setup (e.g. the initialization script, changes
to the AIMS, consistency checks, generated overviews) are written in **Python 3, minimum version
3.12, using the standard library only**. They run on macOS, Linux and Windows.

*Change (2026-11-25, after TASK-0006):* the minimum version was first decided as 3.10. Because
Python 3.10 reached its end of life in October 2026, the user changed it to 3.12, which
receives security updates until October 2028 and is the Python of Ubuntu 24.04 LTS.

**Alternatives discussed:**

- *Python 3.9 or 3.10 as minimum version:* 3.9 runs with the Python of the Xcode Command Line
  Tools without an additional installation on macOS, but neither version receives security
  updates any more.
- *Python 3.11 as minimum version:* the oldest supported version, but its support ends in
  October 2027.
- *Python 3.15 (the newest version) as minimum version:* the newest features, but excludes
  e.g. Ubuntu 24.04 LTS (3.12) and Debian 13 (3.13) without an additional installation.
- *Bash 3.2 with awk and sed:* preinstalled on macOS, but parsing front matter and links is
  error-prone, Windows needs Git Bash or WSL, and larger scripts are hard to maintain and test.
- *Node.js (JavaScript or TypeScript):* rich ecosystem, but an additional runtime and npm
  dependencies that need license checks and updates.

**Rationale (user):** minimal tools and robust. Minimum version 3.12: still supported and
widely available, e.g. on Ubuntu 24.04 LTS.

**Shared front matter reader (TASK-0024, user decision):** the reader of the front matter subset
of topic 3 exists only once, as the AIMS script `scripts/frontmatter.py`. The AIMS scripts
import it directly (Python puts the directory of the running script on the module search path);
the tests import it as `frontmatter`, because `aims-development/tests/__init__.py` puts
`scripts/` on the module search path (TASK-0030; before, the package of the earlier generator
did this for `aims-template/scripts/`). Ruff treats `scripts/` as a source directory (`src` in
`ruff.toml`), so these imports count as own modules. The stdlib-only check (QA-13) allows only
the AIMS scripts and the test helpers besides the standard library.

*Alternatives discussed:* the generator copies its reader into the AIMS during the
generation (one source, but the AIMS script cannot be tested in the template as it runs in
the AIMS); a separate reader in the AIMS (two implementations to keep in sync).

## 6. Conformity tracking

**Decision:** the AIMS contains one requirements map, `iso42001-map.md` at its top
level (user decision, replacing the per-requirement conformity files decided before). It
mainly consists of three tables, one for the requirements of ISO/IEC 42001 chapters 4 to 10,
one for the Annex A controls and one for additional controls of the organization, with one row per requirement or control and exactly three
columns:

- **Requirement:** the chapter or control number with a short topic in our own words (no text
  of the standard).
- **Status:** `open`, `partial`, `implemented` or `verified`.
- **Implementation:** relative links to the parts of the AIMS that implement the requirement
  (documents, processes, registers, skills, scripts); these links are the evidence.

The map only maps requirements to their implementation; conformance questions are not kept. It
is updated with every change of the AIMS: the skill `add-task` adds this as an acceptance
criterion to every task that changes the AIMS content, and
`aims-development/doc/aiTaskDefinitionOfDone.md` requires it. A script (later task) calculates
the conformity level per chapter and in total from the status column and checks the consistency:
every requirement marked `implemented` or `verified` has an implementation, and every link
exists. The history of the conformity level is provided by Git.

**Statement of applicability (TASK-0045, user decisions, 2026-12-29):**

- *Form:* `policy/statement-of-applicability.md` contains only the decision and the reason for every control, the
  map only the status and the implementation. The report `reports/statement-of-applicability.md` shows both with
  the risks that name the control. This replaces the note in the map for controls that do not apply.
  Discussed: two more columns in the map; dropped, because the map changes with almost every change of the
  AIMS, and each change would mix with decisions that need approval.
- *Decision:* `included` or `excluded`, always with a reason; `undecided` only in a draft. In the template, all
  38 controls are undecided, because it makes no decisions for an organization.
- *Additional controls* have the IDs `ORG.<number>` and are in both files; risks can name them.
- *Approval:* top management, because it decides which controls the organization does without. The plan for the
  risk treatment and the remaining risks are approved risk by risk (TASK-0041).
- *Time:* after the impact assessments and the risks, because the reasons depend on them. The first approval
  leaves the statement out.
- *Checks:* `scripts/controls.py check` compares the statement with the map: missing, repeated and unknown
  controls, different topics, and missing reasons. It contains the numbers of the 38 controls. `scripts/registers.py
  check` reports risks that name an unknown or an excluded control, except for withdrawn risks, and
  `scripts/review.py done` refuses an incomplete statement.
- *Skill:* `select-controls` goes through the nine groups of Annex A.

**Alternatives discussed:**

- *One file per requirement and control in `conformity/`* (decided first, e.g.
  `CONF-6.1.2.md`, with `applicable`, `status`, `evidence` and conformance questions in each
  file): one file per entry and room for conformance questions, but about 65 files that must
  be read together to get an overview, and no direct navigation from a requirement to its
  implementation.
- *Derived from the documents only:* the level is calculated from the `iso` references of the
  documents. No extra file, but coverage is not conformity, and there is no place for the
  status or for non-applicable controls.

**Rationale (user):** one map with links shows at a glance which part of the AIMS implements
which requirement and lets the organization and its auditors navigate there directly; this
outweighs the size of one file and its possible merge conflicts. It is auditable and
explainable.

## 7. Integration of the organization's systems

**Decision:** the AIMS contains a systems register `registers/systems/` with one file
per system of the organization (e.g. `SYS-0003-git-server.md`). Its front matter holds `name`, `type`
(e.g. ticket system, document management, HR system), `url`, `owner`, `access` (`link` or
`mcp`) and, if applicable, the name of the MCP server. Documents reference systems by their ID,
not by their URL; a script checks that every referenced ID exists.

The AIMS does not ship MCP servers. The register records which MCP server the organization has
configured in its AI assistant; skills may use it, but every process must also work without
MCP.

**Alternatives discussed:**

- *URLs directly in the documents:* simplest, but duplicated URLs break unnoticed when a
  system moves, and there is no overview of the connected systems.
- *MCP-first:* the AIMS configures MCP servers for each assistant, and skills rely on them.
  Highest automation, but tied to the configuration of each assistant, requires handling of
  credentials, and processes fail without MCP.

**Rationale (user):** it is maintainable and works without MCP.

## 8. Export and rendering on the Git server

**Decision:** the AIMS is viewed through the rendering of the organization's Git
server. The Git server must render Markdown with front matter, relative links and Mermaid
diagrams (e.g. GitHub or GitLab). Without a Git server (TASK-0039), it is read with any program
that shows Markdown.

**Export (TASK-0008, user decisions, 2026-12-29):** `scripts/export.py` exports single documents or the
whole AIMS for people without access to the repository, e.g. an auditor or an approver.

- **Format:** one HTML file that contains everything, including the diagrams, and can be read offline in
  every browser. A PDF is made with the print function of the browser. The file is a copy for information
  only; it names the commit it was made from. Exports are not versioned (`export/` is in `.gitignore`).
- **Tools:** Pandoc converts the Markdown and mermaidx draws the diagrams. Pandoc is an optional tool,
  needed only by those who export; its GPL license is acceptable, because it is only used and not
  distributed. The checks do not need it.
- **Withdrawn documents** are part of the export of the whole AIMS only with the switch `--withdrawn`. A
  withdrawn document that is named is always exported.
- **Implementation:** Pandoc converts every document separately; the script then changes the HTML: it
  makes the IDs unique, adapts the links between the documents, turns links to files that are not
  exported into text, and embeds diagrams and pictures as images. An SVG diagram written directly into
  the page is displayed wrongly. The script keeps only known harmless attributes, so that the file loads
  nothing from the internet, and does not use Pandoc's option `--embed-resources`, because it loads
  pictures from the internet.

**Alternatives discussed:**

- *HTML and PDF by script, or only PDF:* no step by hand, but needs a further tool, e.g. a LaTeX engine,
  WeasyPrint or an installed Chrome.
- *An own Markdown converter in Python:* no further tool, but it has to be written and maintained and
  supports only a part of Markdown.
- *Static website generator (e.g. MkDocs):* a searchable website of the AIMS, but many files instead of
  one, Python packages outside the standard library (contradicts topic 5), and still no PDF.
- *No export:* the AIMS refers to exports for people without access to the repository.

**Rationale (user):** minimal tools. In TASK-0005, the decision on the export was postponed; the user
made it in TASK-0008.

## 9. Distribution and operation

**Decision (TASK-0029, user decisions; replaces the distribution of the generator):**
aica-ai-ms is distributed as a project template, the same way as the original template for
software development.

- **Distribution:** aica-ai-ms is a public GitHub repository. An organization clones it
  (`git clone`); the clone is in the state `template-development` (topic 1), the committed
  state of the template, which is the right state for the developers of aica-ai-ms who make
  the commits.
- **Initialization:** right after the clone, the organization runs the initialization script
  `setup/scripts/init_aims.py` (Python, topic 5; ported from `scripts/init-project.sh` of the
  original template), or asks the AI to run it; `AGENTS.md` tells the AI to run it only when
  the user explicitly asks to create an AIMS from the template. The script has no options.
  It (steps 1 to 3 refined by user decisions, 2026-12-24)
  1. refuses to run unless the state is `template-development`, the working tree has no
     uncommitted changes, and a Git name and email are set outside the configuration of the
     repository; otherwise the initial commit would fail after the history is deleted;
  2. asks for one explicit confirmation, which shows the number of commits to be deleted; it
     reads the answer from standard input, so that users, tests and the AI can give it, and
     aborts without changes on every answer but `yes`;
  3. removes the template-only files or replaces them by their starter versions (topic 1),
     and rewrites `README.md` and the section "About this project" of `AGENTS.md`;
  4. sets the state to `initialized`;
  5. deletes the complete Git history and all remotes (the link to the origin), creates a
     new repository, activates the Git hooks (topic 12) and makes one initial commit;
     its message names the commit of the template the AIMS was created from (hash and date),
     because this information is lost with the history;
  6. prints the next steps: add the remote of the organization's Git server, if there is one
     (`git remote add origin <URL>`) and start the setup with the AI.

  Afterwards, `aims-development/scripts/check.sh` passes in the new repository.
- **Set-up:** the setup skill works through the setup tasks in `setup/` and tailors the AIMS
  in place (topic 1), until the final setup task sets the state `operational`.
- **Operation:** people work in the AIMS repository with their AI assistant. Every change is a
  commit; changes that need approval are reviewed through merge or pull requests on the
  organization's Git server (topic 3); access control and history are provided by the Git server
  (see `aims-development/doc/context.md`). An AIMS without a Git server is possible, too (topics
  1 and 3).
- **Updates:** an AIMS is not updated automatically. A specific AIMS skill looks at the
  central AIMS template for improvements that may be ported to the AIMS (TASK-0033, which
  decides the details). The initial commit names the template version the AIMS was created from.
- **Releases** are Git tags with version numbers (e.g. `v1.2.0`).

**Alternatives discussed:**

- *Generator application (decided first):* organizations clone the generator, do not commit
  to it and update it with `git pull`; the generator creates the input repository and the
  AIMS repository next to it (TASK-0026, default names `<slug>-aims-input` and
  `<slug>-aims`). Replaced together with the generator (topic 1).
- *Committed state `initialized`*, with the developers of aica-ai-ms setting
  `template-development` in the git-ignored `local-settings.md`: a clone is ready without a
  script, but the committed state would be wrong for the developers who make the commits.
- *Release tags that carry the state `initialized`:* organizations would have to clone a tag, and
  every release needs an extra step.
- *Options of `init-project.sh`* `--keep-git` ("Use this template" on GitHub) and
  `--keep-history` (keep the history, rename `origin` to `upstream`): dropped; after a clone,
  the history and the link to the origin are always wiped.
- *Initialization as the first setup task* (as TASK-0001 of the original template): the
  script runs before the setup tasks instead, so that the state in the repository is right
  for the template developers and the clone starts with a clean initial commit.
- *Release packages (zip archive or Python package):* no Git knowledge needed, but a build
  and publishing step.

**Rationale (user):** the distribution should be the same as for the original template: after
a clone, the complete Git history and the link to the origin are wiped. The committed state
must be right for the template developers, who make most commits.

## 10. Build tool, test framework and static quality check

These tools are needed for the development of aica-ai-ms and to run the checks in an AIMS, but not to
read or use the AIMS documents.

**Decision:**

- **Build tool:** none. The scripts are Python with the standard library only (topic 5), so
  nothing is compiled or packaged. An entry script `aims-development/scripts/check.sh` runs all
  tests and checks with a single command, besides the existing
  `aims-development/scripts/test.sh` and `aims-development/scripts/check-consistency.sh`. These
  scripts stay in every AIMS (topic 1).
- **Parallel run (TASK-0069, user decisions, 2026-12-30):** `check.sh` runs the unit tests in several
  processes with `aims-development/scripts/run_tests.py` (standard library only), at the same time as the
  other steps, because the tests that set up a copy of the template take most of the time. There are as many
  processes as processor cores, but at most 6: in a trial, 12 were slower. `--serial` runs everything one after
  another; a `check.sh` called by a test always does so. Discussed: only Bash, which would be harder to
  write and to test.
- **Test framework:** `unittest` from the Python standard library. Tests can, for example,
  initialize and set up a copy of the template in a temporary directory and check the
  result.
- **Static quality check:** Ruff (MIT license) for linting and formatting, a developer-only
  tool installed e.g. with Homebrew or `pipx`. TASK-0006 fixes its version (a stable release).
- **Syntax check of the diagrams (TASK-0014, TASK-0064, user decisions, 2026-12-28):**
  `aims-development/scripts/check_diagrams.py` draws every Mermaid diagram with mermaidx (MIT license),
  a required tool like Ruff, and reports the errors. The script is written in Python (topic 5) and calls
  mermaidx as a command, so it needs only the standard library. The alternatives and the reasons are in
  `aims-development/doc/qameasures.md`.
- **CI (TASK-0013, user decisions, 2026-12-24):** the GitHub Actions workflow
  `.github/workflows/checks.yml` runs `aims-development/scripts/check.sh` on Linux and macOS and
  the unit tests on Windows, all with Python 3.12, for every push and pull request. It has only
  read access to the repository. The workflow is an AIMS file (see "Terms") and stays in every
  AIMS, because the checks are useful there, too; an organization that does not use GitHub can
  delete it. Therefore it does not depend on template-only files or setup files. The skill
  `perform-qa-measurements` reads its result with the GitHub CLI `gh`, an optional tool. A new run
  cancels older unfinished runs of the same branch or pull request (user decision, 2026-12-25),
  because runners, especially macOS, are scarce; the price is that not every commit gets a complete
  run.
- **Python version of the CI (TASK-0059, user decision, 2026-12-28; replaces the decision of
  TASK-0013 to test each system with Python 3.12 and additionally with the latest version):** all
  systems use only Python 3.12. This is the same simple configuration everywhere and needs only one
  of the scarce macOS runners. 3.12 is the minimum version (topic 5), so the checks show whether
  something newer is used by mistake. The minimum version stays 3.12: a newer one offers nothing that
  the scripts need, but Ubuntu 24.04 LTS and Debian 13 come with older versions than 3.14. Accepted
  disadvantage: problems that occur only with a newer Python are no longer found by the CI, only by
  developers who use a newer version on their computer.
- **Checks on other Git servers (TASK-0057, user decision, 2026-12-28):** the template contains no
  pipeline for GitLab or another Git server, because it would have to be maintained and tested on a
  server that the template does not use. Instead, the setup task for documented information offers
  to create an AI task (`setup/automatic-checks-task.md`), with which the organization sets up its own pipeline when the
  AIMS is operational and tests it on its own server. The setup does not delete the GitHub workflow;
  the AI task asks about it. Discussed: a GitLab pipeline in every AIMS.
- **Line endings (TASK-0013, user decision):** `.gitattributes`, also an AIMS file, forces LF
  for all text files, because Bash scripts and Git hooks do not run with the CRLF line
  endings Git for Windows usually checks out.

**Alternatives discussed:**

- *pytest and Ruff:* more compact tests and better error output, but pytest is a package
  outside the standard library and needs a virtual environment and `pip`.
- *Standard library only (`unittest` and `python3 -m py_compile`), no linter:* zero additional
  tools, but `py_compile` only finds syntax errors, so the static check is weak.
- *Reading the CI result with the GitHub web API:* no additional tool, but private
  repositories need an access token. *Checking it manually:* no automatic result.
- *The latest Python in the CI on Linux and Windows only:* saves a macOS runner, too, but the
  systems have different configurations. *Python 3.14 as minimum version and in the CI:* no benefit
  now, but an additional installation for users of Ubuntu 24.04 LTS and Debian 13.
- *LF line endings only in the CI:* the problem would remain for users on Windows.

**Rationale (user):** minimal tools, fast, and a dedicated linter tool.

## 11. External source of the ISO/IEC 42001 text

**Decision (TASK-0015):** the text of ISO/IEC 42001 must not be part of aica-ai-ms or of an
AIMS (see `aims-development/doc/context.md`), but a licensed copy outside the repositories (e.g.
converted to Markdown) can be configured as a reference, so that the AI consults the actual
text where necessary. The reference (`iso_source`) is a local path or a URL.

- **This project (main use):** each developer configures the reference in the file
  `local-settings.md` in the root of the repository, with the front matter key `iso_source`.
  The file is listed in `.gitignore`, so no personal path is committed. `AGENTS.md` tells the
  AI when and how to consult the source.
- **AIMS:** the reference is optional. It is stored as `iso_source` in the front matter of
  `AGENTS.md`, which is committed and shared by all users of the AIMS; a setup task asks for
  it (TASK-0032). A local path must exist and is stored as an absolute path. The instructions
  for the AI are one section of `AGENTS.md`; it covers both ways, the front matter key and
  `local-settings.md` (TASK-0030, user decision). It stays in every AIMS: without a common
  source, only the key is left out (TASK-0032, user decision). Earlier, the generator stored
  the key from its option `--iso-source` and removed the block without it.
- In both cases, everything works without a source, and the AI never copies its text into a
  repository; it references the standard by chapter or control number and writes derived
  texts in its own words.

**Alternatives discussed:**

- *Environment variable for this project:* nothing in the repository, but the AI must run a
  shell command to read it, and assistants in an IDE may not see the variable.
- *Key in the organization's `organization.md` instead of a command line option:* reproducible
  generation, but the value is committed to the input repository.
- *Git-ignored local file in the AIMS:* fits a per-user licensed copy, but only the
  user who generated the AIMS would have the reference.
- *Local directory only:* simplest and always checkable by the generator, but excludes a
  source on a web server.

**Rationale (user):** a git-ignored local file can be read by every assistant without a
shell; a command line option keeps the value out of the input repository; in the AIMS, the
reference is shared by all users, and a path or a URL allows sources on a shared drive or a
web server.

## 12. Generated reports

**Decision (TASK-0024, user decisions):** the AIMS contains reports generated from
the front matter of its documents in `reports/`, e.g. `reports/reviews.md` (all documents that
need a review, sorted by `next_review`, withdrawn documents left out) and
`reports/ai-systems.md` (overview of the register of AI systems, TASK-0025).
`reports/exceptions.md` (TASK-0060) also contains the withdrawn exceptions, because an auditor must be
able to see them. `reports/objectives.md` (TASK-0043) lists all AI objectives, the open ones first and
then by their due date. `reports/risks.md` (TASK-0041) lists all risks, the highest class first. It also
reads the issues, to show the open activities of every risk. `reports/impact-assessments.md` (TASK-0044) lists the AI systems
that are not retired with their valid assessment: first those that are not acceptable, then those without
one. It shows the date of the next assessment, not whether it is overdue.
`reports/statement-of-applicability.md` (TASK-0045) combines the statement, the map and the risks (topic 6). It
adapts their relative links, also those to templates, which are otherwise not part of a report.

- **Report runner:** one entry script, `scripts/reports.py`, creates all reports. It keeps a
  list of reports (`REPORTS`: output file, title, description, input files, build function; a new report
  is added there) and a list of
  excluded directories without AIMS documents (`EXCLUDED_DIRS`): `reports/`, so a report never depends on itself, the
  issues in `issues/`, the development files in `aims-development/`, the setup files in `setup/` and
  the templates in `templates/`. Every run builds all reports but writes a file only if its content
  changed; `--check` writes nothing and fails if a report is outdated.
- **Output for humans (TASK-0055):** every run prints the result of each report and a summary, and
  `--help` lists all reports and the exit codes. Both come from the list of reports, so a new report
  appears without further changes. Outdated reports and errors go to the standard error output; the
  pre-commit hook hides the rest, so a commit stays quiet.
- **Content:** a report depends only on the documents, not on the current date (no "overdue"
  marking; the reader compares the dates), so it changes only when the documents change.
  Ties are sorted by path. A report has a front matter with the meta information of topic 3
  and an `id` with the prefix `REP-`, and states that it is generated.
- **Automatic update:** a pre-commit hook, versioned in `.githooks/pre-commit` (Bash 3.2,
  finds Python 3.12 as `python3`, `python` or `py`), runs the report runner and adds the
  reports to every commit. The initialization script activates it (`core.hooksPath`) before
  the initial commit (topic 9, TASK-0031); after cloning, it is activated once with
  `git config core.hooksPath .githooks`, because Git does not clone this setting; the
  developers of the template activate it the same way.
  The runner reads the working tree, not only the
  staged files: changed documents are committed together. Merges on the Git server do not run
  the hook; a conflict in a report is resolved by running the report runner.

**Alternatives discussed:**

- *Make or another build tool (just, Task, Ninja):* tracks dependencies and rebuilds only
  what changed, but rebuilding all reports takes milliseconds, most reports depend on all
  documents (which Make handles poorly), and every organization would need an additional
  tool.
- *One script per report:* simple at first, but every report repeats reading the documents,
  and the hook and the tests must know every script.
- *CI job on the Git server:* enforced centrally, but depends on the type of the Git server,
  which the template does not know, and needs write access for the CI.
- *Rule for the AI assistant:* simplest, but not enforced.
- *Building the reports from the staged files only:* exact for partial commits, but more
  complex; partial commits of documents are rare.
- *Marking overdue reviews:* the report would change every day without a change of the
  documents.

**Rationale (user):** the hook works with every Git server; concentrating all reports in one
script keeps adding reports cheap and makes later optimizations simple.
