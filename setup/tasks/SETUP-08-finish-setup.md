# SETUP-08: Finish the setup

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-08 |
| **Short description** | Finish the setup |
| **Status**            | open |

## Purpose

The AIMS is checked and becomes operational. Everything used only for the setup is removed: the
directory `setup/` and the sections "Setup of the AIMS" in `AGENTS.md` and `README.md`. The
setup tasks remain in the Git history. An operational AIMS cannot go back to the setup.

## Questions

1. After the check of step 1: may the setup be finished and `setup/` be removed?

## Steps

1. Run `python3 setup/scripts/setup_aims.py finish --check`. It checks that everything is
   committed, all other setup tasks are done, no placeholder is left and the requirements map
   is consistent. Show the user the findings and correct them with the user first.
2. Ask the question. Only after the user agrees, run
   `python3 setup/scripts/setup_aims.py finish`.
3. If its last check fails, `setup/` is still there; follow the instructions of the message.
4. Run `aims-development/scripts/check.sh`, show the user the result, and commit all changes
   with the message `Finish the setup of the AIMS`.
5. Tell the user that the documents are still drafts: they take effect with the first approval. To
   start it, the user asks the AI to "start the first approval of the AIMS documents" (skill
   `review-aims-documents`). Offer to start it now.
6. Run `aims-development/scripts/tasks.sh list open`. If it lists AI tasks, name them and tell the
   user that the AI carries them out when asked, e.g. "implement TASK-0001".
7. Run `python3 scripts/issues.py list open`. Name the open issues, in particular the one on the AI
   objectives: the organization can define them after the first approval; the user asks the AI to "define
   our AI objectives" (skill `add-objective`). Also name the ones on the impacts and on the
   AI risks: afterwards, the user asks the AI to "assess the impacts of our AI systems" (skill
   `assess-impacts`), then to "assess our AI risks" (skill `manage-risks`), and finally to "create the
   statement of applicability" (skill `select-controls`), which stays a draft until then.

## Documents tailored

- `AGENTS.md`: the state `operational`, without the section "Setup of the AIMS"
- `README.md`: without the section "Setup of the AIMS"

## Completion check

- `aims-development/scripts/check.sh` passes, and `setup/` does not exist any more.
