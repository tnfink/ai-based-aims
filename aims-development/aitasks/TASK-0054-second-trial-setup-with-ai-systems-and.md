# TASK-0054: Second trial setup with AI systems and first approval

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0054 |
| **Short description** | Second trial setup with AI systems and first approval |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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

- [x] The user has carried out the trial up to the first approval, or the reason why it could not be
      finished is recorded.
- [x] The AI assistant has examined the trial AIMS as described above, and its findings are recorded.
- [x] The section "Results and conclusions" contains the conditions of the trial, an answer to every
      point of "What to observe", and the conclusions; the user has confirmed them.
- [x] Every finding that needs a change names the task that covers it in the column "Follow-up task".
- [x] The recorded results contain no confidential or personal information.

## Results and conclusions

*From the examination of the trial AIMS by the AI assistant and the report of the user; confirmed
by the user on 2026-12-28.*

**Conditions:** 2026-12-28; content of the template at `45f708c` (concluded from the time of the
initialization and a comparison of files); Claude Code with Claude Opus 5.6 (according to the
commits); macOS; GitLab as Git server

**Observations**

| Topic | Observation | Rating (good, improve, error, not tested) | Follow-up task |
|-------|-------------|-------------------------------------------|----------------|
| Overall | User: all steps were done and "it worked fine". The state is `operational`, no placeholder is left, `setup/` is removed, nothing is uncommitted, and all parts of `check.sh` pass in a copy | good | none |
| Interruption | The user interrupted the setup; the new session continued at the correct point. All AI systems named in the context document are in the register | good | none |
| AI systems: table | "Well understandable" (user). Four entries with a correct overview | good | none |
| AI systems: life cycle states | Only `operation` and `planned` were used; the user reported no problem. This does not show whether four states are sufficient | not tested | TASK-0046 |
| AI systems: completeness | The description of the organization names three uses of AI, the register has a fourth AI system. Neither the setup nor the first approval noticed it | improve | TASK-0056 |
| Review interval | Set to 12 months, and all dates of the next review are calculated correctly; the user reported no problem with the question | good | none |
| End of the setup | The first approval started about two minutes after the end of the setup | good | none |
| First approval: steps | Entries of the AI systems reviewed directly on the main branch, then one branch and one merge request for the four other documents; the merged branch is deleted | good | none |
| First approval: role without holder | The AI Officer was named during the setup, so the case did not occur | not tested | none |
| First approval: review of the content | Not only a formality: it clarified two passages that come from the template | improve (template) | TASK-0056 |
| First approval: missing information | Three entries became `active` with "Not known yet." for the intended use, the data and the suppliers, two of them for AI systems in operation | improve | TASK-0056 |
| First approval: only persons approve | One entry stayed a draft, because the responsible person had not reviewed it. The user approved the merge request | good | none |
| Change of the approvers | The merge request added a role to the approvers of two documents and was also their approval; the policy does not say whether the old or the new approvers decide | improve | TASK-0056 |
| Merge request | The user created it in the web interface of GitLab and approved it there: the approval works if the approver created the merge request | good | none |
| Checks on the Git server | The template contains automatic checks only for GitHub, so nothing checked the merge request on GitLab | improve | TASK-0057 |
| Problems found | An entry says that applicants are not told about the use of AI, the context document lists transparency for them as addressed. The AIMS has no place to track such a problem | improve | TASK-0049 |
| Template version | The message of the initial commit did not name the commit of the template yet; corrected in `9b1c9cb` during the trial, after the initialization | improve | none (done) |
| Effort | About 29 minutes from the initialization (11:40) to the end of the setup (12:09), about 10 more until the approval was merged (12:18) | good | none |

**Conclusions**

- The way from the clone to approved documents works with a real AI assistant and a real Git server,
  also after an interruption.
- The review before the first approval is useful: it found errors of the template.
- The AI should point out missing information and contradictions between documents more clearly.
- An AIMS on GitLab needs automatic checks of its own.
- The first approval with a role without a holder has not been tried with a real AI assistant.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-26T20:34+0100 | open   | Task created  |
| 2026-12-26T20:46+0100 | waiting | Waiting for the user's trial setup and observations |
| 2026-12-28T12:34+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
