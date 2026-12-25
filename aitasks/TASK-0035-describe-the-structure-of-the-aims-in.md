# TASK-0035: Describe the structure of the AIMS in the policy

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0035 |
| **Short description** | Describe the structure of the AIMS in the policy |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0019, TASK-0020 |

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
- **`AGENTS.md`:** remove this table and refer to the section of the policy instead, so that
  the AI reads it when it needs knowledge about the structure of the AIMS. Instructions for the
  AI in the table (e.g. never edit `reports/` by hand, update `iso42001-map.md` with every
  change of the AIMS) must stay in `AGENTS.md`, if they are not already in another section.
- **References:** adapt all places that name `AGENTS.md` as the description of the structure of
  the AIMS, e.g. topic 2 of `setup/starter/doc/architecture.md`, `doc/architecture.md` (topics
  1 and 2) and the open tasks that extend the table (e.g. TASK-0025). Tests in
  `tests/test_aims_content.py` expect links to the policies and to `iso42001-map.md` in
  `AGENTS.md`: keep these links or adapt the tests to the new place.

The policy stays valid in an operational AIMS: it must not describe `setup/` as a part of the
AIMS, because the final setup task removes it.

Out of scope: the section "Repository layout for development" of `AGENTS.md` and changes of the
structure itself.

## Acceptance criteria

- [ ] The section "The AIMS" of `policy/context-of-the-organization.md` describes every directory
      and file listed in the former table "Repository layout of the AIMS" of `AGENTS.md`, and
      does not refer to `AGENTS.md` for the structure.
- [ ] `AGENTS.md` does not contain the table any more; its section "Operating the AIMS" links to
      the section of the policy and tells the AI to read it for the structure of the AIMS.
- [ ] No instruction for the AI from the former table is lost: each one is in `AGENTS.md`.
- [ ] No document or open task names `AGENTS.md` as the place where the structure of the AIMS is
      described (checked with `grep -rniE "layout|structure" --include=*.md .`; completed tasks
      are not changed).
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (e.g. 4.4).
- [ ] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T13:22+0100 | open   | Task created  |
