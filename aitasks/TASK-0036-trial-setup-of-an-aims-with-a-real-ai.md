# TASK-0036: Trial setup of an AIMS with a real AI assistant

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0036 |
| **Short description** | Trial setup of an AIMS with a real AI assistant |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0020, TASK-0032 |

## Motivation

The tests check the scripts of the setup, but not the conversation: whether an AI assistant
follows the setup skill, asks the questions in the intended rounds, makes helpful proposals
and records the answers as given. Only a trial setup with a real AI assistant shows this. Its
findings improve the setup before organizations use it, and they help with the setup tasks
that are still to come (e.g. TASK-0023, roles).

## Task description

Set up an AIMS from the AIMS template with a real AI assistant, from the initialization to the
state `operational`. **This task is mainly done by the user** (user's wording): the user
carries out the trial and judges the results. The AI assistant working on this task prepares
the trial, records the results and conclusions in this task, and proposes follow-up tasks.

**Steps of the user**

1. Clone the template into a new directory and initialize it. Never do this in the
   repository of the template, because the initialization deletes the Git history and all
   remotes:

   ```bash
   git clone https://github.com/tnfink/ai-based-aims.git <new directory>
   cd <new directory>
   python3 setup/scripts/init_aims.py
   ```

2. Start the AI assistant (e.g. Claude Code) in the new directory and ask it to "start the
   setup". Work through all setup tasks up to `finish-setup`.
3. If possible, interrupt the setup once and continue it in a new session.
4. Look at the resulting AIMS, in particular `policy/control-of-documented-information.md` and
   `policy/context-of-the-organization.md`.
5. Report the observations to the AI assistant working on this task.

**What to observe**

- Initialization: are the instructions and messages clear?
- Order and rounds: does the AI ask the questions of each setup task as intended, in
  particular the three rounds of `SETUP-04`?
- Questions and proposals: are they understandable and helpful? Are proposals marked as
  proposals, and are the answers recorded as given?
- Confirmation and commits: does the AI ask for confirmation, and is there one commit per setup
  task?
- Result: do the documents fit the organization and read well? Is something missing or
  superfluous?
- Effort: how long did the setup take, and where did it get stuck?

**Recording:** the results and conclusions are recorded in the section "Results and conclusions"
below (user's wording). This repository is public: use a fictitious organization or record
only observations about the setup, no confidential or personal information.

**Out of scope:** correcting the findings; each one that needs a change becomes a task of its
own (skill `add-task`) or is added to an existing open task.

## Acceptance criteria

- [ ] The user has carried out the trial setup up to the state `operational`, or the reason why
      it could not be finished is recorded.
- [ ] The section "Results and conclusions" contains the conditions of the trial, an answer to
      every point of "What to observe", and the conclusions; the user has confirmed them.
- [ ] Every finding that needs a change names the task that covers it.
- [ ] The recorded results contain no confidential or personal information.

## Results and conclusions

*To be filled in after the trial.*

**Conditions:** date, commit of the template, AI assistant and model, operating system,
organization (fictitious, or only its kind)

**Observations**

| Topic | Observation | Rating (good, improve, error) | Follow-up task |
|-------|-------------|-------------------------------|----------------|

**Conclusions**

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T13:24+0100 | open   | Task created  |
