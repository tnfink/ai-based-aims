---
id: PROC-0001
type: process
title: AI risk management
iso: [6.1.1, 6.1.2, 6.1.3, 8.2, 8.3]
owner: AI Officer
status: draft
approval: yes
approvers: [Top management]
reviewed:
next_review:
evaluation_months_low: 12
evaluation_months_medium: 6
evaluation_months_high: 3
---
# AI risk management

This process describes how the organization finds, classifies and handles the risks of its AI systems and
of the AI management system (AIMS) itself, and how it evaluates them again (ISO/IEC 42001, chapters 6.1.1
to 6.1.3, 8.2 and 8.3). It follows the [AI policy](../../policy/ai-policy.md) and protects the
[AI objectives](../../reports/objectives.md).

Every risk is an entry in the [register of risks](../../registers/risks/). The report
[AI risks](../../reports/risks.md) shows all of them, the highest class first.

## 1. Risk criteria

The criteria are the same for all risks, so that the results can be compared.

**Probability and damage** each get a number from 1 to 3. The damage is considered for the organization,
for individuals and for society; the highest of the three counts.

| Number | Probability | Damage |
|--------|-------------|--------|
| 1 | unlikely within the next years | small, quickly repaired |
| 2 | possible about once a year | considerable, but can be repaired |
| 3 | expected several times a year | severe or permanent, e.g. for health, rights or the existence of the organization |

**The risk class** follows from the two numbers:

| Risk class | Damage 1 | Damage 2 | Damage 3 |
|------------|----------|----------|----------|
| Probability 1 | low | low | medium |
| Probability 2 | low | medium | high |
| Probability 3 | medium | high | high |

**The class decides** how the risk is handled, who can accept it and when it is evaluated again:

| Class | Handling | Acceptance | Evaluation |
|-------|----------|------------|------------|
| low | accept and observe | by the [risk owner](../../policy/roles.md#risk-owner) | every 12 months |
| medium | mitigate, or accept with a reason | by the risk owner | every 6 months |
| high | mitigate | only by the risk owner together with [top management](../../policy/roles.md#top-management) | every 3 months |

In every class, a risk can also be avoided or transferred. If the review interval of the policy
[Control of documented information](../../policy/control-of-documented-information.md#5-review-and-approval)
is shorter than the interval of the class, it applies instead.

The numbers of months are also in the front matter of this document, where the scripts read them. A
change of the intervals changes both.

## 2. Steps

| Step | What is done | Responsible |
|------|--------------|-------------|
| 1. Identify | Look for risks in the sources of section 3. Describe what can happen, why, and with which consequences, and which AI systems and AI objectives are concerned. | [AI system owner](../../policy/roles.md#ai-system-owner) for an AI system, [AI Officer](../../policy/roles.md#ai-officer) for the AIMS |
| 2. Name the risk owner | Every risk gets a risk owner. | AI Officer |
| 3. Classify | Give the numbers for probability and damage with a reason; the class follows from them. | Risk owner |
| 4. Handle | Choose the handling, the measures and the activities (section 4). Risks with a higher class come first. | Risk owner |
| 5. Approve | Approve the classification, the handling and the remaining risk (section 5). | Risk owner; also top management if a high risk is accepted |
| 6. Carry out | Carry out the activities and inform those who have to apply the measures. | Function named in the activity; the risk owner checks it |
| 7. Evaluate again | Check numbers, handling and effect of the measures (section 6). | Risk owner |

The AI Officer watches over the whole process and informs top management about high risks.

## 3. Sources

Risks are found in these sources:

- the external and internal issues and the requirements of the interested parties in
  [Context of the organization](../../policy/context-of-the-organization.md);
- the purpose, the intended use and the limits of every AI system in the
  [register of AI systems](../../reports/ai-systems.md), and foreseeable misuse;
- the [impact assessments](../../reports/impact-assessments.md) of the AI systems: each negative consequence
  with 2 or 3 leads to at least one risk. The damage of this risk is not lower than the number of the
  consequence, unless the entry gives the reason;
- the [AI objectives](../../reports/objectives.md): what could prevent the organization from reaching them;
- for the AIMS itself: what could prevent it from working as intended, e.g. missing competences, time or
  support.

## 4. Handling

| Handling | Meaning |
|----------|---------|
| `mitigate` | Measures lower the probability or the damage. |
| `avoid` | The cause is removed, e.g. the AI system is not used for this purpose. |
| `transfer` | Others carry the risk or a part of it, e.g. an insurance or a supplier. The organization stays responsible towards the persons affected. |
| `accept` | The risk is carried as it is and observed. The entry gives the reason. |

- **Necessary measures:** the entry names all measures that are necessary for the chosen handling. They
  are compared with the controls in Annex A of ISO/IEC 42001, so that none is forgotten; the related
  controls are named by their ID in the
  [statement of applicability](../../policy/statement-of-applicability.md). A control that a risk names must
  not be excluded there. If a measure needs a control that Annex A does not contain, the statement gets an
  additional one; a measure for a single risk can also be described only in the entry.
- **Activities** are [issues](../../issues/) with a responsible function and a due date. The risk names their
  IDs; one issue can serve several risks. The risks with their handling and their activities are together the
  plan for the treatment of the risks.
- **Communication:** the risk owner informs everybody who has to apply a measure. Interested parties
  receive information on the measures if they need it; the AI Officer decides on this.

## 5. Approval

The approval follows section 5 of
[Control of documented information](../../policy/control-of-documented-information.md#5-review-and-approval),
with these rules:

- The risk owner approves a new risk with its classification, its handling and the remaining risk, and
  every change of the class or of the handling. The risk owner is the function that the key `responsible`
  of the entry names.
- If a high risk is accepted, top management must approve it as well.
- If the risk owner changes, the risk owner named on the main branch before the change approves it.
- An evaluation that changes neither the class nor the handling needs no approval.

## 6. Evaluation

A risk is evaluated again at the latest on the date in `next_review`, and in addition when something
important changes or is planned to change, e.g. an AI system, its use, its data, a law, or after an
incident.

- The risk owner checks whether the risk still exists and whether the numbers are still right.
- A finished activity does not change the class by itself: only the evaluation decides whether the
  probability or the damage is lower.
- If the measures do not have the intended effect, others are chosen.
- Every evaluation is recorded in the table of the entry with its date, the numbers, the class, the
  handling and a conclusion. Earlier evaluations are never changed or deleted.
- A risk that no longer exists is withdrawn after the approval of the risk owner. Its entry stays in the
  register as evidence.

## 7. Relations to other parts of the AIMS

| Direction | Results | From or to |
|-----------|---------|------------|
| Receives | issues, requirements, AI systems and AI objectives | the sources of section 3 |
| Receives | damage for individuals, groups and society | [AI impact assessment](../ai-impact-assessment/ai-impact-assessment.md) |
| Passes on | controls that are necessary for the measures | [statement of applicability](../../policy/statement-of-applicability.md) |
| Passes on | activities to carry out | [issue tracker](../../issues/) |
| Passes on | risks with their class, handling and next evaluation | report [AI risks](../../reports/risks.md), for the AI Officer and top management |
| Passes on | risks that endanger an AI objective | the function responsible for the objective |

A new process that uses these results or delivers sources is added here.
