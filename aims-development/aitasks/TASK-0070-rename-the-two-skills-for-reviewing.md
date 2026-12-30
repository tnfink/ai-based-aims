# TASK-0070: Rename the two skills for reviewing documents

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0070 |
| **Short description** | Rename the two skills for reviewing documents |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The names of the skills `review-documentation` and `review-documents` are too similar: both begin with
`review-docu`, so users and AI assistants confuse them easily, e.g. when typing a slash command. The new
names say what each skill reviews. The renaming should be done early, because an AIMS already created from
the template keeps the old names.

## Task description

Rename the two skills (names agreed with the user):

| Old name               | New name                  | Reviews |
|------------------------|---------------------------|---------|
| `review-documentation` | `review-development-docs` | the technical documentation in `aims-development/doc/` |
| `review-documents`     | `review-aims-documents`   | the documents of the AIMS, including their approval |

- Rename the directories in `skills/` with `git mv`, including the additional files of
  `review-documents` (`duplicate-ids.md`, `exceptions.md`, `objectives.md`), and adapt the key `name` and
  the title in both `SKILL.md`. `.claude/skills` is a link to `skills/` and needs no change.
- Adapt all references to the old names: `AGENTS.md`, `README.md`, `iso42001-map.md`, the documents in
  `aims-development/doc/` (in `swDevelopmentProcess.md` also in the Mermaid diagram), the other skills
  (also in their descriptions), the comment in `scripts/review.py`, the message in
  `setup/scripts/setup_aims.py`, the setup skill, `setup/tasks/SETUP-08-finish-setup.md` and the comments in
  `aims-development/tests/test_setup_aims.py`. Find them with `git grep`, because other tasks may add more.
- Adapt the open tasks that name an old name (when this task was created: only TASK-0010). Do not change
  tasks that are `done` or `aborted`; they keep the old names.
- Record the new names, the reason and the alternatives below briefly in
  `aims-development/doc/architecture.md`, topic 4 (AI skills). Only this record may mention the old names;
  the other passages of the document use the new ones.

Alternatives discussed: `review-ai-development-documentation` can be misread as the development of AI
systems; `review-ai-ms-documents` does not use the term "AIMS", which the project uses everywhere.

Out of scope: changes of what the skills do, and the names of other skills (e.g. `review-ai-specs`).

## Acceptance criteria

- [x] `skills/review-development-docs/SKILL.md` and `skills/review-aims-documents/SKILL.md` exist, their key
      `name` and their title contain the new name, and the directories with the old names no longer exist.
- [x] `git grep -nwE 'review-documentation|review-documents'` finds the old names only in tasks that are
      `done` or `aborted`, in this task and in the record in `aims-development/doc/architecture.md`, topic 4.
- [x] Apart from the names and line breaks, the files of both skills are unchanged (checked with
      `git diff -M HEAD` after `git add`).
- [x] The skill list of a Claude Code session contains both skills under their new names and no longer under
      the old ones.
- [x] The row 7.5 of `iso42001-map.md` links to the skill under its new name; the status is unchanged.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-29T19:27+0100 | open   | Task created  |
| 2026-12-30T08:36+0100 | in-work | Implementation started |
| 2026-12-30T08:38+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
