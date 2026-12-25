# TASK-0041: Risk management for the AI systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0041 |
| **Short description** | Risk management for the AI systems |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0042, TASK-0043 |

## Motivation

An AI management system needs to manage risks (ISO/IEC 42001, chapters 6.1.1 to 6.1.3, 8.2 and
8.3). Today, the AIMS template has neither a process nor a register for them, and all these
requirements are `open` in `iso42001-map.md`. The organization needs a standard risk management
system that it can use without designing its own: simple to apply, with comparable results, and
related to its AI systems.

## Task description

Create a standard risk management system in the AIMS template. The architecture already plans it:
a register of risks in `registers/`, the ID prefix `RISK-` and the front matter of a risk
(`aims-development/doc/architecture.md`, topics 2 and 3).

**Requirements of the user**

- **Classification:** each risk is classified in probability and potential damage, using a number
  from 1 (low) to 3 (high).
- **Risk class and policy:** from these two properties, a risk class and a policy to handle the
  risk are derived.
- **Activities:** for a risk, mitigation activities can be performed, which are also part of the
  AIMS.
- **Regular evaluation:** a risk is evaluated regularly, depending on its risk class, and it
  should change its class because of the activities.
- **AI systems:** the risks should be AI related, thus they reference AI systems, i.e. entries of
  the register of TASK-0025.
- **AIMS itself:** opportunities, and the risks of the AIMS itself that do not concern an AI
  system, are covered as well, so that 6.1.1 is covered completely (decision of the user,
  2026-12-25).

**Parts to create**

- **Risk criteria**, defined in one document (e.g. a policy in `policy/`): what the numbers 1 to 3
  mean for probability and for damage, the matrix that gives the risk class, and for every
  class how the risk is handled, who may accept it and how often it is evaluated. The damage
  considers the organization, individuals and society. Proposal to be decided by the user:

  | Probability × damage | Risk class | Handling | Evaluation |
  |----------------------|------------|----------|------------|
  | 1, 2                 | low        | accept and observe | every 12 months |
  | 3, 4                 | medium     | mitigate, or accept with a reason | every 6 months |
  | 6, 9                 | high       | mitigate; acceptance only by top management | every 3 months |

- **Process** in `processes/`: identify, classify, handle and evaluate risks again, with the
  responsible roles of the role catalog. A risk is also evaluated outside its interval when
  something important changes, e.g. in an AI system. If the activities do not have the
  intended effect, others are chosen.
- **Register of risks:** one file per risk with a template for new entries, in the way decided in
  TASK-0025. A risk contains at least its description, what it concerns (either at least one AI
  system, referenced by its `AIS-` ID, or explicitly the AIMS itself), probability, damage, the
  handling with its reason, and the history of its evaluations, so that a change of the class can
  be followed.
- **Risks of the AIMS itself:** risks that the AIMS does not achieve its intended results, e.g.
  missing competences or resources. They use the same register, criteria, classes, activities
  and evaluations as the risks of the AI systems.
- **Opportunities:** documented with a description, what they concern (AI systems or the AIMS
  itself), the decision whether to pursue them with its reason, the activities, and the date
  and result of their evaluation. The risk matrix does not apply to them. Propose to the user
  whether they are a register of their own, and how often they are evaluated.
- **Sources:** the process uses the issues and the interested parties of
  `policy/context-of-the-organization.md` and the intended use of the AI systems to find risks
  and opportunities.
- **Mitigation activities:** documented in the AIMS with description, responsible role, due date,
  status and the related Annex A controls (by number only). Propose to the user whether they are
  a register of their own (one activity can serve several risks) or part of the risk. A
  finished activity does not change the class by itself: the next evaluation decides whether
  probability or damage are lower.
- **Derived values:** the risk class is never entered by hand. A script derives it from
  probability and damage. After an evaluation, the script sets `reviewed` and `next_review`
  according to the class, so that due evaluations also appear in `reports/reviews.md`.
- **Reports** of `scripts/reports.py`: an overview of all risks (e.g. class, AI systems,
  handling, open activities, next evaluation), highest class first, with the risks of the AIMS
  itself recognizable as such, and an overview of all opportunities.
- **Checks:** invalid numbers, references to missing AI systems or activities, and a
  risk or an opportunity that names neither an AI system nor the AIMS itself, are found
  automatically.
- **AIMS skills:** create a risk or an opportunity, and evaluate it including its activities.
  The AI proposes risks, opportunities and numbers with reasons and asks the user; the user
  decides. The skills call scripts for the steps that change the AIMS
  (`aims-development/doc/architecture.md`, topic 4).

Let the user decide the open points above before the implementation, and record the decisions in
`aims-development/doc/architecture.md`. The template contains no real risks or opportunities.
Texts of the standard are never copied, only referenced by number.

Out of scope, propose a separate task for each: the statement of applicability (part of 6.1.3),
the AI system impact assessment (6.1.4, A.5), and asking for risks during the setup.

## Acceptance criteria

- [ ] One document defines the numbers 1 to 3 for probability and damage, the class for all nine
      combinations, and for every class the handling, the acceptance and the evaluation
      interval, as decided by the user.
- [ ] The process describes how risks are identified, classified, handled and evaluated again,
      and how opportunities are identified, decided, pursued and evaluated; it names the sources
      and a role of the role catalog for every step.
- [ ] The register of risks and the documentation of the opportunities and activities exist with
      their templates and without real entries.
- [ ] A script derives the class; a test checks all nine combinations and that values other than
      1, 2 and 3 are refused.
- [ ] A test evaluates a risk again after a finished activity with a lower probability: the class
      and `next_review` change, and the former evaluation is still visible in the risk.
- [ ] Tests check that a risk or an opportunity that names neither an AI system nor the AIMS
      itself, or that names an unknown AI system or an unknown activity, is reported as an
      error, and that a risk of the AIMS itself without an AI system is accepted.
- [ ] The overviews of the risks (sorted by class) and of the opportunities are generated and up
      to date after every commit; `reports/reviews.md` lists the next evaluation of every risk
      and opportunity that is not withdrawn.
- [ ] The AIMS skills to create and to evaluate a risk or an opportunity are listed in
      `AGENTS.md`, section "Operating the AIMS".
- [ ] In a temporary copy of the repository, a risk of an AI system, a risk of the AIMS itself and
      an opportunity are each created, handled by an activity and evaluated again; afterwards
      `aims-development/scripts/check.sh` passes in the copy.
- [ ] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.1.1, 6.1.2,
      6.1.3, 8.2 and 8.3); requirements that are only partly covered are not `implemented`.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:24+0100 | open   | Task created  |
