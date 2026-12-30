---
name: select-controls
description: Decide with the user which controls of Annex A of ISO/IEC 42001 the organization needs, and maintain the statement of applicability (SoA). Use when the user asks for the statement of applicability, wants to include or exclude a control or to add an own one, or when a risk needs a control that is excluded or that Annex A does not contain.
---

# select-controls

Fills in and maintains `policy/statement-of-applicability.md`; read it first, it contains the rules. Not possible
before the AIMS is `operational` (key `aims_state` in `AGENTS.md`), because documents cannot be approved before.

**The user decides.** Propose decisions and reasons, marked as proposals. Never invent facts about the
organization and never approve anything.

- First statement, or a complete review: sections 1 to 3
- A single control: section 4

## 1. Prepare

Read `reports/statement-of-applicability.md` (decisions, implementation and risks of every control),
`reports/ai-systems.md`, `reports/impact-assessments.md`, `reports/risks.md`, `reports/objectives.md` and
`policy/context-of-the-organization.md`. If AI systems without a valid impact assessment or no risks are listed,
tell the user that the reasons depend on them, and recommend the skills `assess-impacts` and `manage-risks` first.

If a source of ISO/IEC 42001 is configured (`AGENTS.md`), read there what the controls of a group require before
you propose decisions for it. If none is configured, ask the user to have the standard at hand.

The working tree must be clean and the main branch up to date. Create a branch, e.g. `statement-of-applicability`.

## 2. Decide group by group

Go through the nine groups A.2 to A.10, one at a time. Show one table per group with the control, your
proposal and the reason, and let the user correct it. Propose `included` unless there is a good reason
against it:

- **Reasons for `included`:** a risk that names the control, a consequence in an impact assessment, an AI
  objective, a law, a contract, a requirement of an interested party, or the way the organization uses AI. Name
  risks, assessments and objectives by their ID. "Good practice" alone is no reason.
- **Reasons for `excluded`:** the control concerns something the organization does not do, and neither a risk nor
  a requirement needs it. Look at the roles of the organization for its AI systems: if it only uses AI systems
  of others, parts of A.6 (development) and A.7 (data for the development) may not be necessary. Adapting,
  configuring or training a purchased AI system can be development, too; ask about it.
- A missing implementation, time or money is no reason to exclude a control. The control is then `included` and
  has the status `open` in the requirements map.

Write the decisions and reasons into the table of the statement, in own words and without `|`. Keep the ID and
the topic. After each group, run `python3 scripts/controls.py check`.

Finally, ask whether the measures of the risks need controls that Annex A does not contain (section 4).

## 3. Record and approve

1. Check that nothing is undecided and that the decisions fit the risks, and record the review:

   ```bash
   python3 scripts/controls.py check
   python3 scripts/registers.py check
   python3 scripts/review.py done policy/statement-of-applicability.md
   python3 scripts/reports.py
   ```

   `review.py` refuses the statement as long as a control is undecided.
2. Show the user the report `reports/statement-of-applicability.md`. After their confirmation, continue in the
   same branch with the skill `review-aims-documents`, step 4, from the commit on. Top management approves the
   statement.

After the merge, name the included controls that are not implemented yet, and remind the user that the AI Officer
makes the statement known. If an open issue asks for the statement and its acceptance criteria are fulfilled, tick
them and set it to `done` with `python3 scripts/issues.py status`.

## 4. Change a single control

Every change of a decision or a reason needs the approval of top management: create a branch, make the change, and
continue with section 3.

**As long as the statement is a draft,** only make the change, e.g. in the branch of the risk that needs it, and
run `python3 scripts/controls.py check`. Leave out section 3: `review.py` refuses a statement with undecided
controls, and top management approves the change with the first statement.

- **A risk needs an excluded control:** `registers.py check` reports this. Change the control to `included` with the
  risk as the reason, in the same branch as the risk.
- **Exclude a control:** first check in the report that no risk names it. If one does, the risk owner must decide on
  other measures first (skill `manage-risks`).
- **Additional control:** add a row with the next free ID (`ORG.1`, `ORG.2` etc.), a short topic, the decision
  and the reason to section 4 of the statement, and a row with the same ID and topic, the status and the
  implementation to the section "Additional controls" of `iso42001-map.md`. Then risks can name it.
