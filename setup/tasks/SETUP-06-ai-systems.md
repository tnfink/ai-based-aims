# SETUP-06: AI systems of the organization

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-06 |
| **Short description** | AI systems of the organization |
| **Status**            | open |

## Purpose

The AIMS manages the AI systems that the organization develops, provides or uses. The register of
AI systems contains one entry for each of them; the risks and impacts are assessed later on this
basis (ISO/IEC 42001, chapter 4.1 and controls A.4.2 to A.4.6).

## Questions

Collect the AI systems that the user has already named: in this conversation and in
`policy/context-of-the-organization.md`. Use the skill
[`add-ai-system`](../../skills/add-ai-system/SKILL.md) with these differences: ask only for the
required information (its step 2 names it), and for all AI systems together. Show the user one table
with a row per AI system and a column per required information. Mark your proposals, and leave a
cell empty if you have no basis for a proposal.

1. Is the list of the AI systems complete? Which ones are missing or do not belong there?
   *Examples:* AI functions in purchased software, chat assistants used by the employees, AI
   systems that are only planned
   *Proposal:* the AI systems found. The answer "none" is possible: the register stays empty.
2. Is the information in the table correct, and what belongs in the empty cells?
   *Proposal:* the content of the table

If the user names further AI systems, complete the table and show it again.

## Steps

Without AI systems, there is nothing to do. Otherwise:

1. Create the entry of every AI system as described in step 3 of the skill. If the user has already
   given more information, add it to the entry; everything else stays "Not known yet."
2. Do not commit the single entries (step 4 of the skill): all entries and `reports/` belong to the
   one commit of this setup task, together with a correction of the context document (completion
   check).

## Documents tailored

- `registers/ai-systems/`: one directory with one entry per AI system
- `reports/ai-systems.md`: the generated overview
- `policy/context-of-the-organization.md`: section 1, only if the uses of AI need a correction

## Completion check

- `python3 scripts/registers.py check` and `python3 scripts/reports.py --check` pass.
- Show the user `reports/ai-systems.md`. It contains exactly the confirmed AI systems. Compare it
  with the scope in `policy/context-of-the-organization.md`; tell the user about contradictions.
- Compare the AI systems also with the uses of AI described in section 1 of this document. If a use
  is missing or not correct, tell the user, propose a corrected text and change it by hand after the
  confirmation. Section 1 describes the uses in a few sentences; it does not have to name every AI
  system.
- Tell the user that the entries stay drafts until their first review after the setup, that missing
  information is added during operation, and that the skill `add-ai-system` records further AI systems.
