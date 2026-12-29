# AI Task Definition of Done

This document lists the criteria every AI task in `aims-development/aitasks/` must fulfill **before
it can be marked as `done`**, in addition to the task's own acceptance criteria. The skill
`implement-task` checks them before completing a task.

## Criteria

- [ ] **All tests and checks pass:** `aims-development/scripts/check.sh` ends with exit code 0.
- [ ] **The documentation is updated.** All documentation affected by the task reflects the new
      state of the project: the technical documentation in `aims-development/doc/`, `README.md`, and
      the AI docs (`AGENTS.md`, skills in `skills/`) if the task changes the structure, conventions
      or way of working. Check by comparing the changes made in the task with the documents
      describing them.
- [ ] **The requirements map is updated.** If the task changed the AIMS content (the AIMS
      documents, skills and scripts in the main directory, see the section "Operating the
      AIMS" of `AGENTS.md`), `iso42001-map.md` reflects the change: the status and the
      implementation links of every affected ISO/IEC 42001 requirement or Annex A control
      (see `aims-development/doc/architecture.md`, topic 6). Check with `git diff --stat` whether
      the AIMS content changed, and compare these changes with the map.

## Changing this document

Add new criteria as checklist items in the section above. Each criterion must be verifiable,
preferably by a command or an inspection, so that humans and AI agents come to the same result.
