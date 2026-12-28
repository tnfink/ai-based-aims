# TASK-0042: AI policy and commitment of top management

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0042 |
| **Short description** | AI policy and commitment of top management |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0020, TASK-0023 |

## Motivation

The AI policy states what the organization wants to achieve with AI and which principles it
follows. It is the basis of the AI objectives, the risk assessment and the rules for development
and use. The AIMS template has no AI policy, and nothing shows the commitment of top management.

## Task description

- **AI policy:** add an AI policy, `policy/ai-policy.md` with the ID `POL-0004`, that fits the purpose of the organization, gives a
  framework for the AI objectives, and contains the commitments to meet the applicable
  requirements and to improve the AIMS continually. Provide a standard text the organization
  can adapt, e.g. with principles for the responsible use of AI.
- **Other policies:** the policy names the other policies of the organization that AI affects
  (e.g. information security, data protection) and how they fit together.
- **Approval, communication and review:** top management approves the policy (`approvers`), and the
  AI Officer is its owner. The interval and the steps of the review and the approval are those of the
  policy "Control of documented information"; do not repeat them. Describe how it is
  communicated in the organization and made available to interested parties, and when it is
  reviewed, also outside the regular interval.
- **Commitment of top management:** describe what top management does for the AIMS (e.g. provides
  resources, integrates the AIMS into the business processes, supports the other roles) and
  where the evidence for it is found. Name only evidence that already exists in the AIMS, e.g. the
  approvals of top management; later tasks add more, e.g. the management review (TASK-0051).
  Therefore 5.1 becomes `partial` in the requirements map.
- **Fitting into the existing AIMS:**
  - the texts must be correct with and without a Git server, or their passages are added to
    `setup/no-git-server.md`;
  - a new setup task is inserted before `finish-setup`, which is renumbered (`setup/README.md`),
    also in the tests and texts that name its ID;
  - the first approval includes the new document without a change of the skill `review-documents`,
    because the script finds the drafts by their front matter;
  - extend the tests that name the policies, the placeholders and the number of documents to approve.
- **Decisions of the user (2026-12-28);** record them in `aims-development/doc/architecture.md`:
  - *Tasks of top management:* a new section in `policy/roles.md` with a table "task - evidence". The
    AI policy stays short and can be given to interested parties without internal details.
  - *Standard text:* complete, with six principles that the organization confirms or changes: people
    stay responsible; fairness; transparency; data protection and confidentiality; safety and
    reliability; lawful and intended use only. Only the parts that differ in every organization are
    placeholders.
  - *Setup:* a new setup task after the one for the AI systems, because the policy depends on them and
    on the context of the organization. It asks four questions, with proposals from the earlier
    answers:
    1. What does the organization want to achieve with AI?
    2. Do the principles fit?
    3. Which other policies does AI affect, and how? "None" is a possible answer.
    4. How do the employees and the interested parties get the policy? *Proposal:* the employees are
       informed after every approval, others receive it on request from the AI Officer.
  - *Exceptions from the policy:* the AI Officer decides on an exception before it starts, with a
    reason and an end date. Exceptions from legal requirements are not possible. This task only adds
    the rule to the policy; the register of exceptions is a separate task. Until then, A.2.2 is
    `partial`.
  - *Review outside the interval:* the policy lists the triggers: new kinds of AI use, changed laws or
    strategy, serious incidents, and results of the management review. For the review itself, it links
    to section 5 of the policy "Control of documented information". It contains no diagram.
  - *AIMS skill:* no new one; `review-documents` covers the review and the approval.
- **Rules:** follow `aims-development/doc/architecture.md` (topics 2 to 6). Changes of the AIMS
  are made by scripts where possible, and roles come from the role catalog. The template
  contains no invented facts about an organization. ISO/IEC 42001 is referenced only by number,
  never copied; consult the configured source.

Out of scope: the AI objectives themselves (TASK-0043), detailed rules for the life cycle and the use
of AI systems (TASK-0046), the communication plan of the whole AIMS and the awareness of the employees
(TASK-0048), the management review (TASK-0051), and the register of exceptions.

## Acceptance criteria

- [x] `policy/ai-policy.md` contains the contents above; its owner is the AI Officer, its approver is
      top management, and a test checks both.
- [x] The AI policy contains the six principles, the rule on exceptions and the triggers for a review
      outside the interval.
- [x] `policy/roles.md` describes the tasks of top management and where the evidence is found.
- [x] The new setup task asks the four questions above.
- [x] The setup fills in the new documents and leaves no placeholder; the first approval in the setup
      test includes the AI policy.
- [x] The decisions of the user are recorded in `aims-development/doc/architecture.md`; new
      skills and registers are listed in `AGENTS.md`, section "Operating the AIMS", or at the
      place it refers to.
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 5.1, 5.2, A.2.2, A.2.3 and A.2.4).
- [x] `aims-development/scripts/check.sh` passes, also in an AIMS that was set up from the template
      (`aims-development/tests/test_setup_aims.py`).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:32+0100 | open   | Task created  |
| 2026-12-28T16:22+0100 | in-work | Implementation started |
| 2026-12-28T16:23+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
