---
name: add-exception
description: Record an exception from the AI policy or another rule of the AIMS and have it approved. Use when the user asks for an exception, a deviation, an exemption or a waiver from a rule, or wants to do something that a rule of the AIMS does not allow. To extend or end an exception, use review-documents instead.
---

# add-exception

Creates an entry in `registers/exceptions/` with the user. The rules are in `policy/ai-policy.md`,
section 6. Not possible before the AIMS is `operational` (key `aims_state` in `AGENTS.md`), because
documents cannot be approved before.

**An exception applies only after its approval.** Never approve one yourself, and never tell the user
that they may already deviate from the rule.

## 1. Read first

- `templates/registers/exception.md`: the keys and sections of an entry with their explanations.
- The rule the user wants to deviate from.
- `reports/exceptions.md`: the existing exceptions. If there is already one for the same case, use the
  skill `review-documents` to extend it instead.

Exceptions from legal requirements are not possible. If the rule implements one, e.g. on data
protection, tell the user and do not create the entry. If you are not sure, ask who can clarify it.

## 2. Ask the user

Ask for everything that the user has not said yet, in one message:

- which rule the exception deviates from; look up the ID and the section of the document yourself
- for whom it applies, e.g. a department
- which AI systems of `reports/ai-systems.md` it concerns, if any
- the first and the last day; the first day is today or later and leaves enough time for the approval
- the reason: why the rule cannot be followed
- the conditions that must be kept meanwhile, e.g. which data may not be used
- which function is responsible for keeping the conditions
- whether the AI Officer needs the exception: then top management approves it

Never invent an answer, and never write names of persons or confidential information into the entry: the
Git history keeps them permanently.

## 3. Create the entry

1. The working tree must be clean and the main branch up to date. Create the branch of the approval, e.g.
   `exception-<short-name>`, so that a refused exception never gets into the main branch.
2. Create the entry; the script prints its path:

   ```bash
   python3 scripts/registers.py new exception --title "<name>" --rule "<ID>, section <title>" \
       --applies-to "<for whom>" --ai-systems "<ID>, <ID>" --start <YYYY-MM-DD> --end <YYYY-MM-DD> \
       --responsible "<function>" --approvers "AI Officer"
   ```

   Leave out `--ai-systems` if the exception concerns none. Use `--approvers "Top management"` if the AI
   Officer needs the exception.
3. Replace "Not known yet." in the sections "Reason" and "Conditions" by the answers of the user; write
   "None." if there are no conditions. Both must be complete, because the approver decides on them.
4. Update the overview and check the entry:

   ```bash
   python3 scripts/reports.py
   python3 scripts/registers.py check
   ```

## 4. Have it approved

Show the user the entry. After their confirmation, continue in the same branch with the skill
`review-documents`, step 4 (review, commit, approval, merge) and its section on exceptions. Tell the
user that the exception applies only after the merge and from its start date on.
