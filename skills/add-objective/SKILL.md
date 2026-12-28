---
name: add-objective
description: Define an AI objective of the organization and have it approved. Use when the user asks to add, define, propose or plan AI objectives, goals or targets for the AIMS or for the responsible development or use of AI. To evaluate, extend, finish or drop an objective, use review-documents instead.
---

# add-objective

Creates an entry in `registers/objectives/` with the user. The rules are in `policy/ai-policy.md`,
section 4. Not possible before the AIMS is `operational` (key `aims_state` in `AGENTS.md`), because
documents cannot be approved before.

Few good objectives are better than many: propose one to three at a time. Never invent facts, values or
commitments of the organization; mark what you propose as a proposal.

## 1. Read first

- `policy/ai-policy.md`, sections 1, 2 and 4: the goals, the principles and the rules for objectives.
- `reports/objectives.md` and `reports/ai-systems.md`: the existing objectives and the AI systems.
- `python3 scripts/issues.py list open`: an open issue can contain ideas for objectives, e.g. from the
  setup.
- `templates/registers/objective.md`: the keys and sections of an entry with their explanations.
- If the user has no ideas or wants examples: [`examples.md`](examples.md). Choose examples that fit the
  AI systems and the policy, and adapt them.

## 2. Work out the objective with the user

Ask for everything that the user has not said yet, in one message, with a proposal for each point:

- the target: what is to be achieved, and by which value this can be recognized
- the goal or principle of the AI policy it serves
- the area: the development of AI systems, their use, or the AIMS itself
- which AI systems it concerns, if not all
- the measures and the resources they need
- the due date and the responsible function
- how the result is evaluated, and where the values come from

Check the objective before you create it, and tell the user what does not fit:

- It serves a goal or principle and does not contradict the other principles.
- It takes the requirements that apply into account, e.g. laws and contracts
  (`policy/context-of-the-organization.md`, section 4).
- It is measurable. "Improve the quality of the answers" is not; "at most 5 of 100 checked answers are
  wrong" is. If measuring is not practicable, it says how the result can be recognized.
- The responsible function can influence the result, and the resources are realistic.

Never write names of persons or confidential information into the entry: the Git history keeps them
permanently.

## 3. Create the entry

1. The working tree must be clean and the main branch up to date. Create the branch of the approval, e.g.
   `objective-<short-name>`; several objectives can share one.
2. Create the entry; the script prints its path:

   ```bash
   python3 scripts/registers.py new objective --title "<name>" --goal "<goal or principle>" \
       --area <development|use|AIMS> --ai-systems "<ID>, <ID>" --due <YYYY-MM-DD> \
       --responsible "<function>"
   ```

   Leave out `--ai-systems` if the objective concerns none or all of them.
3. Replace "Not known yet." in all sections by the answers of the user. They must be complete, because
   top management decides on them. The table of the evaluations stays empty.
4. Update the overview and check the entry:

   ```bash
   python3 scripts/reports.py
   python3 scripts/registers.py check
   ```

## 4. Have it approved

Show the user the entry. After their confirmation, continue in the same branch with the skill
`review-documents`, step 4 (review, commit, approval by top management, merge) and its section on AI
objectives. The objective is in force only after the merge.

Afterwards, remind the user that the AI Officer informs the people concerned in the way described in
section 7 of the AI policy. If an issue asked for the objectives and its acceptance criteria are
fulfilled, tick them and set it to `done` with `python3 scripts/issues.py status`.
