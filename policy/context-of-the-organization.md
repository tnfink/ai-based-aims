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
systems in `registers/ai-systems/`, which contains one directory with one entry per AI
system.

## 4. Interested parties

Interested parties are persons and organizations that can influence the AIMS or are affected
by it or by the AI systems. The last column states whether the AIMS addresses a requirement
and, if not, why. "Yes" means that the AIMS takes the requirement into account; the
[requirements map](../iso42001-map.md) shows how far it is implemented. The requirements can also
concern climate change.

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
  scripts in this repository; the table below describes its structure. The policy
  [Control of documented information](control-of-documented-information.md) defines how they are
  managed, and the [role catalog](roles.md) who is responsible.
- **Implemented:** the processes of the AIMS are in the directory `processes/`, one
  subdirectory per process. Each process description names the processes it receives results
  from and passes results to.
- **Conformity:** the [requirements map](../iso42001-map.md) shows for every requirement of
  ISO/IEC 42001 how far it is implemented and by which parts of the AIMS.
- **Maintained and improved:** every document is reviewed regularly; the report
  [Documents due for review](../reports/reviews.md) shows the next reviews. Every change of
  the AIMS updates the requirements map, so that open requirements remain visible.

### Structure of the AIMS

The AIMS is structured by its processes: what belongs to one process is in one directory. Documents
used by several processes, e.g. policies and registers, have directories of their own.

| Directory or file | Content |
|-------------------|---------|
| [`policy/`](../policy/) | Policies that apply to the whole AIMS: this document, the [AI policy](ai-policy.md), [Control of documented information](control-of-documented-information.md), the [role catalog](roles.md) and the [statement of applicability](statement-of-applicability.md) |
| [`processes/`](../processes/) | One subdirectory per AIMS process with its description and its records |
| [`registers/`](../registers/) | Registers: lists that the organization keeps up to date, one subdirectory per register and one file per entry. In the register of the [AI systems](../registers/ai-systems/), each AI system has a directory of its own, which also contains the records that belong only to this AI system |
| [`issues/`](../issues/) | Issue tracker: problems, questions and requests from the operation of the AIMS that have to be solved, one file per issue with its state; not the external and internal issues of section 2 |
| [`templates/`](../templates/) | Templates for new documents and register entries, in the same structure as the AIMS |
| [`reports/`](../reports/) | Overviews that a script generates from the documents, e.g. the [documents due for review](../reports/reviews.md) and the [AI systems](../reports/ai-systems.md) |
| [`iso42001-map.md`](../iso42001-map.md) | Requirements map: the status of every requirement of ISO/IEC 42001 and the parts of the AIMS that implement it |
| [`skills/`](../skills/) | Instructions with which an AI assistant helps to carry out the processes, one subdirectory per skill |
| [`scripts/`](../scripts/) | Programs that change and evaluate the documents in a uniform way, e.g. to generate the reports |
| `.githooks/` | Automatic steps when a change is saved in Git: the reports are updated |
| `.github/workflows/` | Automatic checks of every change; only needed on GitHub |

The directory `aims-development/` does not belong to the AIMS itself. It contains the files used to
change the AIMS: development tasks, technical documentation, tests and development scripts. The
directory `skills/` also contains the skills for this work.
