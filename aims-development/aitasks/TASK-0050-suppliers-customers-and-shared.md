# TASK-0050: Suppliers, customers and shared responsibilities

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0050 |
| **Short description** | Suppliers, customers and shared responsibilities |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0042 |

## Motivation

Many organizations buy AI systems or parts of them, or provide them to customers. It must be clear
who is responsible for what; otherwise nobody takes care of risks between the organizations.
TASK-0025 only records who the suppliers and customers of an AI system are.

## Task description

- **Shared responsibilities:** document per AI system how the responsibilities are divided between
  the organization, its partners, suppliers, customers and other third parties.
- **Suppliers:** a process for the selection and regular evaluation of suppliers of AI systems,
  models, data and services, with criteria that follow from the AI policy, and the reaction to
  problems. Provide a checklist with questions to a supplier.
- **Customers:** a process that considers the expectations and needs of customers, and the
  information they need for the responsible use.
- **External processes:** name the processes, products and services from outside that matter for the
  AIMS, and how they are controlled.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: legal texts of contracts.

## Acceptance criteria

- [ ] The division of the responsibilities is documented for every AI system in the register, or a
      check reports that it is missing.
- [ ] The process and the checklist for suppliers exist; an evaluation is recorded and repeated
      regularly.
- [ ] The process for customers exists and can be left out if the organization has none.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 8.1, A.10.2, A.10.3 and A.10.4).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
