---
id: POL-0003
type: policy
title: Context of the organization and scope of the AIMS
iso: [4.1, 4.2, 4.3, 4.4]
owner: AI Officer
status: draft
approval: yes
approvers: [AI Officer]
reviewed:
next_review:
---
# Context of the organization and scope of the AIMS

This document describes the organization, what influences its AI management system (AIMS), who
has expectations of it, and what the AIMS covers (ISO/IEC 42001, chapters 4.1 to 4.4). It is
the basis for planning the AIMS, in particular for the AI risks and the AI objectives
(chapter 6). Review it at every planned review and whenever the organization, its AI systems
or its environment change considerably.

## 1. Organization

TO-BE-SET(organization_description)

## 2. Issues

Issues are circumstances inside or outside the organization that matter for its purpose and
influence whether the AIMS achieves its intended results.

### External issues

| Issue | Effect on the AIMS |
|-------|--------------------|
TO-BE-SET(external_issues)

### Internal issues

| Issue | Effect on the AIMS |
|-------|--------------------|
TO-BE-SET(internal_issues)

### Climate change

The organization has decided whether climate change is a relevant issue for the AIMS. Decision
and reason: TO-BE-SET(climate_change)

## 3. AI systems

The report [AI systems](../reports/ai-systems.md) lists the AI systems that the organization
develops, provides or uses, with their intended purpose and the roles of the organization for
each of them (e.g. [AI customer](roles.md#ai-customer)). It is generated from the register of AI
systems in `registers/ai-systems/`, which contains one entry per AI system.

## 4. Interested parties

Interested parties are persons and organizations that can influence the AIMS or are affected
by it or by the AI systems. The last column states whether the AIMS addresses a requirement
and, if not, why. The requirements can also concern climate change.

| Interested party | Relevant requirements | Addressed by the AIMS |
|------------------|-----------------------|-----------------------|
TO-BE-SET(interested_parties)

## 5. Scope

The scope is determined from the issues in section 2 and the requirements in section 4. It
defines for which activities of the organization the rules, processes and controls of the AIMS
apply.

**Scope statement:** TO-BE-SET(scope_statement)

**Boundaries** (e.g. organizational units, locations, activities and AI systems):

TO-BE-SET(scope_boundaries)

**Exclusions** with reasons: TO-BE-SET(scope_exclusions)

## 6. The AIMS

- **Established and documented:** the AIMS consists of the documents, registers, skills and
  scripts in this repository; the index [`AGENTS.md`](../AGENTS.md) describes its structure.
  The policy [Control of documented information](control-of-documented-information.md) defines
  how they are managed, and the [role catalog](roles.md) who is responsible.
- **Implemented:** the processes of the AIMS are in the directory `processes/`, one
  subdirectory per process. Each process description names the processes it receives results
  from and passes results to.
- **Conformity:** the [requirements map](../iso42001-map.md) shows for every requirement of
  ISO/IEC 42001 how far it is implemented and by which parts of the AIMS.
- **Maintained and improved:** every document is reviewed regularly; the report
  [Documents due for review](../reports/reviews.md) shows the next reviews. Every change of
  the AIMS updates the requirements map, so that open requirements remain visible.
