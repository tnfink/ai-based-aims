# TASK-0057: Automatic checks of an AIMS on GitLab

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0057 |
| **Short description** | Automatic checks of an AIMS on GitLab |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The template contains a workflow that checks every change on GitHub
(`.github/workflows/checks.yml`). The organization of the second trial setup (TASK-0054) uses GitLab,
where this workflow has no effect: errors in the AIMS documents are only found if somebody runs the
checks locally. This also affects changes approved by merge request.

## Task description

- Add a GitLab pipeline that runs the same checks as the GitHub workflow on Linux,
  `aims-development/scripts/check.sh`, for every push to the main branch and every merge request.
- Use Python and Ruff in the versions of `aims-development/doc/developerInfrastructure.md`, and add
  the tools and images the pipeline needs there.
- Like the GitHub workflow, the pipeline must work in the template and in every state of an AIMS, and
  an organization that does not use GitLab can delete it.
- Update the places that describe the checks on the Git server: the table in
  `policy/context-of-the-organization.md` ("Structure of the AIMS"),
  `aims-development/doc/buildAndTest.md`, `aims-development/doc/qameasures.md`, both architecture
  documents (topic 10 and `setup/starter/`), and the skill `perform-qa-measurements`, if it is to read
  the result.
- Decide with the user before the implementation:
  - whether the setup removes the files of the Git server that is not used;
  - on which GitLab server the pipeline is tested, because the template is on GitHub.
- Out of scope: other Git servers; macOS and Windows on GitLab.

## Acceptance criteria

- [ ] The decisions listed above are agreed with the user and recorded in
      `aims-development/doc/architecture.md`.
- [ ] The pipeline has run successfully on a GitLab server for a push and for a merge request, and
      it fails if a check fails.
- [ ] The documents listed above describe the pipeline.
- [ ] The rows of `iso42001-map.md` affected by the change are updated, if their status or links
      change.
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:32+0100 | open   | Task created  |
