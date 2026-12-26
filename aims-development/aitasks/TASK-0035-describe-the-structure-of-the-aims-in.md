# TASK-0035: Describe the structure of the AIMS in the policy

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0035 |
| **Short description** | Describe the structure of the AIMS in the policy |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0019, TASK-0020, TASK-0052 |

## Motivation

The section "The AIMS" of the policy `policy/context-of-the-organization.md` says that
`AGENTS.md` describes the structure of the AIMS. But `AGENTS.md` is a file for the AI. The
structure should be part of the documentation for the humans, e.g. the AI Officer, the
employees and auditors, who read the policies. The AI should use the same description, so that
there is only one.

## Task description

- **Policy:** describe the structure of the AIMS in the section "The AIMS" of
  `policy/context-of-the-organization.md`, understandable for humans without knowledge of
  `AGENTS.md`: the directories and files of the AIMS and what each contains. The basis is the
  table "Repository layout of the AIMS" in the section "Operating the AIMS" of `AGENTS.md`.
  Replace the statement that `AGENTS.md` describes the structure. Links are relative to
  `policy/`.
- **Level of detail** (user decision, 2026-12-26): one row per directory with its purpose and at
  most a few stable examples, such as the role catalog. Single scripts are not listed, so that a new
  script or register usually needs no change of the policy and no new approval. The AI finds the
  scripts through the skills and the other sections of `AGENTS.md`.
- **Only what exists** (user decision, 2026-12-26): the policy describes what e.g. a register or a
  process directory is for, but gives only examples that exist in the AIMS.
- **`README.md` of a new AIMS** (user decision, 2026-12-26): in `setup/starter/README.md`, replace
  the table "Where to find what" by a link to the section of the policy and one line each on `AGENTS.md`
  and `aims-development/`. The main `README.md` of the template keeps its overview, because the
  initialization replaces it.
- **Development files:** add one short entry on `aims-development/` (TASK-0052): it contains the
  files used to change the AIMS and does not belong to the AIMS itself (decision of the user,
  2026-12-25).
- **`AGENTS.md`:** remove this table and refer to the section of the policy instead, so that
  the AI reads it when it needs knowledge about the structure of the AIMS. The instructions for
  the AI in the table must stay in `AGENTS.md`. These two are in no other section today: never
  edit the reports in `reports/` by hand (fits into "Generated reports"), and update
  `iso42001-map.md` with every change of the AIMS (fits into "Conventions of the AIMS
  documents"). The skills table already names the skills for new AI systems
  and for reviews, whose steps call `scripts/registers.py` and `scripts/review.py`.
- **Tests:** `aims-development/tests/test_aims_content.py` expects that `AGENTS.md` links to
  `policy/context-of-the-organization.md`, `policy/control-of-documented-information.md`,
  `policy/roles.md` and `iso42001-map.md`, each without an anchor. Keep these links: a link with
  an anchor (e.g. `#6-the-aims`) does not match, so name the section in the text, or adapt the
  test.
- **References:** adapt all places that name `AGENTS.md` as the description or the index of the
  structure of the AIMS. Known today:
  - `policy/control-of-documented-information.md`, section 6: people find the documents through
    "the index `AGENTS.md`"; name the section of the policy instead.
  - `setup/starter/aims-development/doc/architecture.md`, topic 2: "The layout is described in
    `AGENTS.md`".
  - `aims-development/doc/architecture.md`, topic 1 ("One `AGENTS.md` for both audiences" lists
    the layout as part of `AGENTS.md`) and topic 2 (`AGENTS.md` as "index of the processes").
    Topic 2 stays as the architecture decision; add that the policy is the description for the
    AIMS, and record the decision of this task there.

The policy stays valid in an operational AIMS: it must not describe `setup/` as a part of the
AIMS, because the final setup task removes it.

Out of scope: the section "Repository layout for development" of `AGENTS.md` and changes of the
structure itself.

## Acceptance criteria

- [x] The section "The AIMS" of `policy/context-of-the-organization.md` describes every directory
      and file listed in the first column of the former table "Repository layout of the AIMS" of
      `AGENTS.md`, lists no single scripts and nothing that does not exist, does not refer to
      `AGENTS.md` for the structure, and does not mention `setup/`.
- [x] `setup/starter/README.md` links to this section instead of containing a table of the
      directories.
- [x] The section says that `aims-development/` contains the files used to change the AIMS and does
      not belong to the AIMS itself.
- [x] `AGENTS.md` does not contain the table any more; its section "Operating the AIMS" links to
      the policy, names its section "The AIMS" and tells the AI to read it for the structure of
      the AIMS.
- [x] `AGENTS.md` still says never to edit the reports in `reports/` by hand and to update
      `iso42001-map.md` with every change of the AIMS; no other instruction for the AI from the
      former table is lost (checked by comparing with the table in the Git history).
- [x] No document and no task that is not completed names `AGENTS.md` as the description or the
      index of the structure of the AIMS (checked by reading the results of
      `grep -rniE "layout|structure|index" --include='*.md' .`; completed tasks are not
      changed).
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (e.g. 4.4, which already
      links to the policy).
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T13:22+0100 | open   | Task created  |
| 2026-12-26T20:44+0100 | in-work | Implementation started |
| 2026-12-26T20:45+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
