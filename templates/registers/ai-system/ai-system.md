---
id:
type: ai-system
title:
iso: [4.1, A.4.2, A.4.3, A.4.4, A.4.5, A.4.6, A.9.4, A.10.3, A.10.4]
owner: AI system owner
status: draft
approval: no
reviewed:
next_review:
purpose:
organization_roles: []
life_cycle_state:
responsible:
---
<!--
Template of an entry in registers/ai-systems/<ID>-<short name>/. Create entries with
`python3 scripts/registers.py new ai-system`: the script fills in the front matter and the heading
and removes all instructions like this one. Relative links are valid here and in an entry.

Front matter, all required (the other keys: policy/control-of-documented-information.md):
- title: name of the AI system, as it is known in the organization.
- purpose (4.1): intended purpose in one sentence: what the AI system is used for.
- organization_roles (4.1): list of the roles the organization itself has for the AI system, at
  least one of the role catalog: AI provider, AI producer, AI customer, AI partner.
- life_cycle_state (A.6.2): one of four states. ISO/IEC 42001 speaks of life cycle stages and
  refers to those of ISO/IEC 22989, clause 6.2; they are given in brackets.
  - planned: considered or being prepared, not in use yet (inception)
  - development: being built, adapted or tested, also a purchased system that is being configured
    (design and development; verification and validation; deployment, until it is in use)
  - operation: in use (operation and monitoring; continuous validation; re-evaluation)
  - retired: no longer used; the entry stays as evidence (retirement). The valid impact assessment is
    withdrawn at the same time.
- responsible (A.3.2): who holds the role AI system owner for this AI system: any function or
  person of the organization, e.g. Head of HR. Prefer a function: names are personal data and hard
  to remove from the Git history.

Keep the sections below short. Whatever is not known yet stays "Not known yet."
-->
# Name of the AI system

## Description

<!-- 4.1: what the AI system does, who uses it, and where it is used. -->
Not known yet.

## Intended use and limits

<!-- A.9.4: for which tasks and by whom the AI system may be used, for which not, and which human
oversight is needed. Refer to the instructions of the supplier, if there are any. -->
Not known yet.

## Resources

<!-- A.4.2: what the AI system needs, provided by the organization itself or by others. -->

### Data

<!-- A.4.3: which data the AI system uses and where it comes from; name personal data. Never store
the data itself here. -->
Not known yet.

### Tools and models

<!-- A.4.4: AI models, algorithms and tools, with their versions if known. -->
Not known yet.

### System and computing resources

<!-- A.4.5: where the AI system runs, e.g. in the cloud of the supplier or on own servers. -->
Not known yet.

### People

<!-- A.4.6: which functions and competences are needed, e.g. for operation and oversight. -->
Not known yet.

## Suppliers and customers

<!-- A.10.3, A.10.4: who supplies the AI system or parts of it, and which customers receive it or
its results. Name organizations or groups, not persons. -->
Not known yet.

## Related documents

<!-- A.6.2.7: links to the technical documentation of the AI system. Its impact assessments are in the
subdirectory impact-assessments/, its risks in reports/risks.md; do not repeat them here. -->
Not known yet.
