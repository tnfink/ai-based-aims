# TASK-0042: AI policy and commitment of top management

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0042 |
| **Short description** | AI policy and commitment of top management |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0020, TASK-0023 |

## Motivation

The AI policy states what the organization wants to achieve with AI and which principles it
follows. It is the basis of the AI objectives, the risk assessment and the rules for development
and use. The AIMS template has no AI policy, and nothing shows the commitment of top management.

## Task description

- **AI policy:** add an AI policy to `policy/` that fits the purpose of the organization, gives a
  framework for the AI objectives, and contains the commitments to meet the applicable
  requirements and to improve the AIMS continually. Provide a standard text the organization
  can adapt, e.g. with principles for the responsible use of AI.
- **Other policies:** the policy names the other policies of the organization that AI affects
  (e.g. information security, data protection) and how they fit together.
- **Approval, communication and review:** top management approves the policy. Describe how it is
  communicated in the organization and made available to interested parties, and when it is
  reviewed, also outside the regular interval.
- **Commitment of top management:** describe what top management does for the AIMS (e.g. provides
  resources, integrates the AIMS into the business processes, supports the other roles) and
  where the evidence for it is found.
- **Decisions of the user:** propose options for the open points above and for the form (document,
  process, register, report, skill), let the user decide, and record the decisions in
  `aims-development/doc/architecture.md`. Also decide what the organization answers during the setup
  (`setup/README.md`) and what it does with an AIMS skill during operation.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: the AI objectives themselves (separate task), detailed rules for the life cycle
and the use of AI systems.

## Acceptance criteria

- [ ] `policy/` contains an AI policy with the contents above; top management is its approver.
- [ ] The AIMS describes the tasks of top management and where the evidence is found.
- [ ] The setup leaves no placeholder in the new documents.
- [ ] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 5.1, 5.2, A.2.2, A.2.3 and A.2.4).
- [ ] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
