# TASK-0039: Setup of an AIMS without a Git server

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0039 |
| **Short description** | Setup of an AIMS without a Git server |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0017, TASK-0032 |

## Motivation

In the trial setup (TASK-0036), the organization had no Git server: the AIMS is stored only on
the notebook of the AI Officer. The setup does not provide for this answer: `SETUP-03` asks for
the name and URL of the Git server and offers no alternative, and the policy, `AGENTS.md` and
the starter documents require pull requests. The AI adapted them by hand and did it well, but
every AI would have to work this out anew, with a different result each time, and no test
covers it.

## Task description

- **Regular answer:** `SETUP-03` offers "no Git server" as a regular answer to the question about
  the Git server and asks what is needed instead: where the repository is stored, who has access,
  and how and how often it is backed up.
- **Prepared texts:** the setup provides the texts for an AIMS without a Git server, at least for:
  - storage, access and protection (policy "Control of documented information", sections 2, 6
    and 7, and its overview table),
  - changes and approval without pull requests (sections 4, 5 and 8). In the trial, changes are
    made in a branch and merged with `git merge --no-ff` after the approval; the merge commit
    names the approver, their role and the date,
  - the rules for the AI in `AGENTS.md` (section "Operating the AIMS"): never merge without this
    approval and never invent it,
  - the starter documents `doc/architecture.md`, `doc/context.md` and
    `doc/qualityobjectives.md`, and `README.md`, which tells the user to clone the repository.
- **Form:** propose to the user how the texts are provided (e.g. alternative texts in `setup/`
  that `setup_aims.py` inserts) and let the user decide. The changes are made by a script
  (`doc/architecture.md`, topic 4), and no texts for the other case are left in the AIMS.
- **Reference:** the section "Texts of the trial AIMS" below contains the most important texts the
  AI wrote in the trial. They are a starting point, not a decision.
- **Other tasks:** check whether open tasks require a Git server (e.g. TASK-0034, first approval
  by pull request) and adapt them.
- Out of scope: moving an operational AIMS to or from a Git server.

## Acceptance criteria

- [x] `SETUP-03` offers the answer "no Git server" with the questions it needs; the form of the
      prepared texts is agreed with the user and recorded in `doc/architecture.md`.
- [x] A test sets up an AIMS without a Git server up to the state `operational`: the policy,
      `AGENTS.md`, `README.md` and the starter documents contain the prepared texts and no rule
      that needs a Git server or pull requests, and `scripts/check.sh` passes.
- [x] The test of the setup with a Git server still passes, and its result contains no text for an
      AIMS without a Git server.
- [x] Open tasks that require a Git server are adapted.
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 7.5).
- [x] `scripts/check.sh` passes.

## Texts of the trial AIMS

From the commit "SETUP-03: Management of documented information" of the trial AIMS (TASK-0036),
which does not exist any more. The storage place, the backup and the access are answers of the
user and differ per organization. In the documents, "AI Officer" is linked to the role catalog.

**Policy "Control of documented information", rows of the overview table**

```markdown
| Storage | Local Git repository on the notebook of the AI Officer, without a Git server | [2](#2-documents-are-markdown-files-in-git) |
| Changes | In a branch that is merged after the approval; minor changes and changes of documents that need no approval directly on the main branch | [4](#4-creating-and-changing-documents) |
| Approval | By a person in one of the roles in `approvers`, recorded in the merge commit | [5](#5-review-and-approval) |
| People without access to the repository | PDF export on request from the AI Officer | [6](#6-availability-and-distribution) |
| Backup | Weekly, to an encrypted external drive or company storage, kept separately from the notebook | [7](#7-protection) |
```

**Policy, sections 2 and 4 to 8**

```markdown
- The repository is stored only on the notebook of the AI Officer; the
  organization uses no Git server for it. The main branch of this repository is the only valid
  version of the AIMS; copies (e.g. exports or printouts) are for information only.

- **Documents that need approval** (`approval: yes`): new documents and changes of their
  meaning are made in a separate branch and merged into the main branch after their approval
  (section 5). The commit messages explain the reason for the change.

- Documents with `approval: yes` take effect only after a person in one of the roles listed in
  `approvers` has approved the changes in the branch and the AI Officer has merged the branch
  into the main branch. The merge is always a separate merge commit (`git merge --no-ff`), and
  its message names the approver, their role and the date of the approval; it is the record of
  the approval.
- An approver without access to the repository gets the proposed changes from the AI Officer,
  e.g. as a PDF export.
- Minor changes and changes of documents with `approval: no` are committed directly to the main
  branch. Git does not enforce the approval and cannot tell a minor change from other changes;
  the authors are responsible for following this policy, and the Git history makes every direct
  change traceable.

- Only the AI Officer has access to the AIMS repository and finds every document there, also
  through the requirements map and the index `AGENTS.md`.

- The access control of the notebook protects the confidentiality of the documents: a personal
  user account with a password, to which only the AI Officer has access, and full disk
  encryption.
- Backups protect the documents against loss: the AI Officer backs up the complete repository,
  including its Git history, every week to an encrypted external drive or company storage. The
  backup is kept separately from the notebook.
```

Section 8: withdrawal and deletion of a document with `approval: yes` "are made in a branch and
approved".

**`AGENTS.md`, conventions of the AIMS documents**

```markdown
- Documents that need approval (`approval: yes`): make new documents, changes of their meaning
  and reviews in a branch. There is no Git server and there are no pull requests: after a
  person in one of the roles in `approvers` has approved the changes, merge the branch into the
  main branch with `git merge --no-ff` and name the approver, their role and the date of the
  approval in the message of the merge commit. Never merge without this approval, and never
  invent it: ask the user who approved the changes and when.
```

**Documents in `doc/`**

- `architecture.md`, topic 8: "The AIMS is read as Markdown files in the local repository on the
  notebook of the AI Officer; other people get PDF exports. There is no Git server."
- `architecture.md`, topic 9: "Every change is a commit; changes that need approval are made in a
  branch and merged after the approval, which the merge commit records."
- `context.md`: "The AIMS is stored only on the notebook of the AI Officer, without a Git server.
  Access control, backups and approvals follow the policy Control of documented information."
- `qualityobjectives.md`, Security: "Every access is authorized and every change recorded, by Git
  and the access control of the notebook."

**Not adapted in the trial:** `README.md` still told the user to clone the repository.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:08+0100 | open   | Task created  |
| 2026-12-25T17:23+0100 | in-work | Implementation started |
| 2026-12-25T17:23+0100 | waiting | Waiting for the user's decisions on the form of the prepared texts and on the approval without a Git server |
| 2026-12-25T17:25+0100 | in-work | User decisions, 2026-12-25: replacement passages in setup/, approval in the merge commit |
| 2026-12-25T17:29+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
