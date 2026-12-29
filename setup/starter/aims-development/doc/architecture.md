# Software Architecture

This document describes the architecture of this AI management system (AIMS). It started as a
short version of the architecture of the AIMS template; its decisions apply until the
organization changes them. Record every change here, with the alternatives and the reasons.
Keep the numbers of the topics: scripts, tests and documents refer to them.

## 1. Structure and states

The AIMS content (`policy/`, `processes/`, `registers/`, `templates/`, `reports/`,
`iso42001-map.md`, the AIMS scripts in `scripts/` and the skills in `skills/`) and the files used
only to change it are in one repository. The latter are in `aims-development/`: the tasks (`aitasks/`), the documentation
(`doc/`), the tests (`tests/`) and the development scripts (`scripts/`). They do not belong to the
AIMS itself. The front matter key `aims_state` of `AGENTS.md` records the state of the AIMS:
`operational` once it is set up; it never returns to an earlier state.

## 2. Structure of the AIMS repository

The AIMS is structured by AIMS process: one directory per process in `processes/`, and
cross-cutting registers in `registers/`. All templates are in `templates/`, in the same structure
as the AIMS. The section "The AIMS" of
`policy/context-of-the-organization.md` describes the directories and files.

## 3. Document format and conventions

AIMS documents are Markdown with a front matter of flat `key: value` pairs and lists in the
form `[a, b]`. The policy `policy/control-of-documented-information.md` defines the keys and
how documents are changed and approved; `policy/roles.md` defines the roles. Registers keep
one file per entry, named `<ID>-<short name>.md`; the ID identifies the entry, and the name stays the
same when the title changes. `scripts/registers.py` creates and checks the entries. `scripts/review.py`
records reviews and calculates the next one from the key `review_interval_months` of the policy.

The register of AI systems is in `registers/ai-systems/`. Each AI system has a directory of its own,
`<ID>-<short name>/`, which contains its entry and, in one subdirectory per kind, the records that belong
only to this AI system. Entries that can concern several AI systems, e.g. risks, are in their own
registers. The template
`templates/registers/ai-system/ai-system.md` describes the keys and sections of an entry. An entry needs no
approval, because it only records facts. Its owner is always the role AI system owner, and the
key `responsible` names who holds this role for the AI system.

The register of exceptions from the rules of the AIMS is in `registers/exceptions/`. An exception needs
the approval of the AI Officer, or of top management if the AI Officer needs it. It applies from `start`
to `end`; `scripts/review.py` sets its next review at the latest to its end date. After the end, it gets
the status `withdrawn` and stays in the register as evidence.

The register of AI objectives is in `registers/objectives/`. Top management approves an objective and
every change of its target or due date; the evaluations need no approval. `scripts/review.py` sets the
next review at the latest to the key `due`; from this date on, the review interval applies. The key
`progress` records the result; a finished objective gets the status `withdrawn`.

The register of risks is in `registers/risks/`; `processes/ai-risk-management/ai-risk-management.md`
describes the process and the criteria. `scripts/risk_criteria.py` derives the risk class and the approving
roles, and `scripts/risks.py` records an evaluation and calculates the next one from the intervals in the
front matter of the process. The mitigation activities are issues in `issues/`.

The impact assessments of an AI system are in `impact-assessments/` in its directory;
`processes/ai-impact-assessment/ai-impact-assessment.md` describes the process. `scripts/impact_criteria.py`
derives the rating and the risks from the text of an assessment, and `scripts/impacts.py` records an
evaluation. `scripts/evaluations.py` contains what this script and `scripts/risks.py` share.

## 4. AI skills

Skills use the open Agent Skills format: `skills/<name>/SKILL.md` with `name` and
`description`. `AGENTS.md` lists them, and `.claude/skills` links to `skills/`. Skills call
scripts for the steps that change the AIMS, wherever a script exists.

## 5. Scripts

AIMS scripts are written in Python 3.12 or later with the standard library only and run on
macOS, Linux and Windows. `scripts/frontmatter.py` is the only reader of the front matter.

## 6. Conformity tracking

`iso42001-map.md` maps every ISO/IEC 42001 requirement and Annex A control to its status
(`open`, `partial`, `implemented`, `verified`) and to the parts of the AIMS that implement it.
It is updated with every change of the AIMS. `policy/statement-of-applicability.md`
contains only the decisions which controls apply, with their reasons, and additional controls of the
organization (`ORG.<number>`), which are in both files. `scripts/controls.py check` compares both, and
`reports/statement-of-applicability.md` shows them together with the risks.

## 7. Integration of the organization's systems

Other systems are listed in `registers/systems/`, one file per system, and are referenced by
their ID. MCP servers may be used, but every process must also work without them.

## 8. Rendering

The AIMS is read through the Markdown rendering of the organization's Git server.

`scripts/export.py` exports single documents or the whole AIMS to one HTML file for people without
access to the repository; a browser can print it to a PDF. It needs Pandoc, an optional tool, and
mermaidx for the diagrams.

## 9. Operation

Every change is a commit; changes that need approval are made by pull request. The AIMS was
created from the AIMS template aica-ai-ms and is not updated from it automatically.

## 10. Tests and static quality check

There is no build step. Tests use `unittest`, the static quality check is Ruff,
mermaidx checks the syntax of the Mermaid diagrams, and `aims-development/scripts/check.sh` runs everything (see
`aims-development/doc/buildAndTest.md`). On GitHub, the workflow
`.github/workflows/checks.yml` runs the checks for every push and pull request; an AIMS that is
not on GitHub does not need it and can delete it.

## 11. External source of the ISO/IEC 42001 text

The text of the standard is never copied into this repository. A licensed copy outside of it
can be configured with the key `iso_source` (see `AGENTS.md`).

## 12. Generated reports

`scripts/reports.py` creates all reports in `reports/` from the front matter of the documents;
the pre-commit hook in `.githooks/` runs it with every commit. Reports do not depend on the
current date.
