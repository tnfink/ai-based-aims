# Software Architecture

This document describes the software architecture of aica-ai-ms, decided by the user topic by
topic. It is based on `README.md`, the quality objectives in `doc/qualityobjectives.md` and the
context and constraints in `doc/context.md`. Every implementation must follow it.

**Existing code:** aica-ai-ms does not build on existing application code. The scripts in
`scripts/` (e.g. `scripts/tasks.sh`), the skills in `skills/` and the documents in `doc/` belong
to the development process of this project, not to the application.

## 1. Structure: generator, input data and generated AIMS

**Decision:** aica-ai-ms is split into three clearly separated parts:

- **Generator (aica-ai-ms):** this repository. Besides the development files, it contains an
  AIMS template directory (`aims-template/`) with the skeleton of an AIMS (documents, AIMS
  skills and AIMS scripts), and a setup skill backed by a script that generates an AIMS.
  Organizations update the generator with `git pull`.

  *Setup skill and script (TASK-0026, user decision):* the setup script is the generator
  itself, `python3 -m generator`, with the subcommands `init-input` (creates the input
  repository) and `generate` (generates the AIMS); the earlier single command
  `python3 -m generator --input DIR --output DIR` became `generate`. The script does every
  deterministic step, so the setup is repeatable, tested and possible without an AI. The setup
  skill `skills/setup-aims/` conducts the conversation with the user and calls the script for
  every step that changes files. It is in `skills/` of this repository, not in
  `aims-template/`, because it sets up the generator's input and is not part of the
  generated AIMS. Its section "Setup steps" is the place where the tasks that collect input
  data add their steps. *Alternatives discussed:* a separate module
  `python3 -m generator.setup` (keeps the old command line, but two entry points); a script
  in `scripts/` (mixes the user-facing setup with the development scripts).
- **Input data:** the organization's answers for the generator (e.g. its processes, tools,
  domain and the competences of its users) are stored in a separate input repository, outside
  the generator and outside the generated AIMS.

  *Named project (TASK-0027, user decision):* the input repository is a **named project**
  that contains all information the generator needs to create an AIMS, so the generation can
  be repeated at any time from the same data. Its name is the key `project` in the front
  matter of `organization.md`, next to the organization's name (`name`); the generator
  reports a missing name as an error. `init-input` requires it (`--project`), and the setup
  skill asks for it. The default directory names stay derived from the organization's name
  (topic 9). The test project "SW Vendor" (`tests/projects/sw-vendor/`) is a named project
  with fixed input data for the tests. *Alternatives discussed:* a separate `project.md`
  (clear separation of project and organization data, but one more file); an optional
  project name that defaults to the organization's name; default directory names derived
  from the project's name.
- **Generated AIMS:** a new, separate repository that the generator creates from
  `aims-template/` and the input data. It then belongs to the organization. A `git pull` of the
  generator updates only the generator (e.g. for future generations); an existing AIMS is not
  changed automatically.

**Alternatives discussed:**

- *Tailor the template in place:* the organization uses "Use this template", and a setup skill
  tailors the repository in place and removes all generator and development parts. One
  repository and one step, but every development file must be removed reliably, and it is
  hard to test.
- *Separately published AIMS template repository:* the development of aica-ai-ms publishes a
  second GitHub template repository that contains only the AIMS skeleton. Cleanest for the
  organization, but needs an extra repository and a publishing step.

**Rationale (user):** the application will be extended with a demo organization and will
become large, so a clean separation of the generator and the AIMS is preferred. The clean
separation also allows separating the generator from its input data, so the generator can
simply be updated with `git pull`.

## 2. Structure of the generated AIMS repository

**Decision:** the generated AIMS is structured by AIMS process:

```
AGENTS.md                 rules for the AI, index of the processes
policy/                   AI policy, scope, roles and responsibilities
processes/<process>/      one directory per AIMS process (e.g. ai-risk-assessment,
                          ai-impact-assessment, internal-audit, management-review,
                          incident-handling): procedure, templates, records
registers/                cross-cutting registers: AI system inventory, risks, objectives,
                          competences, external systems (URLs, MCP servers)
skills/                   AIMS skills
scripts/                  scripts for consistent access to the AIMS (e.g. the report runner
                          reports.py and the front matter reader frontmatter.py, topic 12)
reports/                  generated reports, e.g. reviews.md (topic 12); never edited by hand
.githooks/                Git hooks of the AIMS: the pre-commit hook updates the reports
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

## 3. Document format and conventions

**Decision:** all documents of the generated AIMS and of the input repository follow these
conventions:

- Markdown with relative links between documents; Mermaid diagrams in fenced `mermaid` blocks.
- Every document starts with a YAML front matter, restricted to a simple subset: only flat
  `key: value` pairs and lists in the form `[a, b]`, so that scripts can read it with Python
  without additional libraries. Example:

  ```markdown
  ---
  id: RISK-0007
  type: risk
  title: Bias in applicant scoring
  iso: [6.1.2, A.5.2]
  owner: AI Officer
  status: active
  approval: yes
  approvers: [AI Officer]
  reviewed: 2026-11-25
  next_review: 2027-11-25
  ---
  ```

- Every document has a stable `id` with a prefix per document type (e.g. `POL-`, `PROC-`,
  `RISK-`, `AIS-`, `REC-`; `MAP-` for the requirements map of topic 6; `REP-` for generated
  reports, topic 12).
- **Meta information** of every document of the generated AIMS is kept in its front matter
  with these keys (defined by the policy "Control of documented information",
  `aims-template/policy/control-of-documented-information.md`):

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
- **Role catalog** (user decisions): `aims-template/policy/roles.md` defines every role of
  the AIMS in a table with the columns role name, description and current role holders
  (empty in the template). `owner` and `approvers` contain only role names of the catalog,
  and a new role is added to the catalog before a document uses it. Role names contain only
  letters, digits, spaces and hyphens. Every row starts with an HTML anchor
  `<a id="..."></a>` whose id is the role name in lower case with spaces replaced by hyphens
  (`AI Officer` -> `ai-officer`), because Markdown creates link targets only for headings.
  Roles named in the text of a document are linked to their row (e.g.
  `policy/roles.md#ai-officer`); the front matter keeps plain role names. The template
  contains one role, the AI Officer (AIO).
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
  author is responsible for judging a change as minor.
- Registers keep one file per entry; overview tables are generated by scripts.
- ISO/IEC 42001 is referenced only by chapter or control number (e.g. `6.1.2`, `A.5.2`), never
  by its text (see `doc/context.md`).

**Alternatives discussed:**

- *Header table as in the task files of this project:* proven and parseable with Bash, but not
  recognized as metadata by export tools and more fragile to edit.
- *No metadata, conventions only:* minimal, but scripts can hardly check the consistency.

**Rationale:** front matter: *proposed by the AI, accepted by the user*. It is rendered by
GitHub and GitLab, usable by export tools, and checkable by scripts without additional
libraries. One file per register entry (user): smaller files save context and tokens.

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

## 5. Scripts for consistent access to the AIMS

**Decision:** all scripts of the generator and of the generated AIMS (generation, changes to
the AIMS, consistency checks, generated overviews) are written in **Python 3, minimum version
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

**Shared front matter reader (TASK-0024, user decision):** the reader of the front matter
subset of topic 3 exists only once, as the AIMS script `aims-template/scripts/frontmatter.py`.
The AIMS scripts import it directly; the generator and the tests import it as `frontmatter`,
because the package `generator` puts `aims-template/scripts/` on the module search path (the
directory name `aims-template` is not a valid package name). AIMS scripts must not import
`generator`, because the generated AIMS does not contain it; the stdlib-only check (QA-13)
enforces this.

*Alternatives discussed:* the generator copies its reader into the AIMS during the
generation (one source, but the AIMS script cannot be tested in the template as it runs in
the AIMS); a separate reader in the AIMS (two implementations to keep in sync).

## 6. Conformity tracking

**Decision:** the generated AIMS contains one requirements map, `iso42001-map.md` at its top
level (user decision, replacing the per-requirement conformity files decided before). It
mainly consists of two tables, one for the requirements of ISO/IEC 42001 chapters 4 to 10 and
one for the Annex A controls, with one row per requirement or control and exactly three
columns:

- **Requirement:** the chapter or control number with a short topic in our own words (no text
  of the standard).
- **Status:** `open`, `partial`, `implemented` or `verified`.
- **Implementation:** relative links to the parts of the AIMS that implement the requirement
  (documents, processes, registers, skills, scripts); these links are the evidence. There is
  no applicability column: an Annex A control that does not apply to the organization is
  marked in this cell as `Not applicable:` with the reason, which yields the Statement of
  Applicability.

The map only maps requirements to their implementation; conformance questions are not kept.
It is updated with every change of the AIMS: the skill `add-task` adds this as an acceptance
criterion to every task that changes `aims-template/`, and `doc/aiTaskDefinitionOfDone.md`
requires it. A script (later task) calculates the conformity level per chapter and in total
from the status column and checks the consistency: every requirement marked `implemented` or
`verified` has an implementation, and every link exists. The history of the conformity level
is provided by Git.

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

**Decision:** the generated AIMS contains a systems register `registers/systems/` with one file
per system of the organization (e.g. `SYS-0003.md`). Its front matter holds `name`, `type`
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

**Decision:** the generated AIMS is viewed through the rendering of the organization's Git
server. The Git server must render Markdown with front matter, relative links and Mermaid
diagrams (e.g. GitHub or GitLab). An HTML or PDF export is decided later in **TASK-0008**.

**Alternatives discussed:**

- *Pandoc as an optional export tool:* high-quality HTML and PDF export, but PDF additionally
  needs a LaTeX engine and Mermaid needs `mermaid-cli` (Node.js), i.e. many tools.
- *Static website generator (e.g. MkDocs):* a searchable website of the AIMS, but needs Python
  packages outside the standard library (contradicts topic 5), and still no PDF.

**Rationale (user):** minimal tools; the export can be decided later.

## 9. Distribution and operation

**Decision:** aica-ai-ms is an application that generates an AIMS, not a template project.

- **Distribution:** aica-ai-ms is a public GitHub repository (not marked as a template).
  Organizations `git clone` it and do not commit to it, so they can always update it with
  `git pull`. Releases are Git tags with version numbers (e.g. `v1.2.0`), so an organization
  can pull or pin a specific release.
- **Set-up:** the setup skill and script create the input repository and the AIMS repository
  as new Git repositories, each with an initial commit (`python3 -m generator init-input` and
  `generate`, see topic 1 and `doc/buildAndTest.md`). By default, they are created next to the
  generator, i.e. in the parent directory of the generator repository, as `<slug>-aims-input`
  and `<slug>-aims`, with `<slug>` derived from the organization's name (user decision,
  TASK-0026; fixed names would allow only one organization per directory). The organization
  pushes both to its own Git server.
- **Operation:** people work in the AIMS repository with their AI assistant. Every change is a
  commit; changes that need approval are reviewed through merge or pull requests on the
  organization's Git server (topic 3); access
  control and history are provided by the Git server (see `doc/context.md`). The AIMS records
  the version of the generator it was created with.

**Alternatives discussed:**

- *"Use this template" for the generator:* organizations create their own copy and merge
  updates from an `upstream` remote; this needs manual merges and causes conflicts as soon as
  the copy is changed.
- *Release packages (zip archive or Python package):* no Git knowledge needed for the
  generator, but a build and publishing step, and updates by manual download.

**Rationale (user):** in its current state, aica-ai-ms is no longer a template project but an
actual application that generates an AIMS; cloning it and updating it with `git pull` fits
this.

## 10. Build tool, test framework and static quality check

These tools are only needed for the development of aica-ai-ms, not by the organizations.

**Decision:**

- **Build tool:** none. The scripts are Python with the standard library only (topic 5), so
  nothing is compiled or packaged. An entry script `scripts/check.sh` runs all tests and
  checks with a single command, besides the existing `scripts/test.sh` and
  `scripts/check-consistency.sh`.
- **Test framework:** `unittest` from the Python standard library. Tests can, for example,
  generate an AIMS from sample input data in a temporary directory and check the result.
- **Static quality check:** Ruff (MIT license) for linting and formatting, a developer-only
  tool installed e.g. with Homebrew or `pipx`. TASK-0006 fixes its version (a stable release).

**Alternatives discussed:**

- *pytest and Ruff:* more compact tests and better error output, but pytest is a package
  outside the standard library and needs a virtual environment and `pip`.
- *Standard library only (`unittest` and `python3 -m py_compile`), no linter:* zero additional
  tools, but `py_compile` only finds syntax errors, so the static check is weak.

**Rationale (user):** minimal tools, fast, and a dedicated linter tool.

## 11. External source of the ISO/IEC 42001 text

**Decision (TASK-0015):** the text of ISO/IEC 42001 must not be part of aica-ai-ms or of the
generated AIMS (see `doc/context.md`), but a licensed copy outside the repositories (e.g.
converted to Markdown) can be configured as a reference, so that the AI consults the actual
text where necessary. The reference (`iso_source`) is a local path or a URL.

- **This project (main use):** each developer configures the reference in the file
  `local-settings.md` in the root of the repository, with the front matter key `iso_source`.
  The file is listed in `.gitignore`, so no personal path is committed. `AGENTS.md` tells the
  AI when and how to consult the source.
- **Generated AIMS:** the reference is an optional parameter of the generation,
  `python3 -m generator generate ... --iso-source PATH_OR_URL`. A local path must exist and is stored
  as an absolute path. The generator stores it as `iso_source` in the front matter of the AIMS
  `AGENTS.md`, which is committed and shared by all users of the AIMS, and keeps the
  instructions for the AI in `AGENTS.md` (a block between `iso-source:begin` and
  `iso-source:end` comments in `aims-template/AGENTS.md`). Without the parameter, the block is
  removed, so the AIMS contains no instruction that refers to a missing source.
- In both cases, everything works without a source, and the AI never copies its text into a
  repository; it references the standard by chapter or control number and writes derived
  texts in its own words.

**Alternatives discussed:**

- *Environment variable for this project:* nothing in the repository, but the AI must run a
  shell command to read it, and assistants in an IDE may not see the variable.
- *Key in the organization's `organization.md` instead of a command line option:* reproducible
  generation, but the value is committed to the input repository.
- *Git-ignored local file in the generated AIMS:* fits a per-user licensed copy, but only the
  user who generated the AIMS would have the reference.
- *Local directory only:* simplest and always checkable by the generator, but excludes a
  source on a web server.

**Rationale (user):** a git-ignored local file can be read by every assistant without a
shell; a command line option keeps the value out of the input repository; in the AIMS, the
reference is shared by all users, and a path or a URL allows sources on a shared drive or a
web server.

## 12. Generated reports

**Decision (TASK-0024, user decisions):** the generated AIMS contains reports generated from
the front matter of its documents in `reports/`, e.g. `reports/reviews.md` (all documents that
need a review, sorted by `next_review`, withdrawn documents left out).

- **Report runner:** one entry script, `scripts/reports.py`, creates all reports. It keeps a
  list of reports (output file, input files, build function) and a list of excluded
  directories without real documents (at least `reports/`, so a report never depends on
  itself). Every run builds all reports but writes a file only if its content changed;
  `--check` writes nothing and fails if a report is outdated.
- **Content:** a report depends only on the documents, not on the current date (no "overdue"
  marking; the reader compares the dates), so it changes only when the documents change.
  Ties are sorted by path. A report has a front matter with the meta information of topic 3
  and an `id` with the prefix `REP-`, and states that it is generated.
- **Automatic update:** a pre-commit hook, versioned in `.githooks/pre-commit` (Bash 3.2,
  finds Python 3.12 as `python3`, `python` or `py`), runs the report runner and adds the
  reports to every commit. The generator activates it (`core.hooksPath`) before the initial
  commit; after cloning, it is activated once with `git config core.hooksPath .githooks`,
  because Git does not clone this setting. The runner reads the working tree, not only the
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
