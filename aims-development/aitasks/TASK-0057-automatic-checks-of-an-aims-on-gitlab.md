# TASK-0057: Setup offers a task for automatic checks on the Git server

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0057 |
| **Short description** | Setup offers a task for automatic checks on the Git server |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The template contains a workflow that checks every change on GitHub
(`.github/workflows/checks.yml`). The organization of the second trial setup (TASK-0054) uses GitLab,
where this workflow has no effect: errors in the AIMS documents are only found if somebody runs the
checks locally. This also affects changes approved by merge request.

A pipeline for GitLab in the template would have to be maintained and tested on a server that the
template does not use. Instead, the setup offers to create an AI task, with which the organization
sets up its own pipeline later and tests it on its own server (decided by the user on 2026-12-28).

## Task description

- **Question in `setup/tasks/SETUP-03-documented-information.md`:** if the organization uses a Git
  server other than GitHub (e.g. GitLab), offer to create an AI task to set up automatic checks when
  the AIMS is `operational`. Explain in one sentence what they are good for. On GitHub, the workflow
  already exists; without a Git server, there is nothing to offer. Do not ask in these two cases.
- **Creating the task:** after a "yes", the AI creates the task with
  `aims-development/scripts/tasks.sh new ... --body FILE`. The text of the sections is in a file in
  `setup/`, so that the AI does not have to invent it; the AI only fills in the name of the Git server.
  The task belongs to the commit of `SETUP-03` and stays when `setup/` is removed.
- **Content of the created task:** it describes the goal and contains no finished pipeline:
  - run `aims-development/scripts/check.sh` on Linux for every push to the main branch and every pull
    request (merge request);
  - use Python and Ruff in the versions of `aims-development/doc/developerInfrastructure.md`;
  - ask the user which runners the Git server provides;
  - test on the Git server that the pipeline passes, and that it fails if a check fails;
  - describe the pipeline in the structure table of `policy/context-of-the-organization.md`, in
    `aims-development/doc/buildAndTest.md` and in `aims-development/doc/architecture.md`;
  - ask the user whether the unused workflow `.github/workflows/checks.yml` is deleted, together with
    the texts that describe it.

  It fulfills `aims-development/doc/aiTaskDefinitionOfReady.md` and refers only to files that exist
  after the end of the setup.
- **End of the setup:** `SETUP-07` tells the user which AI tasks are open, if there are any, and that
  the AI implements them when asked, e.g. "implement TASK-0001".
- **Tests that stay in every AIMS** must also pass if the organization has added its pipeline and
  deleted the GitHub workflow. Check in particular the test of the structure table in
  `aims-development/tests/test_aims_content.py`, and correct it if necessary.
- **Documentation:** record the decision and the reason in `aims-development/doc/architecture.md`
  (topic 10), and mention the offer where `aims-development/doc/buildAndTest.md` says that the GitHub
  workflow can be deleted, in a form that is also correct in an AIMS that is set up.
- Out of scope: a pipeline for GitLab or another Git server in the template; reading its result with
  the skill `perform-qa-measurements`, which reports QA-15 as *not run* outside GitHub, as before.

## Acceptance criteria

- [x] `SETUP-03` contains the offer with its condition, and the steps to create the task.
- [x] A test in `aims-development/tests/test_setup_aims.py` creates the task from the text in `setup/`
      in a temporary copy: it is well-formed (`tasks.sh check`), contains no placeholder, and still
      exists after the end of the setup, where `aims-development/scripts/check.sh` passes.
- [x] A setup without the task still works, with and without a Git server.
- [x] `SETUP-07` tells the user about open AI tasks.
- [x] The tests that stay in every AIMS pass in a copy without `.github/workflows/checks.yml` and its
      row in the structure table.
- [x] `aims-development/doc/architecture.md` contains the decision and its reason.
- [x] The rows of `iso42001-map.md` affected by the change are updated, if their status or links
      change.
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T12:32+0100 | open   | Task created  |
| 2026-12-28T15:30+0100 | in-work | Implementation started |
| 2026-12-28T15:33+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
