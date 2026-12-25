---
id: POL-0002
type: policy
title: Role catalog
iso: [5.3, A.3.2]
owner: AI Officer
status: draft
approval: yes
approvers: [AI Officer]
reviewed:
next_review:
---
# Role catalog

This catalog defines the roles of the AI management system (AIMS) with their responsibilities
and authorities, and the persons who currently hold them (ISO/IEC 42001, chapter 5.3, and
Annex A control A.3.2). It also contains the roles the organization itself can have for an AI
system (chapter 4.1). It is the only place where AIMS roles are defined.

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
- The column *Current role holders* names the persons who currently hold the role, if they are
  known. Top management assigns the role holders; a change of a role holder is a change of this
  document. The column stays empty for a role of the organization for an AI system, because
  the organization itself holds this role; it can have several of these roles.

## Roles

| Role | Description | Current role holders |
|------|-------------|----------------------|
| <a id="ai-officer"></a>AI Officer | Short name: AIO. Responsible for the AIMS as a whole: ensures that the AIMS conforms to ISO/IEC 42001 and reports on its performance to top management. Owns and approves the AIMS documents unless a document names other roles, and decides on the complete removal of information from the Git history. | |
| <a id="ai-provider"></a>AI provider | Role of the organization for an AI system: offers an AI system, or a product, service or platform based on AI, to others. | |
| <a id="ai-producer"></a>AI producer | Role of the organization for an AI system: designs, develops, tests, deploys or operates the AI system. | |
| <a id="ai-customer"></a>AI customer | Role of the organization for an AI system: uses an AI system, or a product or service based on AI, that another organization provides. | |
| <a id="ai-partner"></a>AI partner | Role of the organization for an AI system: supports the AI system of another organization, e.g. integrates it into other systems or supplies data for it. | |
