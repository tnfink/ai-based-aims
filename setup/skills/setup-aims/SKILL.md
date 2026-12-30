---
name: setup-aims
description: Set up the AIMS with the organization, one setup task after the other. Use when the user asks to start, continue or finish the setup of the AIMS and the state in AGENTS.md is initialized or in-setup.
---

# setup-aims

Works through the setup tasks in `setup/tasks/` with the user, until the AIMS is operational.
Changes are made by scripts or AIMS skills; edit files directly only where a setup task
describes it. The script `setup/scripts/setup_aims.py` is called `setup_aims.py` below.

## 1. Check the start

- The key `aims_state` of `AGENTS.md` must be `initialized` or `in-setup`. In the state
  `template-development`, stop: the user must first create an AIMS with
  `setup/scripts/init_aims.py` (see `setup/README.md`).
- `git status` must show no uncommitted changes, except those of an interrupted setup task.
  Ask the user what to do with other changes.

## 2. Repeat for every setup task

1. Run `python3 setup/scripts/setup_aims.py next`. It shows the next open setup task; the
   first call also switches the state to `in-setup`. If the setup was interrupted, it
   continues at the right place.
2. Explain the purpose briefly and ask the questions of the task, all in one message unless
   the setup task defines several rounds. Propose answers where the task gives them. Never
   invent an answer, and keep the user's answers as given.
3. Follow the steps of the task. If a script reports an error, nothing was changed: explain
   the error and ask for a corrected answer.
4. Do the completion check of the task and show the user the result (e.g. with `git diff`).
   Ask the user to confirm it. If the user wants a change, go back to step 2.
5. After the confirmation, run `python3 setup/scripts/setup_aims.py done <ID>` and commit all
   changes of this task in one commit, with the message `<ID>: <short description>`.

For the final setup task, follow its steps instead of 4 and 5: `finish` completes it.

## 3. Report

Tell the user that the AIMS is operational: it is set up and in use, which does not mean that
it conforms to ISO/IEC 42001. `iso42001-map.md` shows which requirements are still open.
Its documents are still drafts; offer to start the first approval with the skill
`skills/review-aims-documents/SKILL.md`.
