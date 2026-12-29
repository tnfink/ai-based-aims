---
name: assess-impacts
description: Assess the impacts of an AI system on individuals, groups and society, and have the assessment approved. Use when the user asks for an impact assessment, wants to know whom an AI system can harm or benefit, wants to use a new AI system or change one, retires an AI system, or when an impact assessment is due again. For the handling of risks, use manage-risks.
---

# assess-impacts

Carries out the process `processes/ai-impact-assessment/ai-impact-assessment.md` with the user; read it first.
Not possible before the AIMS is `operational` (key `aims_state` in `AGENTS.md`), because documents cannot be
approved before.

**The user decides.** Propose answers, consequences and numbers with your reasons, marked as proposals. Never
invent facts, never approve anything, and never write names of persons or confidential information into an
assessment: the Git history keeps them permanently.

- First assessment, important change: sections 1 to 4
- The assessment is due again: section 5
- The AI system is retired: section 6

## 1. Prepare

Agree with the user on **one** AI system; `reports/impact-assessments.md` shows those without a valid
assessment. If it is not registered yet, use the skill `add-ai-system` first. Read its entry, its former
assessments, its risks in `reports/risks.md`, and
`templates/registers/ai-system/impact-assessments/impact-assessment.md` with its instructions.

Ask who is involved (experts, people affected), and whether the AI Officer is also the owner of this AI
system: then top management approves.

The working tree must be clean and the main branch up to date. Create a branch, e.g. `impacts-ais-0001`, and
the assessment; the title is the occasion:

```bash
python3 scripts/registers.py new impact-assessment --title "<occasion>" --ai-system <AIS-ID> \
    --approvers "<AI Officer|Top management>"
```

If there is a valid assessment, copy what is still right from it. Never change its file.

## 2. Short questions

Propose an answer with a reason for every short question in one table and let the user correct it. If in
doubt, propose "yes". If all answers are "no", fill in the first section and the section "Result", and
continue with section 4.

## 3. Full assessment

Fill in all sections with the user, one topic at a time: use and misuse, context, affected individuals and
groups, positive consequences, negative consequences. If a source of ISO/IEC 42001 is configured
(`AGENTS.md`), use its guidance on A.5.4 and A.5.5 to find consequences that are missing.

For every negative consequence, propose the damage from 1 to 3 (section 1 of
`processes/ai-risk-management/ai-risk-management.md`). For each one with 2 or 3, enter the ID of a risk
of this AI system. If there is none, create it now in the same branch with the skill `manage-risks`,
sections 2 and 3. If an existing risk is concerned, check whether its number for the damage is still right.

## 4. Record and approve

1. Agree on the result with the user and write the reason into the section "Result". Then:

   ```bash
   python3 scripts/impacts.py evaluate <IMP-ID> --conclusion "<reason in one line>" \
       --result "<acceptable|acceptable with measures|not acceptable>"
   python3 scripts/reports.py
   python3 scripts/registers.py check
   ```

   The script derives the rating and the risks, puts the assessment into effect and withdraws the one that
   was valid before. If something is missing, it names it and changes nothing.
2. If the result is `not acceptable` and the AI system is in use, create an issue to stop the use, with the AI
   system owner as responsible (`python3 scripts/issues.py --help`). Tell the user that the use must stop.
3. Show the user the assessment. After their confirmation, continue in the same branch with the skill
   `review-documents`, step 4, from the commit on; the review is already recorded. The AI Officer or top
   management approves the assessment, the risk owners approve the new or changed risks.

After the merge, remind the user to inform those who have to observe the result.

## 5. Assess again

Ask the AI system owner through the user: have the purpose, the use, the persons affected, the technology,
the data or the law changed? Are there new consequences, or have some occurred? Compare with the assessment
and its risks.

- **The rating or the result changes, or a consequence with 2 or 3 is added:** make a new assessment
  (sections 1 to 4).
- **Otherwise:** correct details in the valid assessment if needed, run the commands of section 4 with the
  same result, show the user the changes, and commit them with `reports/` directly to the main branch
  after their confirmation. The script refuses this if a new assessment is needed; then undo the changes.
  It cannot recognize a consequence that has replaced another one: check this yourself.

## 6. Retirement

When the life cycle state of an AI system becomes `retired`, also set `status: withdrawn` in its valid
assessment by hand, run `python3 scripts/reports.py` and `python3 scripts/registers.py check`, and commit
everything together to the main branch. Never delete an assessment.
