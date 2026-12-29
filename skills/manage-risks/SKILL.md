---
name: manage-risks
description: Find, record, classify, handle and evaluate the risks of the AI systems and of the AIMS itself. Use when the user asks for a risk assessment, risk analysis, risk treatment or risk register, names something that could go wrong with an AI system or the AIMS, plans mitigation activities, or when a risk is due for its evaluation.
---

# manage-risks

Carries out the process `processes/ai-risk-management/ai-risk-management.md` with the user; read it first,
it contains the criteria. Not possible before the AIMS is `operational` (key `aims_state` in `AGENTS.md`),
because documents cannot be approved before.

**The user decides.** Propose risks, numbers and measures with your reasons, marked as proposals. Never
invent facts about the organization, never approve anything, and never write names of persons or
confidential information into an entry or an issue: the Git history keeps them permanently.

- New risks: sections 1 to 4
- A risk is due, or something important has changed: section 5

## 1. Find risks

Agree with the user which AI systems, or the AIMS itself, are looked at now; start with one or two.

Read `reports/risks.md` (existing risks), `reports/objectives.md`, the entries of the AI systems with
their valid impact assessments (`reports/impact-assessments.md`) and
`policy/context-of-the-organization.md`. Use [`risk-sources.md`](risk-sources.md) to find what could go
wrong. Propose the risks in one table: name, AI systems, what can happen and why. Ask the user which ones to
record and what is missing. Few clear risks are better than many similar ones.

## 2. Classify and handle

Propose for all chosen risks in one table, and let the user correct it:

- probability and damage from 1 to 3, each with a reason; the highest damage for the organization, for
  individuals or for society counts. If the impact assessment of the AI system rates the consequence, the
  damage is not lower than this number, unless there is a reason, which the entry names.
- the handling: `mitigate`, `avoid`, `transfer` or `accept`. Accepting a high risk also needs the approval
  of top management.
- the measures and the activities with a responsible function and a due date, and which risk remains
- the related controls of `policy/statement-of-applicability.md`, i.e. those of Annex A and the additional ones
  of the organization. If a necessary control is excluded there, or if a measure needs an additional control,
  use the skill `select-controls`, section 4, in the same branch. If a source of ISO/IEC 42001 is configured
  (`AGENTS.md`), compare the measures with Annex A, so that none is forgotten.
- the AI objectives the risk endangers, if any
- the risk owner: a function that may decide on the measures and their resources. If nobody has been
  chosen, the AI Officer names the risk owner.

## 3. Create the entries

1. The working tree must be clean and the main branch up to date. Create one branch for all new risks, e.g.
   `risks-<short-name>`.
2. Create an issue for every activity that does not exist yet; its body has the sections "Description"
   and "Acceptance criteria" (`python3 scripts/issues.py --help`):

   ```bash
   python3 scripts/issues.py new "<activity>" --responsible "<function>" --due <YYYY-MM-DD> --body <file>
   ```

3. Create every risk. Leave out `--ai-systems` for a risk of the AIMS itself, and `--objectives`,
   `--controls` and `--activities` if there are none:

   ```bash
   python3 scripts/registers.py new risk --title "<name>" --concerns "<AI systems|AIMS>" \
       --ai-systems "<ID>, <ID>" --objectives "<ID>" --probability <1-3> --damage <1-3> \
       --handling <handling> --controls "<ID>, <ID>" --activities "<ISSUE-ID>" \
       --responsible "<risk owner>"
   ```

   The script derives the class and the approving roles; never enter them by hand.
4. Replace "Not known yet." in the sections by the answers of the user.
5. Record the first evaluation, with the same numbers:

   ```bash
   python3 scripts/risks.py evaluate <RISK-ID> --probability <1-3> --damage <1-3> \
       --conclusion "<reason in one line>"
   ```

6. Update and check: `python3 scripts/reports.py`, `python3 scripts/registers.py check`,
   `python3 scripts/issues.py check`.

## 4. Have them approved

Show the user the entries. After their confirmation, continue in the same branch with the skill
`review-documents`, step 4, from the commit on; the review is already recorded. In its table of the
approvals, name for every risk the function in the key `responsible`. If `approvers` also contains
top management, **both** must approve. If a risk is refused, correct it in the branch or take it out.

After the merge, remind the user that the risk owner informs those who have to apply the measures.

## 5. Evaluate a risk again

1. Read the entry, its earlier evaluations and its issues. Ask the risk owner through the user: does the risk
   still exist, what has changed, which activities are finished, and did the measures have the intended
   effect? A finished activity alone is no reason for a lower number.
2. Propose the new numbers, the handling and a conclusion with reasons. If the measures do not work,
   propose others. After the user has decided, record it:

   ```bash
   python3 scripts/risks.py evaluate <RISK-ID> --probability <1-3> --damage <1-3> \
       [--handling <handling>] --conclusion "<result and what follows, in one line>"
   ```

   Never change earlier rows of the table. Adapt the sections, `controls` and `activities` by hand if
   needed, create new issues as in section 3, and update and check as described there.
3. The script prints whether an approval is needed:
   - **No approval:** show the user the changes and commit them, together with `reports/`, directly to the
     main branch after their confirmation.
   - **Approval needed:** create a branch now, before the commit, and continue with section 4.

These changes need an approval as well:

- **New risk owner:** change `responsible`. The risk owner named on the main branch approves it.
- **The risk no longer exists:** record a last evaluation with the reason, then set `status: withdrawn` by
  hand. Never delete an entry: it is evidence.
