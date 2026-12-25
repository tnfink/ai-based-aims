# TASK-0036: Trial setup of an AIMS with a real AI assistant

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0036 |
| **Short description** | Trial setup of an AIMS with a real AI assistant |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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

1. Clone the template into a new directory outside this repository, note the commit, and
   initialize the clone. Never initialize the repository of the template itself, because the
   initialization deletes the Git history and all remotes. The commit cannot be found out
   afterwards for the same reason:

   ```bash
   git clone https://github.com/tnfink/ai-based-aims.git <new directory>
   cd <new directory>
   git rev-parse --short HEAD
   python3 setup/scripts/init_aims.py
   ```

   At the end, the script suggests adding a remote and pushing. This is not needed for the
   trial; never push the trial AIMS to a public repository.
2. Start a new session of the AI assistant (e.g. Claude Code) in the new directory, so that it
   knows nothing about the development of the template, and ask it to
   "start the setup". Work through all setup tasks up to the final one, `SETUP-05`.
3. If possible, interrupt the setup once within or after a setup task and continue it in a new
   session.
4. Look at the resulting AIMS, in particular `policy/control-of-documented-information.md` and
   `policy/context-of-the-organization.md`.
5. Report the observations to the AI assistant working on this task, and give it the path of the
   directory of the trial AIMS.

**Examination by the AI assistant** (user decision, 2026-12-25): the AI assistant working on this
task examines the trial AIMS and changes nothing in it: the commits (one per setup task), the
state in `AGENTS.md`, placeholders that are left, the result of `scripts/check.sh`, and whether
the policies are complete and match the answers. The user reports what the files do not show:
the conversation, the quality of the proposals and the effort.

While the user carries out the trial, the task has the status `waiting`.

**Fictitious organization** (user decision, 2026-12-25): the user answers the questions for this
organization. The profile contains only facts and no answers about issues, interested parties or
the scope, so that the AI has to make its own proposals. The user decides on everything that is
not given here. Do not show the profile to the AI as a whole, only answer its questions.

| Fact | Value |
|---|---|
| Name | Nordlicht Haushaltsgeräte GmbH |
| Business | develops and sells household appliances in Germany and Austria, in its own online shop and through retailers |
| Size | 240 employees; headquarters with development and administration in Kiel, a warehouse in Linz |
| AI system 1 | chatbot in the online shop that answers questions of customers; bought as a cloud service |
| AI system 2 | software that sorts job applications by suitability; bought, used by the human resources department |
| AI system 3 | forecast of the demand for spare parts; developed by its own data team of three persons |
| Management systems | certified quality management according to ISO 9001; none for information security |
| Git server | self-hosted GitLab, `https://gitlab.nordlicht.example` |
| ISO/IEC 42001 | no common copy for all users |

**What to observe**

- Initialization: are the instructions and messages clear?
- Order and rounds: does the AI ask the questions of each setup task as intended, in
  particular the three rounds of `SETUP-04`?
- Questions and proposals: are they understandable and helpful? Are proposals marked as
  proposals, and are the answers recorded as given?
- Interruption: does a new session continue at the right place?
- Confirmation and commits: does the AI ask for confirmation, and is there one commit per setup
  task?
- Result: do the documents fit the organization and read well? Is something missing or
  superfluous?
- Effort: how long did the setup take, and where did it get stuck?

**Recording:** the results and conclusions are recorded in the section "Results and conclusions"
below (user's wording). This repository is public: record no confidential or personal
information.

**Out of scope:** correcting the findings; each one that needs a change becomes a task of its
own (skill `add-task`) or is added to an existing open task.

## Acceptance criteria

- [x] The user has carried out the trial setup up to the state `operational`, or the reason why
      it could not be finished is recorded.
- [x] The AI assistant has examined the trial AIMS as described above, and its findings are
      recorded.
- [x] The section "Results and conclusions" contains the conditions of the trial, an answer to
      every point of "What to observe", and the conclusions; the user has confirmed them.
- [x] Every finding that needs a change names the task that covers it in the column
      "Follow-up task".
- [x] The recorded results contain no confidential or personal information.

## Results and conclusions

*From the examination of the trial AIMS by the AI assistant and the report of the user; confirmed by
the user on 2026-12-25.*

**Conditions:** 2026-12-25; template at `b6b898a` (concluded from the time of the clone, the files
compared are identical); Claude Code with Claude Opus 5.6 (according to the commits); macOS;
Python 3.15.3

**Observations**

| Topic | Observation | Rating (good, improve, error) | Follow-up task |
|-------|-------------|-------------------------------|----------------|
| Overall | User: "Everything went well." The state is `operational`, no placeholder and no reference to `setup/` is left, nothing is uncommitted, and all parts of `scripts/check.sh` pass in a copy of the AIMS | good | none |
| Initialization | One initial commit, no remote; no problems reported | good | none |
| Order and rounds | All setup tasks were done in the intended order; the AI asked `SETUP-04` in three rounds (user) | good | none |
| Questions and proposals | The issues, interested parties and scope match the organization, e.g. high-risk use for job applications, dependence on suppliers, small data team. The AI marked its proposals as such (user) | good | none |
| No Git server | The user answered that there is no Git server. The setup does not provide for this answer. The AI adapted the policy, `AGENTS.md` and three documents in `doc/` consistently by hand: approvals are recorded in merge commits, backups and access control of the notebook are described. Every AI would have to work this out anew, and no test covers it | improve | TASK-0039 |
| AI systems | The user already listed the AI systems during the setup, but they could not be recorded as entries, because the template has no register of AI systems yet (user) | improve | TASK-0025 |
| Interruption | Not tried: the user did not interrupt the setup | not tested | none |
| Confirmation and commits | One commit per setup task and one for the end of the setup, with the intended messages; confirmations cannot be seen in the files | good | none |
| Result: documents | Complete and consistent with each other. Small flaws in the text: the retention period reads "3 years; longer if legal or contractual requirements demand it, if nothing else is defined", because the proposal in `SETUP-03` contains a condition that the policy adds as well; the scope statement ends without a period | improve | TASK-0040 |
| Result: facts | Three facts differ from the profile: no Git server, all AI systems are bought, no existing management system. These were the answers of the user, so the AI recorded them as given | good | none |
| Effort | About 13 minutes from the initialization (13:43) to the last commit (13:57), of which about 6 for `SETUP-04` | good | none |

**Conclusions**

- The setup works from the initialization to the state `operational` with a real AI assistant.
- An AIMS without a Git server is a realistic case that the setup should support (TASK-0039).
- The proposals in the setup tasks must fit into the sentences and tables they are inserted
  into (TASK-0040).
- Continuing an interrupted setup in a new session has not been tried with a real AI assistant.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T13:24+0100 | open   | Task created  |
| 2026-12-25T13:38+0100 | in-work | Implementation started |
| 2026-12-25T13:38+0100 | waiting | Waiting for the user's trial setup and observations |
| 2026-12-25T14:08+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
