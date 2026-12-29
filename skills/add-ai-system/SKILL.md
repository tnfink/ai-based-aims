---
name: add-ai-system
description: Add an AI system of the organization to the register of AI systems. Use when the user asks to add, register, record or document an AI system, or mentions a new AI system that the organization plans, develops, provides or uses.
---

# add-ai-system

Creates an entry in `registers/ai-systems/` with the user: a directory for the AI system that contains the
entry and later the records that belong only to this AI system. Not possible in the state
`template-development` (key `aims_state` in `AGENTS.md`): the AIMS template contains no real AI
systems.

## 1. Read the context

- `templates/registers/ai-system/ai-system.md`: all fields with their instructions
- `reports/ai-systems.md`: the existing entries. If the AI system is already registered, tell the
  user and do not create a second entry.
- `policy/context-of-the-organization.md` and the role holders in `policy/roles.md`: the basis for
  your proposals

## 2. Ask for the information

Ask one topic at a time and use what the user has already said. Propose answers that fit the
context and mark them as proposals; never invent an answer.

1. Name, purpose and description
2. Roles of the organization for the AI system, life cycle state, and who is responsible
3. Intended use and limits
4. Resources: data, tools and models, system and computing resources, people
5. Suppliers and customers
6. Related documents

The topics 1 (without the description) and 2 are required. Everything else may stay "Not known
yet."; do not press the user for it.

## 3. Create the entry

1. Run the script with the confirmed answers. It assigns the ID and prints the path of the entry;
   if it reports an error, nothing was created: correct the value with the user.

   ```bash
   python3 scripts/registers.py new ai-system --title "<name>" --purpose "<one sentence>" \
       --organization-roles "<role>, <role>" --life-cycle-state <state> --responsible "<function>"
   ```

2. Replace "Not known yet." in the sections of the entry by the answers of the user. Keep the
   status `draft` and the headings.
3. Update the overview and check the entry:

   ```bash
   python3 scripts/reports.py
   python3 scripts/registers.py check
   ```

## 4. Confirm and commit

Show the user the entry. After their confirmation, commit it together with `reports/`, as described
in `policy/control-of-documented-information.md`: an entry needs no approval (`approval: no`), so it
is committed directly to the main branch with a message that names the reason. Tell the user which
information is still "Not known yet." and that the entry is a draft until the AI system owner has
reviewed it (skill `review-documents`). Also tell them that the AI system needs an impact
assessment before it is used (skill `assess-impacts`).
