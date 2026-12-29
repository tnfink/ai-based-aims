---
id: POL-0002
type: policy
title: Role catalog
iso: [5.1, 5.3, A.3.2]
owner: AI Officer
status: draft
approval: yes
approvers: [AI Officer]
reviewed:
next_review:
---
# Role catalog

This catalog defines the roles of the AI management system (AIMS) with their responsibilities
and authorities, and who currently holds them (ISO/IEC 42001, chapter 5.3, and
Annex A control A.3.2). It also contains the roles the organization itself can have for an AI
system (chapter 4.1), and the tasks of top management for the AIMS (chapter 5.1). It is the only
place where AIMS roles are defined.

## Rules

- Every role used in the documented information of the AIMS is a role of this catalog. The
  front matter keys `owner` and `approvers` contain only role names of this catalog (see the
  policy [Control of documented information](control-of-documented-information.md),
  section 3).
- A new role is added to this catalog before a document uses it.
- Every role name is unique. A role name contains only letters, digits, spaces and hyphens.
- Every row starts with an anchor whose id is the role name in lower case, with spaces
  replaced by hyphens (e.g. `AI Officer` has the id `ai-officer`).
- Documents that name a role in their text link it to its row in this catalog, e.g.
  [AI Officer](#ai-officer); from another directory the link contains the path to this file.
- The role name *AI Officer* is fixed: scripts, tests and other documents may rely on it. If the
  organization has another role that does this work, e.g. Head of Quality, the column *Current
  role holders* refers to it.
- The column *Current role holders* names who currently holds the role: a function of the
  organization, or persons. Prefer functions, because names are personal data and hard to remove
  from the Git history. [Top management](#top-management) assigns the role holders; a change of
  a role holder is a change of this document. The column stays empty for a role of the
  organization for an AI system, because the organization itself holds this role; it can have
  several of these roles.
- Everybody in the organization can be [AI system owner](#ai-system-owner). Who holds this role is
  named for each AI system in the key `responsible` of its entry in the register of AI systems,
  not in this catalog.

## Roles

| Role | Description | Current role holders |
|------|-------------|----------------------|
| <a id="ai-officer"></a>AI Officer | Short name: AIO. Responsible for the AIMS as a whole: ensures that the AIMS conforms to ISO/IEC 42001 and reports on its performance to [top management](#top-management). Owns and approves the AIMS documents unless a document names other roles, and decides on the complete removal of information from the Git history. | TO-BE-SET(ai_officer_holder) |
| <a id="top-management"></a>Top management | The person or group that directs the organization at the highest level, within the scope of the AIMS. Assigns the holders of the roles, provides the resources for the AIMS and receives the reports of the [AI Officer](#ai-officer) on its performance. | TO-BE-SET(top_management_holder) |
| <a id="ai-system-owner"></a>AI system owner | Responsible for one AI system of the organization during its whole life cycle: keeps its entry in the register of AI systems up to date and reviews it, assesses its impacts as described in the process [AI impact assessment](../processes/ai-impact-assessment/ai-impact-assessment.md), makes sure that the AI system is used as intended, and reports problems with it to the [AI Officer](#ai-officer). | See the column *Responsible* of the report [AI systems](../reports/ai-systems.md) |
| <a id="risk-owner"></a>Risk owner | Responsible for one risk of an AI system or of the AIMS: classifies it, decides on its handling and the resources for it, approves this and the remaining risk, and evaluates the risk again, as described in the process [AI risk management](../processes/ai-risk-management/ai-risk-management.md). Has the authority to take these decisions. | See the column *Risk owner* of the report [AI risks](../reports/risks.md) |
| <a id="ai-provider"></a>AI provider | Role of the organization for an AI system: offers an AI system, or a product, service or platform based on AI, to others. | |
| <a id="ai-producer"></a>AI producer | Role of the organization for an AI system: designs, develops, tests, deploys or operates the AI system. | |
| <a id="ai-customer"></a>AI customer | Role of the organization for an AI system: uses an AI system, or a product or service based on AI, that another organization provides. | |
| <a id="ai-partner"></a>AI partner | Role of the organization for an AI system: supports the AI system of another organization, e.g. integrates it into other systems or supplies data for it. | |

## Tasks of top management

[Top management](#top-management) is committed to the AIMS and shows this by what it does. The
column *Evidence* names where this can be seen; a cell with "-" means that the AIMS contains no
evidence yet.

| Task | Evidence |
|------|----------|
| Establishes the [AI policy](ai-policy.md), and makes sure that this policy and the AI objectives fit the strategy of the organization | Approval of the AI policy and of the [AI objectives](../reports/objectives.md) |
| Assigns the roles, and supports the role holders in their own areas of responsibility | Column *Current role holders* of this catalog and the changes of it |
| Makes sure that the requirements of the AIMS are part of the normal business processes | - |
| Provides the resources for the AIMS, e.g. people, time and money | - |
| Tells the organization why the AIMS is important and why its rules must be followed | Communication of the AI policy ([section 7](ai-policy.md#7-communication)) |
| Makes sure that the AIMS achieves its intended results, supports everybody who contributes to it, and promotes its improvement | - |
