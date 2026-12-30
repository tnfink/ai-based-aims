---
id: MAP-0001
type: map
title: ISO/IEC 42001 requirements map
iso: []
owner: AI Officer
status: draft
approval: yes
approvers: [AI Officer]
reviewed:
next_review:
---
# ISO/IEC 42001 requirements map

This map shows which parts of the AIMS implement each requirement of ISO/IEC 42001 (chapters 4
to 10) and each control of its Annex A, and how far each one is implemented. The links in the
column *Implementation* lead directly to these parts; they are the evidence of the
implementation. The map is the only place of the conformity tracking of this AIMS.

The column *Requirement* gives the chapter or control number with a short topic in our own
words; read the standard itself for the requirements. Keep the map up to date with every change of the AIMS.

- **Status:** `open` (not implemented yet), `partial` (partly implemented), `implemented`
  (implemented in the AIMS), `verified` (implemented and checked, e.g. by an internal audit).
- **Implementation:** relative links to the documents, processes, registers, skills and
  scripts that implement the requirement.

Whether a control is necessary, and why, is decided in the
[statement of applicability](policy/statement-of-applicability.md). The report
[Statement of applicability](reports/statement-of-applicability.md) shows both together; the status of an
excluded control does not matter.

## Chapters 4 to 10

| Requirement                                            | Status      | Implementation |
|--------------------------------------------------------|-------------|----------------|
| 4.1 Internal and external context                      | implemented | [Context of the organization](policy/context-of-the-organization.md), [role catalog](policy/roles.md), [overview of the AI systems](reports/ai-systems.md) |
| 4.2 Interested parties and their expectations          | implemented | [Context of the organization](policy/context-of-the-organization.md) |
| 4.3 Scope of the AIMS                                  | implemented | [Context of the organization](policy/context-of-the-organization.md) |
| 4.4 Establishing and running the AIMS                  | partial     | [Context of the organization](policy/context-of-the-organization.md) |
| 5.1 Commitment of top management                       | partial     | [Tasks of top management](policy/roles.md#tasks-of-top-management), [AI policy](policy/ai-policy.md), [overview of the AI objectives](reports/objectives.md) |
| 5.2 AI policy                                          | implemented | [AI policy](policy/ai-policy.md) |
| 5.3 Roles, responsibilities and authorities            | partial     | [Role catalog](policy/roles.md) |
| 6.1.1 Planning for risks and opportunities             | partial     | [AI risk management](processes/ai-risk-management/ai-risk-management.md) (risks), [register of risks](registers/risks/), [overview of the AI risks](reports/risks.md) |
| 6.1.2 Assessing AI risks                               | implemented | [AI risk management](processes/ai-risk-management/ai-risk-management.md), [register of risks](registers/risks/), [overview of the AI risks](reports/risks.md), [skill for risks](skills/manage-risks/SKILL.md) |
| 6.1.3 Treating AI risks, Statement of Applicability    | implemented | [AI risk management](processes/ai-risk-management/ai-risk-management.md) (sections 4 and 5), [register of risks](registers/risks/), [overview of the AI risks](reports/risks.md), activities in the [issue tracker](issues/), [statement of applicability](policy/statement-of-applicability.md), [report on it](reports/statement-of-applicability.md), [script to check it](scripts/controls.py), [skill to select the controls](skills/select-controls/SKILL.md) |
| 6.1.4 Assessing the impact of AI systems               | implemented | [AI impact assessment](processes/ai-impact-assessment/ai-impact-assessment.md), [template](templates/registers/ai-system/impact-assessments/impact-assessment.md), [overview of the impact assessments](reports/impact-assessments.md), [skill for impact assessments](skills/assess-impacts/SKILL.md); the [AI risk management](processes/ai-risk-management/ai-risk-management.md) uses the results |
| 6.2 AI objectives and how to reach them                | implemented | [AI policy](policy/ai-policy.md) (section 4), [register of AI objectives](registers/objectives/), [overview of the AI objectives](reports/objectives.md), [skill for AI objectives](skills/add-objective/SKILL.md) |
| 6.3 Planning changes to the AIMS                       | open        |                |
| 7.1 Resources                                          | open        |                |
| 7.2 Competence                                         | open        |                |
| 7.3 Awareness                                          | open        |                |
| 7.4 Communication                                      | open        |                |
| 7.5 Managing documents and records                     | implemented | [Control of documented information](policy/control-of-documented-information.md), [report runner](scripts/reports.py) (review report), [script to record reviews](scripts/review.py), [skill for reviews and approvals](skills/review-aims-documents/SKILL.md), [export for people without access](scripts/export.py) |
| 8.1 Planning and controlling operations                | open        |                |
| 8.2 Carrying out AI risk assessments                   | implemented | [AI risk management](processes/ai-risk-management/ai-risk-management.md) (section 6), [register of risks](registers/risks/), [overview of the AI risks](reports/risks.md), [script to evaluate risks](scripts/risks.py), [skill for risks](skills/manage-risks/SKILL.md) |
| 8.3 Carrying out AI risk treatment                     | implemented | [AI risk management](processes/ai-risk-management/ai-risk-management.md) (sections 4 and 6), [register of risks](registers/risks/), [overview of the AI risks](reports/risks.md), activities in the [issue tracker](issues/), [skill for risks](skills/manage-risks/SKILL.md) |
| 8.4 Carrying out AI system impact assessments          | implemented | [AI impact assessment](processes/ai-impact-assessment/ai-impact-assessment.md) (sections 1 and 6), [overview of the impact assessments](reports/impact-assessments.md), [script for the evaluation](scripts/impacts.py), [skill for impact assessments](skills/assess-impacts/SKILL.md) |
| 9.1 Monitoring, measuring and evaluating               | open        |                |
| 9.2 Internal audits                                    | open        |                |
| 9.3 Management reviews                                 | open        |                |
| 10.1 Continual improvement                             | open        |                |
| 10.2 Nonconformities and corrective actions            | open        |                |

## Annex A controls

| Requirement                                            | Status      | Implementation |
|--------------------------------------------------------|-------------|----------------|
| A.2.2 Documented AI policy                             | implemented | [AI policy](policy/ai-policy.md), [register of exceptions](registers/exceptions/), [overview of the exceptions](reports/exceptions.md), [skill for exceptions](skills/add-exception/SKILL.md) |
| A.2.3 Consistency with other policies                  | implemented | [AI policy](policy/ai-policy.md) (section 5) |
| A.2.4 Regular review of the AI policy                  | implemented | [AI policy](policy/ai-policy.md) (section 8) |
| A.3.2 Assigned AI roles                                | partial     | [Role catalog](policy/roles.md), [overview of the AI systems](reports/ai-systems.md) (responsible for each AI system) |
| A.3.3 Raising concerns about AI                        | open        |                |
| A.4.2 Documenting the resources of AI systems          | partial     | [Register of AI systems](registers/ai-systems/), [overview of the AI systems](reports/ai-systems.md), [template of an entry](templates/registers/ai-system/ai-system.md), [skill to add an AI system](skills/add-ai-system/SKILL.md) |
| A.4.3 Data used by AI systems                          | partial     | [Register of AI systems](registers/ai-systems/) (section "Data" of every entry) |
| A.4.4 Tools used for AI systems                        | partial     | [Register of AI systems](registers/ai-systems/) (section "Tools and models" of every entry) |
| A.4.5 Computing and system resources                   | partial     | [Register of AI systems](registers/ai-systems/) (section "System and computing resources" of every entry) |
| A.4.6 People and their skills                          | partial     | [Register of AI systems](registers/ai-systems/) (section "People" of every entry) |
| A.5.2 Process for impact assessments                   | implemented | [AI impact assessment](processes/ai-impact-assessment/ai-impact-assessment.md), [skill for impact assessments](skills/assess-impacts/SKILL.md) |
| A.5.3 Records of impact assessments                    | implemented | [AI impact assessment](processes/ai-impact-assessment/ai-impact-assessment.md) (section 7), assessments in the [register of AI systems](registers/ai-systems/), [overview of the impact assessments](reports/impact-assessments.md) |
| A.5.4 Impact on individuals and groups                 | implemented | [AI impact assessment](processes/ai-impact-assessment/ai-impact-assessment.md) (section 3), [template](templates/registers/ai-system/impact-assessments/impact-assessment.md) |
| A.5.5 Impact on society                                | implemented | [AI impact assessment](processes/ai-impact-assessment/ai-impact-assessment.md) (section 3), [template](templates/registers/ai-system/impact-assessments/impact-assessment.md) |
| A.6.1.2 Goals for responsible development              | partial     | [AI policy](policy/ai-policy.md) (section 4), [register of AI objectives](registers/objectives/) (area `development`) |
| A.6.1.3 Processes for responsible design and development | open        |                |
| A.6.2.2 Requirements of AI systems                     | open        |                |
| A.6.2.3 Recording design and development               | open        |                |
| A.6.2.4 Verification and validation                    | open        |                |
| A.6.2.5 Deployment                                     | open        |                |
| A.6.2.6 Operation and monitoring                       | open        |                |
| A.6.2.7 Technical documentation                        | open        |                |
| A.6.2.8 Event logs                                     | open        |                |
| A.7.2 Data for developing and improving AI systems     | open        |                |
| A.7.3 Obtaining data                                   | open        |                |
| A.7.4 Data quality                                     | open        |                |
| A.7.5 Origin of data                                   | open        |                |
| A.7.6 Preparing data                                   | open        |                |
| A.8.2 Information for users                            | open        |                |
| A.8.3 Reporting to external parties                    | open        |                |
| A.8.4 Informing about incidents                        | open        |                |
| A.8.5 Information for other interested parties         | open        |                |
| A.9.2 Processes for responsible use                    | open        |                |
| A.9.3 Goals for responsible use                        | partial     | [AI policy](policy/ai-policy.md) (section 4), [register of AI objectives](registers/objectives/) (area `use`) |
| A.9.4 Use as intended                                  | partial     | [Register of AI systems](registers/ai-systems/) (section "Intended use and limits" of every entry) |
| A.10.2 Sharing responsibilities with third parties     | open        |                |
| A.10.3 Suppliers                                       | partial     | [Register of AI systems](registers/ai-systems/) (section "Suppliers and customers" of every entry) |
| A.10.4 Customers                                       | partial     | [Register of AI systems](registers/ai-systems/) (section "Suppliers and customers" of every entry) |

## Additional controls

The additional controls of the organization from section 4 of the statement of applicability, with the same ID
and topic.

| Requirement                                            | Status      | Implementation |
|--------------------------------------------------------|-------------|----------------|
