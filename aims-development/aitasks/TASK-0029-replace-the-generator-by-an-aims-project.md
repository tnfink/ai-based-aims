# TASK-0029: Replace the generator by an AIMS project template

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0029 |
| **Short description** | Replace the generator by an AIMS project template |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | none |

## Motivation

The user doubts the earlier decision for a generator (`doc/architecture.md`, topics 1 and 9;
`doc/context.md`, distribution and updates): "The generator approach makes it much more
complicated. I think it is possible to use a project template approach similar to the
original template for software development without losing anything important." The final
reason for the generator was that it allows updates, but there are few use cases for them,
"because usually there is only one AIMS per organization. And, updates can be included from
a central template by AI." In addition, an existing AIMS is not changed by a generator update
anyway (`doc/context.md`), and the separate input repository becomes an outdated second copy
of the AIMS content as soon as the organization changes its AIMS documents.

Development files are not a problem for the organization if they are organized correctly
(user): "The organization will improve the AIMS. This means they will do development." The
task workflow, the QA checks and the tests of the AIMS scripts are useful to the
organization; only the material about aica-ai-ms as a product (e.g. its past development
tasks) has to be removed. "If the template includes setup tasks, the first or the final
setup task could be to clean up all the past development tasks."

This task records the changed decision and its consequences before any code is changed, so
that the open tasks build on it.

## Task description

Record the decision to replace the generator by a project template, settle the remaining
details with the user, and adapt the open tasks. This task changes only documents and task
files, not code; the implementation follows in new tasks.

### Decisions of the user (2026-12-18; record them, do not ask again)

- **Project template:** this repository itself becomes the AIMS project template, like the
  original template for software development
  (https://github.com/tnfink/ai-assisted-project-template). The setup steps become **setup
  tasks** shipped with the template; the setup tailors the AIMS in place. The generator, the
  input repository and the named project (TASK-0026, TASK-0027) are replaced.
- **Distribution:** the same way as the original template (its README, "Clone the template
  directly"): the organization clones the template repository. After the clone, the
  complete Git history and the link to the origin are wiped, and a new repository with an
  initial commit is created; the organization then adds the remote of its own Git server
  (`git remote add origin <URL>`). This is done by the first setup task.
- **Separate setup tasks:** the setup tasks are separated from the development tasks: they
  have their own layout (e.g. the questions to ask, proposed answers, the documents they
  tailor, their order) and their own IDs (e.g. `SETUP-01`), so they never collide with the
  `TASK-` IDs.
- **Directory `setup/`:** a subdirectory `setup` contains everything used only in the setup
  phase, each kind in its own subdirectory, e.g. `setup/tasks/` for the setup tasks and
  `setup/skills/` for the setup skills, plus the templates used only in the setup phase, if
  any.
- **AIMS content in the main directory:** the AIMS content stays in the main directory of
  the repository, as in the generated AIMS today (e.g. `policy/`, `processes/`,
  `registers/`, `iso42001-map.md`, the AIMS scripts and skills): the processes and registers
  are part of the AIMS. The setup tailors them in place; nothing is copied from `setup/`
  into the AIMS.
- **Specific setup skill:** a setup skill of its own works through the setup tasks in order.
  The tools for development tasks (`scripts/tasks.sh`, `add-task`, `improve-task`,
  `implement-task`) do not change.
- **No native registration of the setup skill:** the setup skill in `setup/skills/` is not
  registered in `.claude/skills`, which stays one symbolic link to `skills/`. In the states
  "Cloned" and "In setup", `AGENTS.md` tells the AI to read and follow
  `setup/skills/<name>/SKILL.md`, as assistants without native skill support already do;
  the setup is started with a plain request (e.g. "start the setup"), without a slash
  command. The consistency check QA-5 is extended to check the format of
  `setup/skills/*/SKILL.md` and that `AGENTS.md` refers to the setup skill in these states.
  *Alternative discussed:* `.claude/skills` as a directory with one symbolic link per skill,
  maintained by a script (slash command for the setup, but more links, more problems on
  Windows, and the final setup task must remove links).
- **First setup task:** initializes the organization's repository, as TASK-0001 in the
  original template: it wipes the Git history and the link to the origin (see
  *Distribution*), and it cleans up the material about aica-ai-ms as a product, in
  particular its past development tasks in `aitasks/`, so that all later setup steps work in
  the organization's own repository.
- **Final setup task:** removes `setup/` as a whole (all setup tasks and the setup skill),
  and changes the state of the AIMS to "Operational".
- **States of the AIMS:** "Template Development", "Cloned", "In setup", "Operational",
  recorded in a machine readable place (e.g. a front matter key in `AGENTS.md`). "Template
  Development" is the state of the development of the template itself (this repository);
  only in this state, it is allowed to use development tasks to work on setup stuff (the
  content of `setup/`). The state is checked, not just a label: e.g. while "In setup",
  `AGENTS.md` directs the AI to the next open setup task and unfilled placeholders are
  allowed; the final setup task sets "Operational" only after a check (all setup tasks done,
  no placeholders left, requirements map consistent); while "Operational", the QA checks
  enforce that no setup task, setup skill or placeholder remains. "Operational" means set up
  and in operation, not conformity with ISO/IEC 42001.
- **Recurring questions in AIMS skills:** questions that must be asked again during
  operation (e.g. the context of the organization, the roles, the management of documented
  information) are AIMS skills that remain; a setup task only runs such a skill for the
  first time, so removing the setup tasks loses nothing. The setup tasks remain traceable in
  the Git history, and their results in the AIMS documents.
- **Scope of document control:** the policy "Control of documented information" (7.5)
  covers only the files of the AIMS in the state "Operational". A policy always defines the
  AIMS, not the template development or the initial setup: the content of `setup/`, the
  material about aica-ai-ms as a product, and the states "Template Development", "Cloned"
  and "In setup" are outside its scope. The implementation task adapts the scope statement
  of the policy.
- **Updates:** a specific skill of the AIMS looks at the central AIMS template for
  improvements that may be ported to the AIMS. This task creates a new task (with the skill
  `add-task`) to create such a skill; that task decides the details, e.g. where the template
  version the AIMS was created from is recorded, how the proposed improvements are applied
  (e.g. as development tasks or a merge request), and how a setup step that a later template
  version adds reaches an AIMS that is already "Operational".

### Details to propose to the user (let the user decide each)

1. The names of the subdirectories of `setup/` and of the files, the layout of a setup task,
   the name of the setup skill, and the key and values of the state.
2. How a clone of the template gets the state "Cloned" while this repository stays in
   "Template Development", given that the organizations clone the repository as it is (e.g.
   the committed state is "Cloned" and the developers of aica-ai-ms set "Template
   Development" in the git-ignored `local-settings.md`, or a release tag carries "Cloned");
   and which state transitions the setup skill performs.
3. The checks of each of the four states, and how the rule "development tasks change
   `setup/` only in Template Development" is enforced without changing the tools for
   development tasks (e.g. a rule in `AGENTS.md` or a QA check).
4. Whether the initialization and the cleanup of the first setup task are one setup task or
   two consecutive ones (e.g. cleaning up before wiping the history, so that the new initial
   commit contains no product material).
5. Reuse of the script `scripts/init-project.sh` of the original template (its default mode
   deletes the history and all remotes, creates a new repository and commits; it also sets
   the project in `AGENTS.md`, removes the template's `LICENSE` and has tests in its
   `scripts/test.sh`): whether it stays a Bash script like `scripts/tasks.sh` or is ported
   to Python (`doc/architecture.md`, topic 5, requires Python for the AIMS scripts), and
   whether its options `--keep-git` ("Use this template" on GitHub) and `--keep-history`
   are kept.
6. **Files outside `setup/`:** which files are generic tooling the organization keeps for
   improving its AIMS (task skills, `scripts/tasks.sh`, QA checks, tests of the AIMS
   scripts), and which are product-specific material of aica-ai-ms that the first setup task
   removes or rewrites (e.g. its past development tasks, `README.md`, `LICENSE`,
   `doc/context.md`, architecture decisions, tests of the template); how the layout makes
   these groups easy to find (e.g. directories or a front matter marker).
7. How the files of `aims-template/` move to the main directory, where today's development
   files with the same names collide (e.g. `AGENTS.md`, `CLAUDE.md`, `scripts/`, `skills/`).
8. **Two audiences:** how `AGENTS.md` and the skills separate operating the AIMS from
   changing it.

### Work

- **Record the decisions and details** in `doc/architecture.md`, topics 1 and 9 (and the
  other topics they affect, e.g. 3, 4, 5 and 11), and in `doc/context.md` (distribution,
  updates), keeping the generator as a discussed alternative with the reasons for the
  change. Update `README.md` and `AGENTS.md` where they describe the generator as the
  current approach. `doc/buildAndTest.md` and `doc/qameasures.md` describe the existing
  commands and checks; the implementation tasks update them when they change the code.
- **Adapt the tasks:** review every open task against the decisions with the user, in
  particular TASK-0010 (sample inputs become sample AIMS), TASK-0017, TASK-0020 and
  TASK-0023 (setup steps become setup tasks or AIMS skills), TASK-0019 and TASK-0028
  (separation of the skills), and TASK-0008, TASK-0009, TASK-0011 and TASK-0025, which refer
  to `aims-template/` or the generator; update them or abort obsolete ones with a reason.
- **Create the follow-up tasks** with the skill `add-task`, with this task as dependency:
  the implementation task(s) (e.g. restructure the repository, the states of the AIMS and
  their checks, the setup skill and the setup tasks including the first and the final one,
  remove the generator) and the task for the skill that ports improvements of the central
  AIMS template (*Updates*).
- Out of scope: changing code, scripts, tests or the AIMS template; the done tasks
  TASK-0026 and TASK-0027 stay unchanged as history.

## Acceptance criteria

- [x] The details 1 to 8 are decided by the user and recorded.
- [x] `doc/architecture.md` records the directory `setup/` with its subdirectories, the
      separate setup tasks (layout, IDs), the setup skill and how the AI finds it, the AIMS
      content in the main directory, the first and the final setup task, the states
      "Template Development", "Cloned", "In setup" and "Operational" with their transitions,
      the checks per state and the rule for development tasks on `setup/`, the scope of the
      document control, the distribution and the updates.
- [x] `doc/architecture.md` (topics 1 and 9 and every other affected topic) and
      `doc/context.md` describe the project template as the current approach, with the
      generator as a discussed alternative and the reasons for the change.
- [x] `README.md` and `AGENTS.md` no longer describe the generator as the current approach
      (checked with `grep -n -i generator README.md AGENTS.md`).
- [x] Every open task has been reviewed against the decisions: at least TASK-0008,
      TASK-0009, TASK-0010, TASK-0011, TASK-0017, TASK-0019, TASK-0020, TASK-0023, TASK-0025
      and TASK-0028 are updated, unchanged with a reason, or aborted with a reason.
- [x] The implementation task(s) and the task for the skill that ports improvements of the
      central AIMS template exist in `aitasks/` with this task as dependency.
- [x] No code, script, test or file in `aims-template/` is changed (checked with
      `git diff --stat`).
- [x] `scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-18T10:55+0100 | open   | Task created  |
| 2026-12-18T11:32+0100 | in-work | Implementation started |
| 2026-12-18T12:00+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
