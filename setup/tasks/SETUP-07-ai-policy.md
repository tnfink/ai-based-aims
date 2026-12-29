# SETUP-07: AI policy

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-07 |
| **Short description** | AI policy |
| **Status**            | open |

## Purpose

The AI policy states what the organization wants to achieve with AI and which principles it follows.
Top management approves it, and the AI objectives, the assessment of the risks and the rules for the
use of AI are based on it (ISO/IEC 42001, chapter 5.2).

## Questions

Read `policy/ai-policy.md`, `policy/context-of-the-organization.md` and `reports/ai-systems.md`
first, and derive your proposals from them. Show the user the six principles of section 2 with
question 2.

1. What does the organization want to achieve with AI?
   *Proposal:* two or three sentences or a short list that fit the business of the organization and
   its AI systems, e.g. "answer questions of customers faster"
2. Do the six principles fit the organization? Which ones have to be changed, added or left out?
   *Proposal:* all six unchanged. Point out principles that the known facts contradict, e.g. an AI
   system about which the persons affected are not informed.
3. Which other policies of the organization does AI affect, and how? "None" is a regular answer.
   *Examples:* information security, data protection, quality, purchasing, human resources
   *Proposal:* the policies and management systems named in the context of the organization
4. How do the employees and the interested parties get the AI policy?
   *Proposal:* the AI Officer informs the employees after every approval; others receive it on
   request from the AI Officer
5. Which objectives does the organization already have in mind for its use of AI? Ideas are enough;
   "none yet" is a regular answer. The objectives are defined after the first approval.
   *Example:* "at most 5 of 100 answers of the support chat are wrong"

## Steps

Write the texts and table rows to temporary files (UTF-8) outside the repository:

- **Goals** (`ai_goals`): complete sentences with a period at the end, or a list.
- **Other policies** (`other_policies`): table rows without a header and without a period at the end
  of a cell; write `|` within a cell as `\|`. For the answer "none", use the second row.

  ```text
  | <policy> | <how AI affects it, or it affects the use of AI> | <which policy regulates what> |
  | None at present | - | - |
  ```

- **Communication** (`ai_policy_communication`): a list with one line per group:

  ```text
  - Employees: <how they are informed>
  - Interested parties: <how they get the policy>
  ```

```bash
python3 setup/scripts/setup_aims.py set ai_goals --file <file>
python3 setup/scripts/setup_aims.py set other_policies --file <file>
python3 setup/scripts/setup_aims.py set ai_policy_communication --file <file>
```

**Objectives:** always create an issue, so that the objectives are not forgotten. Copy
`setup/objectives-issue.md` to a temporary file outside the repository and replace the line `<ideas>` by
a list with the ideas of the answer, or by `None yet.` Do not create an objective.

```bash
python3 scripts/issues.py new "Define the AI objectives" --responsible "AI Officer" --body <file>
```

**Impacts, risks and controls:** always create the issues for the impact assessments, for the assessment of the
risks and for the statement of applicability, too, in this order. Do not ask for impacts, risks or controls and
do not record any now:

```bash
python3 scripts/issues.py new "Assess the impacts of the AI systems" --responsible "AI Officer" --body setup/impacts-issue.md
python3 scripts/issues.py new "Assess the AI risks" --responsible "AI Officer" --body setup/risks-issue.md
python3 scripts/issues.py new "Create the statement of applicability" --responsible "AI Officer" --body setup/statement-issue.md
```

Delete the temporary files afterwards. Change the principles by hand in section 2 if the user
wants it.

## Documents tailored

- `policy/ai-policy.md`: the sections 1, 5 and 7, and section 2 if the user changes the principles
- `issues/`: the issues on the AI objectives, on the impacts of the AI systems, on the AI
  risks and on the statement of applicability

## Completion check

- The document contains no `TO-BE-SET(...)` any more.
- `python3 scripts/issues.py check` passes. Show the user the issues on the AI objectives,
  on the impacts of the AI systems, on the AI risks and on the statement of applicability.
- Show the user the whole document and ask whether the other rules in it, e.g. on exceptions and on
  contradictions with other policies, fit the organization. Make requested changes before the
  confirmation.
- Tell the user that the policy stays a draft until top management approves it, and that it is made
  known only afterwards.
