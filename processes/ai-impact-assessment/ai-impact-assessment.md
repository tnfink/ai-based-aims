---
id: PROC-0002
type: process
title: AI impact assessment
iso: [6.1.4, 8.4, A.5.2, A.5.3, A.5.4, A.5.5]
owner: AI Officer
status: draft
approval: yes
approvers: [AI Officer]
reviewed:
next_review:
assessment_months: 12
---
# AI impact assessment

This process describes how the organization assesses which consequences its AI systems can have for
individuals, for groups and for society, during their whole life cycle (ISO/IEC 42001, chapters 6.1.4 and
8.4, controls A.5.2 to A.5.5). It follows the [AI policy](../../policy/ai-policy.md). The consequences for
the organization itself are part of the [AI risk management](../ai-risk-management/ai-risk-management.md).

The assessments of an AI system are in the subdirectory `impact-assessments/` of its directory in the
[register of AI systems](../../registers/ai-systems/), one file per assessment. The report
[AI impact assessments](../../reports/impact-assessments.md) shows every AI system with its valid assessment.

## 1. When an assessment is made

Every AI system is assessed:

- before it is used;
- before an important change, e.g. of its purpose, its use, the persons affected, its technology, its
  degree of automation or its data;
- at least every 12 months, or earlier if the review interval of the policy
  [Control of documented information](../../policy/control-of-documented-information.md#5-review-and-approval)
  is shorter.

AI systems that were already in use when the AIMS was set up are assessed as soon as possible. The number of
months is also in the front matter of this document, where the scripts read it; a change changes both.

## 2. Steps

| Step | What is done | Responsible |
|------|--------------|-------------|
| 1. Prepare | Describe what is assessed. Involve experts, e.g. for data protection or the technology, and, where possible, people affected or their representatives. | [AI system owner](../../policy/roles.md#ai-system-owner) |
| 2. Short questions | Answer the short questions of the template with "yes" or "no" and a reason. If all answers are "no", continue with step 5. | AI system owner |
| 3. Full assessment | Describe the use and foreseeable misuse, the context, the persons affected, and the positive and negative consequences (section 3). | AI system owner |
| 4. Risks | Enter the risks that follow from the negative consequences in the register of risks. | AI system owner; each [risk owner](../../policy/roles.md#risk-owner) for the handling |
| 5. Result | Decide on the result (section 4) and give the reason. | AI system owner |
| 6. Approve | Approve the assessment (section 5). | [AI Officer](../../policy/roles.md#ai-officer), or [top management](../../policy/roles.md#top-management) |
| 7. Inform | Inform those who have to observe the result, and interested parties if they need it. | AI system owner |
| 8. Assess again | Check whether the assessment is still right (section 6). | AI system owner |

## 3. Rating

- Each negative consequence for individuals, groups or society gets a number for the damage from 1 to 3, as
  defined in section 1 of the [AI risk management](../ai-risk-management/ai-risk-management.md#1-risk-criteria).
  How probable it is does not count here, but only in the risk management.
- The rating of the assessment is the highest of these numbers. If all short questions are answered with
  "no", it is 1.
- Each consequence with 2 or 3 leads to at least one risk in the [register of risks](../../registers/risks/).
  Measures are planned and handled only there.

## 4. Results

| Result | Meaning |
|--------|---------|
| `acceptable` | The AI system can be used as described. |
| `acceptable with measures` | The AI system can be used as described if the measures of the named risks are applied. |
| `not acceptable` | The AI system must not be used. If it is already in use, its use is stopped; an [issue](../../issues/) tracks this. |

## 5. Approval

- The AI Officer approves a new assessment. If the AI Officer is also the owner of this AI system, top
  management approves it, so that nobody approves their own assessment.
- The risks named in the assessment are approved by their risk owners, at the same time.
- The approval follows section 5 of
  [Control of documented information](../../policy/control-of-documented-information.md#5-review-and-approval).

## 6. Assessing again

- **New assessment:** if the rating or the result changes, or if a negative consequence with 2 or 3 is
  added, a new assessment is made in a new file and approved. The former one is then withdrawn and stays as
  evidence.
- **Confirmation:** otherwise, the valid assessment is confirmed with a row in its table "Evaluations". This
  needs no approval.
- **Retirement:** when an AI system is retired, its valid assessment is withdrawn together with the change
  of its entry. This needs no approval.

## 7. Retention

The assessments are kept for the retention period in section 8 of the policy
[Control of documented information](../../policy/control-of-documented-information.md#8-retention-and-disposal).
The period starts when the AI system is retired, also for assessments that were withdrawn earlier.

## 8. Relations to other parts of the AIMS

| Direction | Results | From or to |
|-----------|---------|------------|
| Receives | purpose, intended use, data and life cycle state | [register of AI systems](../../reports/ai-systems.md) |
| Passes on | damage for individuals, groups and society, and new risks | [AI risk management](../ai-risk-management/ai-risk-management.md) |
| Passes on | AI systems that are not acceptable or not assessed | report [AI impact assessments](../../reports/impact-assessments.md), for the AI Officer and top management |

A new process that uses these results is added here.
