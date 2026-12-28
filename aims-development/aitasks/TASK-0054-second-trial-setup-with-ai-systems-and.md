# TASK-0054: Second trial setup with AI systems and first approval

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0054 |
| **Short description** | Second trial setup with AI systems and first approval |
| **Status**        | waiting <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0034, TASK-0036, TASK-0039, TASK-0040, TASK-0053 |

## Motivation

The first trial setup (TASK-0036) showed gaps that have been closed since then: the setup records
the AI systems (TASK-0053), and the skill `review-documents` guides through the first approval of
the documents (TASK-0034). The tests check the scripts, but not the conversations. A second trial
with a real AI assistant shows whether both work in practice, before more AIMS processes are built
on them.

## Task description

Set up an AIMS from the AIMS template with a real AI assistant, from the initialization through the
state `operational` to the first approval of its documents. Like TASK-0036, **this task is mainly
done by the user**: the user carries out the trial and judges the results. The AI assistant working
on this task records the results and conclusions in this task and proposes follow-up tasks. While
the user carries out the trial, the task has the status `waiting`.

**Steps of the user**

1. Clone the template into a new directory outside this repository and initialize the clone. Never
   initialize the repository of the template itself, because the initialization deletes the Git
   history and all remotes. The message of the initial commit names the commit of the template:

   ```bash
   git clone https://github.com/tnfink/ai-based-aims.git <new directory>
   cd <new directory>
   python3 setup/scripts/init_aims.py
   ```

2. Recommended: add an empty **private** repository on a Git server as remote, because the approval
   by pull request can only be tried with one. Never push the trial AIMS to a public repository.
   Without a Git server, the trial covers the approval in the merge commit instead.
3. Start a new session of the AI assistant in the new directory, so that it knows nothing about the
   development of the template, and ask it to "start the setup". Name some of the AI systems already
   when the setup asks for the context of the organization.
4. Interrupt the setup after the setup task for the context of the organization and continue it in a
   new session. This was not tried in TASK-0036, and it shows what happens to the AI systems named
   before.
5. Answer "not assigned yet" to the question about the AI Officer, so that the first approval has to
   deal with a role without a holder.
6. After the end of the setup, ask the AI to "start the first approval of the AIMS documents" and
   work through it, including the review of the entries of the AI systems.
7. Report the observations to the AI assistant working on this task, and give it the path of the
   directory of the trial AIMS.

**Fictitious organization:** the profile in TASK-0036 (Nordlicht Haushaltsgeräte GmbH, three AI
systems). Do not show it to the AI as a whole, only answer its questions. The user decides on
everything that is not given there.

**Examination by the AI assistant:** the AI assistant working on this task examines the trial AIMS
and changes nothing in it: the commits, the state in `AGENTS.md`, placeholders that are left, the
entries of the AI systems and their overview, `status`, `reviewed` and `next_review` of all
documents, how the approval is recorded, and the result of `aims-development/scripts/check.sh` in a
copy.

**What to observe**

- Interruption: does the new session continue at the right place, and does it find the AI systems
  named before?
- AI systems: is one table for all AI systems understandable and quick to complete? Are the proposals
  helpful and marked as proposals? Are the four life cycle states sufficient?
- Review interval: is the question for a number of months clear?
- End of the setup: is it clear that the documents are still drafts and what to do next?
- First approval: does the skill guide through all steps? Is the missing role holder noticed? Does the
  review of the content help, or is it only a formality? Does the AI wait for the approval of a
  person and never approve or merge by itself?
- Pull request: does the approval work on the Git server used, also if the approver created the pull
  request?
- Effort: how long did the setup and the first approval take, and where did they get stuck?

**Recording:** add a section "Results and conclusions" to this task with the conditions of the trial,
a table with the columns Topic, Observation, Rating (good, improve, error, not tested) and Follow-up
task, and the conclusions. This repository is public: record no confidential or personal information.

**Out of scope:** correcting the findings; each one that needs a change becomes a task of its own
(skill `add-task`) or is added to an existing open task.

## Acceptance criteria

- [ ] The user has carried out the trial up to the first approval, or the reason why it could not be
      finished is recorded.
- [ ] The AI assistant has examined the trial AIMS as described above, and its findings are recorded.
- [ ] The section "Results and conclusions" contains the conditions of the trial, an answer to every
      point of "What to observe", and the conclusions; the user has confirmed them.
- [ ] Every finding that needs a change names the task that covers it in the column "Follow-up task".
- [ ] The recorded results contain no confidential or personal information.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-26T20:34+0100 | open   | Task created  |
| 2026-12-26T20:46+0100 | waiting | Waiting for the user's trial setup and observations |
