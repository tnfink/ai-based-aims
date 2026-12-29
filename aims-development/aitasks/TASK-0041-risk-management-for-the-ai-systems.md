# TASK-0041: Risk management for the AI systems

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0041 |
| **Short description** | Risk management for the AI systems |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0025, TASK-0042, TASK-0043, TASK-0058, TASK-0060, TASK-0063 |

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
- **AIMS itself:** the risks of the AIMS itself that do not concern an AI system are covered as well
  (decision of the user, 2026-12-25). The opportunities, which 6.1.1 also requires, are in TASK-0066.
- **Risk owner:** each risk has a risk owner, who approves the management of the risk and is
  responsible for it (decision of the user, 2026-12-28).

**Decisions of the user (2026-12-28);** record them in `aims-development/doc/architecture.md`:

- *Numbers:* the highest damage counts, whether it affects the organization, individuals or society.

  | Number | Probability | Damage |
  |--------|-------------|--------|
  | 1 | unlikely within the next years | small, quickly repaired |
  | 2 | possible about once a year | considerable, but can be repaired |
  | 3 | expected several times a year | severe or permanent, e.g. for health, rights or the existence of the organization |

- *Classes:*

  | Probability × damage | Risk class | Handling | Evaluation |
  |----------------------|------------|----------|------------|
  | 1, 2                 | low        | accept and observe | every 12 months |
  | 3, 4                 | medium     | mitigate, or accept with a reason | every 6 months |
  | 6, 9                 | high       | mitigate; acceptance only by top management | every 3 months |

  If the general review interval (`review_interval_months`) is shorter, it applies.
- *Handling:* one of `mitigate`, `avoid`, `transfer` (e.g. to an insurance or a supplier) and `accept`,
  with a reason. `avoid` and `transfer` are possible in every class.
- *Risk owner:* a new role "Risk owner" in the role catalog `policy/roles.md`, in the way of the role "AI
  system owner": it is the `owner` of every risk, and the key `responsible` names the function that holds
  it for this risk. The risk owner has the authority to decide on the measures and their resources.
- *Approval:* the risk owner approves a new risk, i.e. its classification, its handling and the remaining
  risk, and every change of the class or the handling. If a high risk is accepted, top management
  approves it, too. If the risk owner changes, the one named on the main branch before the change
  approves this, as for a change of the approvers. An evaluation that changes neither the class nor the
  handling needs no approval; state this in the policy "Control of documented information".
- *Mitigation activities* are issues in `issues/`, because people carry them out and there should be only
  one place for such work. Issues get an optional due date. A risk lists its issues by their ID and the
  related Annex A controls by number only. One issue can serve several risks. A finished activity does
  not change the class by itself: the next evaluation decides whether probability or damage are lower.
- *Documents:* one process document with the risk criteria and the steps, approved by top management. The
  intervals of the classes are keys in its front matter, as `review_interval_months` in the policy, so
  that scripts and text use the same numbers.
- *Skill:* one AIMS skill, `manage-risks`, creates and evaluates risks; `review-documents` refers to it.
- *Setup:* no question, but the setup always creates an issue "Assess the AI risks", so that it is not
  forgotten, in the way of `setup/objectives-issue.md`.

**Parts to create**

- **Process** in `processes/`: identify, classify, handle and evaluate risks again, with the
  responsible roles of the role catalog. A risk is also evaluated outside its interval when
  something important changes, e.g. in an AI system. If the activities do not have the
  intended effect, others are chosen.
- **Register of risks:** `registers/risks/` with one file per risk, the template
  `templates/registers/risk.md` and an entry in `REGISTERS` of `scripts/registers.py`, which already
  knows references to other entries, dates, optional keys and approving roles (TASK-0060). A risk
  contains at least its description, what it concerns (either at least one AI system, referenced by its
  `AIS-` ID, or explicitly the AIMS itself), probability, damage, the handling with its reason, and the
  history of its evaluations, so that a change of the class can be followed. It can also name the AI
  objectives it endangers, by their `OBJ-` ID (TASK-0043).
- **Risks of the AIMS itself:** risks that the AIMS does not achieve its intended results, e.g.
  missing competences or resources. They use the same register, criteria, classes, activities
  and evaluations as the risks of the AI systems.
- **Sources:** the process uses the issues and the interested parties of
  `policy/context-of-the-organization.md`, the intended use of the AI systems and the AI objectives
  (`registers/objectives/`) to find risks. The skill contains a list of typical risk sources of AI
  systems in own words, as `skills/add-objective/examples.md` does for the objectives.
- **Derived values:** the risk class is never entered by hand. A script derives it from
  probability and damage. An evaluation is recorded by a script, which adds it to the history in the
  entry and sets `reviewed` and `next_review` according to the class, so that due evaluations also
  appear in `reports/reviews.md`. So far, `scripts/review.py` knows only one interval for all documents;
  it must not set a later date for a risk than its class allows.
- **Report** of `scripts/reports.py`: an overview of all risks (e.g. class, AI systems,
  handling, risk owner, open activities, next evaluation), highest class first and without a dependency
  on the current date, with the risks of the AIMS itself recognizable as such.
- **Issues:** `scripts/issues.py` gets the optional due date; existing issues without it stay valid.
- **Checks** of `registers.py check`: invalid numbers, a class that does not match them, references to
  missing AI systems, objectives or issues, and a risk that names neither an AI system nor the AIMS
  itself.
- **AIMS skill:** the AI proposes risks and numbers with reasons and asks the user; the user
  decides. The skill calls scripts for the steps that change the AIMS
  (`aims-development/doc/architecture.md`, topic 4).

The template contains no real risks. Texts of the standard are never copied, only referenced by number.
The texts must be correct with and without a Git server (`setup/no-git-server.md`).

Out of scope: the opportunities (TASK-0066), the statement of applicability (part of 6.1.3; TASK-0045),
the AI system impact assessment (6.1.4, A.5; TASK-0044), and asking for risks during the setup.

## Acceptance criteria

- [x] The process document defines the numbers 1 to 3 for probability and damage, the class for all nine
      combinations, and for every class the handling, the acceptance and the evaluation interval, as
      decided by the user.
- [x] The process describes how risks are identified, classified, handled, approved and evaluated again; it
      names the sources and a role of the role catalog for every step.
- [x] The role "Risk owner" is in the role catalog, and every risk names the function that holds it.
- [x] The register of risks exists with its template and without real entries.
- [x] A script derives the class; a test checks all nine combinations and that values other than
      1, 2 and 3 are refused, and that a class changed by hand is reported.
- [x] A test evaluates a risk again after a finished activity with a lower probability: the class
      and `next_review` change, and the former evaluation is still visible in the risk.
- [x] A test shows that a shorter general review interval applies instead of the interval of the class.
- [x] Tests check that a risk that names neither an AI system nor the AIMS itself, or that names an
      unknown AI system, objective or issue, is reported as an error, and that a risk of the AIMS itself
      without an AI system is accepted.
- [x] `scripts/issues.py` accepts an optional due date and refuses an invalid one; a test covers it.
- [x] The overview of the risks (sorted by class) is generated and up to date after every commit;
      `reports/reviews.md` lists the next evaluation of every risk that is not withdrawn.
- [x] The policy "Control of documented information" states which evaluations need no approval; it is
      correct with and without a Git server.
- [x] The skill `manage-risks` is listed in `AGENTS.md`, section "Operating the AIMS".
- [x] The setup creates the issue "Assess the AI risks".
- [x] In an AIMS that was set up from the template, a risk of an AI system and a risk of the AIMS itself
      are each created, handled by an activity and evaluated again; afterwards
      `aims-development/scripts/check.sh` passes (`aims-development/tests/test_setup_aims.py`).
- [x] The decisions of the user are recorded in `aims-development/doc/architecture.md`.
- [x] `iso42001-map.md` is updated accordingly: the status and the implementation links of every
      ISO/IEC 42001 requirement or Annex A control the change affects (at least 6.1.1, 6.1.2,
      6.1.3, 8.2 and 8.3); requirements that are only partly covered are not `implemented`.
- [x] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-25T14:24+0100 | open   | Task created  |
| 2026-12-28T17:50+0100 | in-work | Implementation started |
| 2026-12-28T17:59+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
