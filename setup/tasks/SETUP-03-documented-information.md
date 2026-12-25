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

1. Which Git server hosts the AIMS, and what is its URL?
   *Proposal:* none, this must be answered, e.g. "GitLab of Example Ltd" and
   `https://git.example.com`.
2. How often are the documents reviewed?
   *Proposal:* every 12 months
3. How long are records kept if nothing else is defined?
   *Proposal:* 3 years; longer if legal or contractual requirements demand it.
4. How do people without access to the Git server get the documents they need?
   *Proposal:* PDF export on request from the AI Officer

## Steps

Fill in every answer as the user gave it. The answers are parts of sentences, so leave out a
period at the end:

```bash
python3 setup/scripts/setup_aims.py set git_server "<name of the Git server>"
python3 setup/scripts/setup_aims.py set git_server_url "<URL>"
python3 setup/scripts/setup_aims.py set review_interval "<review interval>"
python3 setup/scripts/setup_aims.py set retention_period "<retention period>"
python3 setup/scripts/setup_aims.py set document_copies "<way to get the documents>"
```

## Documents tailored

- `policy/control-of-documented-information.md`: the overview table and the sections 2, 5, 6
  and 8

## Completion check

- The policy contains no `TO-BE-SET(...)` any more.
- Show the user the overview table of the policy and ask whether the other rules in it, e.g.
  changes and approval by pull request, fit the organization. Collect requested changes of
  the rules and make them, in the text and in the table, before the confirmation.
