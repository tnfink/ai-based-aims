# SETUP-04: Context of the organization

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-04 |
| **Short description** | Context of the organization |
| **Status**            | open |

## Purpose

The AIMS must fit the organization: what it does, what influences the AIMS, who has
expectations of it, and what the AIMS covers. The scope and the later planning of the AIMS,
e.g. the AI risks, are based on this (ISO/IEC 42001, chapter 4).

## Questions

Ask in three rounds, because later answers depend on earlier ones. In round 2, propose answers
that match the description of the organization; in round 3, derive the proposal from the
answers of round 2. Mark every proposal as a proposal; the user corrects, completes and
confirms it before it is written.

**Round 1**

1. What does the organization do, what is its purpose, and what does it use AI for?
   *Proposal:* none, this must be answered. A few sentences are enough; the single AI systems
   are not listed here but recorded in the setup task for the AI systems.

**Round 2**

2. Which external issues influence the AIMS, and how?
   *Examples:* laws and authorities (e.g. the EU AI Act, data protection), expectations of
   customers and society, competition, new technology, dependence on AI suppliers
3. Which internal issues influence the AIMS, and how?
   *Examples:* AI skills of the employees, existing policies and management systems,
   contracts, quality of the organization's data, goals for the use of AI
4. Is climate change a relevant issue for the AIMS, and why?
   *Proposal:* yes or no with a reason that matches the organization, e.g. the energy
   consumption of its AI systems or requirements of its customers
5. Who are the interested parties, what do they require, and does the AIMS address it?
   *Examples:* customers, employees, persons affected by decisions of the AI systems,
   authorities, suppliers and partners, owners. Name groups or organizations, not persons.

**Round 3**

6. What does the AIMS cover, where are its boundaries, and what is excluded and why?
   *Proposal:* the whole organization with all AI systems it develops, provides or uses; no
   exclusions. Check that the scope fits the issues and requirements of round 2.

## Steps

Write the texts and table rows to temporary files (UTF-8) outside the repository. The rows
contain no header; write `|` within a cell as `\|`:

```text
| <issue> | <effect on the AIMS> |
| <interested party> | <relevant requirements> | <yes, or no with a reason> |
```

Write the answers so that they fit into the document:

- **Description of the organization, climate change and scope statement:** complete sentences
  with a period at the end.
- **Table rows:** no period at the end of a cell.
- **Boundaries:** a list with one line per boundary (`- <boundary>`).
- **Exclusions:** `none` without a period, or complete sentences with a period at the end.

Fill in the confirmed answers; `--file` is needed for the tables and for several lines:

```bash
python3 setup/scripts/setup_aims.py set organization_description --file <file>
python3 setup/scripts/setup_aims.py set external_issues --file <file>
python3 setup/scripts/setup_aims.py set internal_issues --file <file>
python3 setup/scripts/setup_aims.py set climate_change "<decision and reason>"
python3 setup/scripts/setup_aims.py set interested_parties --file <file>
python3 setup/scripts/setup_aims.py set scope_statement "<what the AIMS covers>"
python3 setup/scripts/setup_aims.py set scope_boundaries --file <file>
python3 setup/scripts/setup_aims.py set scope_exclusions "<exclusions with reasons, or none>"
```

Delete the temporary files afterwards.

## Documents tailored

- `policy/context-of-the-organization.md`: the sections 1, 2, 4 and 5

## Completion check

- The document contains no `TO-BE-SET(...)` any more.
- Show the user the whole document. The scope must not contradict the issues and the
  requirements of the interested parties.
- Tell the user that the AI systems are not part of this document: section 3 links to their
  list, which is generated from the register of AI systems. The setup task for the
  AI systems records them there.
