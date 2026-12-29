# SETUP-05: Role catalog

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-05 |
| **Short description** | Role catalog |
| **Status**            | open |

## Purpose

The role catalog defines who is responsible for what in the AIMS (ISO/IEC 42001, chapter 5.3).
The organization assigns the roles and decides who approves the documents. More roles are added
later together with the processes that need them.

## Questions

Propose functions of the organization instead of names of persons, and tell the user why: names
are personal data and hard to remove from the Git history. The user may still give names.

1. Who is the AI Officer, i.e. responsible for the AIMS as a whole?
   *Proposal:* a function that matches the organization, e.g. "Head of Quality"; or "not
   assigned yet". The role name "AI Officer" itself is fixed.
2. Who is the top management?
   *Proposal:* a function, e.g. "Managing directors"
3. Which role approves which documents?
   *Proposal:* Top management approves the role catalog and the context of the organization; the
   AI Officer approves all other documents. Top management always approves the AI policy
   (ISO/IEC 42001, chapter 5.2), the process AI risk management and the statement of
   applicability; this is already entered.
4. Does the AIMS need further roles now?
   *Proposal:* none; they can be added later with the processes. For a further role, ask for its
   name, its responsibilities and who holds it.

Do not ask about the roles AI provider, AI producer, AI customer and AI partner: the
organization itself holds them. Do not ask for the holder of the role AI system owner either. The
setup task for the AI systems asks for both, separately for each AI system. The risk owners are named
only during operation, separately for each risk.

## Steps

1. Fill in the role holders without a period at the end:

   ```bash
   python3 setup/scripts/setup_aims.py set ai_officer_holder "<function>"
   python3 setup/scripts/setup_aims.py set top_management_holder "<function>"
   ```

2. Add a row for every further role by hand to the table in `policy/roles.md`, following the
   rules of the catalog:

   ```text
   | <a id="<role name in lower case, hyphens instead of spaces>"></a><role name> | <description> | <role holder> |
   ```

3. Change the key `approvers` by hand in the front matter of the documents for which the user
   chose another role, e.g. `approvers: [Top management]`. The documents with `approval: yes`
   are in `policy/` and `processes/`, and `iso42001-map.md`.

## Documents tailored

- `policy/roles.md`: role holders and further roles
- the front matter key `approvers` of the documents with another approving role

## Completion check

- `python3 -m unittest discover -s aims-development/tests -t aims-development -p test_role_catalog.py`
  passes: it checks the role names, the anchors, `owner`, `approvers` and the links to the
  catalog.
- `policy/roles.md` contains no `TO-BE-SET(...)` any more.
- Show the user the role catalog and a list of all documents that need approval with their
  approvers.
