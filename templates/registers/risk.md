---
id:
type: risk
title:
iso: [6.1.2, 6.1.3, 8.2, 8.3]
owner: Risk owner
status: draft
approval: yes
approvers: []
reviewed:
next_review:
concerns:
ai_systems: []
objectives: []
probability:
damage:
risk_class:
handling:
controls: []
activities: []
responsible:
---
<!--
Template of an entry in registers/risks/. Create entries with `python3 scripts/registers.py new risk`:
the script fills in the front matter and the heading and removes all instructions like this one.
Relative links are valid here and in an entry. The criteria are defined in
processes/ai-risk-management/ai-risk-management.md.

Front matter (the other keys: policy/control-of-documented-information.md):
- title: short name of the risk, e.g. "Wrong answers to customers".
- concerns: AI systems, or AIMS for a risk of the management system itself.
- ai_systems: list of the IDs of the AI systems it concerns, e.g. [AIS-0002]; at least one, or [] for
  the AIMS.
- objectives: list of the IDs of the AI objectives it endangers, e.g. [OBJ-0001]; can be [].
- probability, damage: numbers from 1 (low) to 3 (high). Change them only with
  `python3 scripts/risks.py evaluate`, which also records the evaluation.
- risk_class, approvers: derived by the scripts; never change them by hand.
- handling: mitigate, avoid, transfer or accept.
- controls: list of the IDs of the related controls in policy/statement-of-applicability.md, e.g.
  [A.6.2.4, ORG.1]; can be [].
- activities: list of the IDs of the issues with the mitigation activities, e.g. [ISSUE-0003]; can be [].
- responsible: function that is the risk owner. No names of persons.
- next_review: the next evaluation; calculated from the class.
-->
# Name of the risk

## Description

<!-- What can happen, for which reason, and which consequences it has for the organization, for
individuals and for society. -->
Not known yet.

## Classification

<!-- Why the probability and the damage have these numbers. The highest damage counts. -->
Not known yet.

## Handling

<!-- Why the risk is handled in this way, which measures are taken, and which risk remains. Name
necessary measures that Annex A does not contain. -->
Not known yet.

## Evaluations

| Date | Probability | Damage | Class | Handling | Conclusion |
|------|-------------|--------|-------|----------|------------|
