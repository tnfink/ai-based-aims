# SETUP-03: Management of documented information

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-03 |
| **Short description** | Management of documented information |
| **Status**            | open |

## Purpose

The policy "Control of documented information" defines how the documents of the AIMS are
created, changed, reviewed, approved and kept. Every later document depends on it, so it is
adapted to the organization first. The policy can change later with the processes of the
organization, like every other document.

## Questions

1. Which Git server hosts the AIMS, and what is its URL? "No Git server" is a regular answer.
   *Proposal:* none, this must be answered, e.g. "GitLab of Example Ltd" and
   `https://git.example.com`.

   Without a Git server, answer these questions instead:
   - Where is the repository stored? *Example:* the notebook of the AI Officer
   - Who has access, and how is it protected? *Example:* only the AI Officer, with a personal
     password and full disk encryption
   - How and how often is it backed up? *Example:* every week to an encrypted external drive that
     is kept separately from the notebook
2. After how many months at the latest is a document reviewed again?
   *Proposal:* 12. A script calculates the review dates from it, so the answer is a whole number of
   months, e.g. 24 for two years.
3. How long are records kept if nothing else is defined?
   *Proposal:* 3 years
4. How do people without access to the repository get the documents they need?
   *Proposal:* PDF export on request from the AI Officer
5. Only if question 1 was answered with a Git server other than GitHub (e.g. GitLab), ask after the
   other answers: shall an AI task be created to set up automatic checks on this server? They check
   every change of the AIMS, so that errors are found before a change is merged. The AIMS already
   contains these checks for GitHub. The task is carried out later, when the AIMS is operational.
   *Proposal:* yes

## Steps

Fill in every answer as the user gave it. The answers are parts of sentences, so leave out a
period at the end.

With a Git server:

```bash
python3 setup/scripts/setup_aims.py set git_server "<name of the Git server>"
python3 setup/scripts/setup_aims.py set git_server_url "<URL>"
```

Without a Git server; the first command replaces all texts on the Git server and pull requests:

```bash
python3 setup/scripts/setup_aims.py no-git-server
python3 setup/scripts/setup_aims.py set storage_place "<where the repository is stored>"
python3 setup/scripts/setup_aims.py set repository_access "<who has access, and protection>"
python3 setup/scripts/setup_aims.py set repository_backup "<how and how often>"
```

In both cases:

```bash
python3 setup/scripts/setup_aims.py set review_interval_months "<number of months>"
python3 setup/scripts/setup_aims.py set retention_period "<retention period>"
python3 setup/scripts/setup_aims.py set document_copies "<way to get the documents>"
```

If the user wants the AI task for the automatic checks, create it with the prepared text:

```bash
aims-development/scripts/tasks.sh new "Automatic checks on <name of the Git server>" --body setup/automatic-checks-task.md
```

Do not implement it now. It belongs to the commit of this setup task.

## Documents tailored

- `policy/control-of-documented-information.md`: the overview table, the sections 2, 6 and 8, and
  the key `review_interval_months` in the front matter
- Without a Git server, also the sections 4 and 7 of the policy, `AGENTS.md`, `README.md`,
  `aims-development/doc/architecture.md`, `aims-development/doc/context.md` and
  `aims-development/doc/qualityobjectives.md`
- If the user wants automatic checks on another Git server, a new AI task in
  `aims-development/aitasks/`

## Completion check

- The policy contains no `TO-BE-SET(...)` any more.
- Show the user the overview table of the policy and ask whether the other rules in it, e.g.
  how changes are made and approved, fit the organization. Collect requested changes of
  the rules and make them, in the text and in the table, before the confirmation.
- If an AI task was created, `aims-development/scripts/tasks.sh check` passes. Tell the user its ID.
- Without a Git server, explain how an approval is recorded: the message of the merge commit names
  the approver, their role and the date, and stays in the Git history permanently.
