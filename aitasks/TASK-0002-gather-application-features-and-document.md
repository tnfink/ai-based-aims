# TASK-0002: Gather application features and document them in README.md

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0002 |
| **Short description** | Gather application features and document them in README.md |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0001 |

## Motivation

This is the first step after initializing a project created from this template. As long as the domain of the
application, the problems it solves and the features it provides are unknown, the AI coding
assistant has no basis for planning or implementing anything. Collecting this information from
the user and recording it in a central `README.md` gives humans and AI agents a shared
understanding of the application, and referencing it from `AGENTS.md` ensures every AI agent
reads it before working on further tasks.

## Task description

1. Ask the user about the features of the application. The AI asks for all of the following
   information:
   - the **domain** of the application,
   - the **problems** the application solves,
   - the **new features** the application provides,
   - how the application is **made available** to its users, e.g. as an open source product,
     an internal application of a company, a paid service or product, or something else.
2. Save the collected information in a central `README.md` in the repository root. This
   replaces the existing `README.md`, which describes the project template and how to use it;
   its content no longer applies to the new project. This includes its section "License",
   which links to the template's `LICENSE` file removed in TASK-0001.
   The new `README.md` is titled with the project name (as given in `AGENTS.md`) and, in
   addition to the domain, problems, features and the way the application is made available,
   contains a short section "Development" that keeps the project-independent parts of the old
   `README.md`:
   - the prerequisites, with a link to `doc/developerInfrastructure.md`,
   - working with tasks: the cycle of `improve-task` and `implement-task`, the skill
     `add-task`, and the most important `scripts/tasks.sh` commands,
   - a short overview of the repository (based on the section "What's inside" of the old
     `README.md`): the directories, the key documents in `doc/`, the skills and the scripts
     (`scripts/tasks.sh`, `scripts/test.sh`, `scripts/check-consistency.sh`),
   - one sentence saying that the project was created from the template
     `ai-assisted-project-template`, with links to the template
     (https://github.com/tnfink/ai-assisted-project-template) and to the blog article
     "AI-Assisted Software Development: A Pragmatic Process and Project Template"
     (https://blog.spree.de/2026/11/18/ai-assisted-software-development-a-pragmatic-process-and-project-template/).
3. Update the section "About this project" in `AGENTS.md`: add a short summary of the
   application's purpose (domain, problems solved and how it is made available) based on
   `README.md`, and keep the reference to `README.md` for the details.
4. Delete `scripts/init-project.sh`: it is only needed once to turn the template into a new
   project and is no longer needed after TASK-0001. Remove everything that refers to it:
   - its tests in `scripts/test.sh` (the section "init-project.sh", the function `make_repo`
     and the variable `INIT`),
   - the convention "Project initialization" in `AGENTS.md`,
   - its mentions in `doc/developerInfrastructure.md` (purpose of Git in the tool table and
     the example in the Git configuration note),
   - its mention in the check "Safety" in `skills/review-ai-specs/SKILL.md`.
   The references in the task file of TASK-0001 stay unchanged, because completed tasks
   document past work.

The information comes from the user; the AI asks for it and does not invent it.

## Acceptance criteria

- [x] The AI has asked the user about the domain, the problems solved, the new features of
      the application and how it is made available to its users.
- [x] `README.md` exists in the repository root and describes the domain of the application.
- [x] `README.md` no longer contains the description of the project template (e.g. the
      sections "How to start a project", "Adapting the template" and "License") and no links to
      files that do not exist (e.g. `LICENSE`).
- [x] `README.md` describes the problems the application solves.
- [x] `README.md` describes the new features the application provides.
- [x] `README.md` describes how the application is made available to its users (e.g. open
      source, internal application, paid service).
- [x] `README.md` is titled with the project name and contains a section "Development" with
      the link to `doc/developerInfrastructure.md`, the cycle of `improve-task` and
      `implement-task`, the skill `add-task`, and the most important `scripts/tasks.sh`
      commands.
- [x] The section "Development" contains a short overview of the directories, the key
      documents in `doc/`, the skills in `skills/` and the scripts `scripts/tasks.sh`,
      `scripts/test.sh` and `scripts/check-consistency.sh`; every listed file and skill exists.
- [x] The section "Development" states in one sentence that the project was created from
      `ai-assisted-project-template` and links to the template and to the blog article.
- [x] The content of `README.md` is based on the user's answers.
- [x] `scripts/init-project.sh` does not exist, and
      `grep -rn "init-project" --exclude-dir=.git --exclude-dir=aitasks .` finds no matches.
- [x] `scripts/test.sh` and `scripts/check-consistency.sh` run without failures.
- [x] The section "About this project" in `AGENTS.md` summarizes the application's purpose
      in line with `README.md` and refers to `README.md` for the details.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-11T16:12+0100 | open   | Task created  |
| 2026-11-25T10:19+0100 | in-work | Implementation started |
| 2026-11-25T10:27+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
