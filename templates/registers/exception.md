---
id:
type: exception
title:
iso: [A.2.2]
owner: AI Officer
status: draft
approval: yes
approvers: []
reviewed:
next_review:
rule:
applies_to:
ai_systems: []
start:
end:
responsible:
---
<!--
Template of an entry in registers/exceptions/. Create entries with
`python3 scripts/registers.py new exception`: the script fills in the front matter and the heading
and removes all instructions like this one. Relative links are valid here and in an entry.

An exception is only possible from a rule of the organization, never from a legal requirement.

Front matter, all required except ai_systems (the other keys:
policy/control-of-documented-information.md):
- title: short name of the exception.
- rule: the rule it deviates from: ID of the document and section, e.g. POL-0004, section Principles.
- applies_to: for whom it applies, e.g. a department. No names of persons.
- ai_systems: list of the IDs of the AI systems it applies to, e.g. [AIS-0002]; [] if it concerns
  none.
- start, end: first and last day on which it applies (YYYY-MM-DD). It is approved before it starts.
- responsible: function that is responsible for keeping the conditions.
- approvers: [AI Officer], or [Top management] for an exception that the AI Officer needs, so that
  nobody approves their own exception.
- next_review: at the latest the end date; `python3 scripts/review.py done` calculates it.
-->
# Name of the exception

## Reason

<!-- Why the rule cannot be followed, and why the exception is acceptable. -->
Not known yet.

## Conditions

<!-- What must be kept while the exception applies, e.g. which data may not be used. Write "None." if
there are no conditions. -->
Not known yet.
