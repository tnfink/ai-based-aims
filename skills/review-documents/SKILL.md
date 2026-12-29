---
name: review-documents
description: Review and approve the documents of the AIMS. Use when the user asks to review or approve AIMS documents, to start the first approval after the setup, to put drafts into effect, which documents are due for review, to extend or end an exception, or to evaluate, change, finish or drop an AI objective. For the technical documentation in aims-development/doc/, use review-documentation instead.
---

# review-documents

Guides the organization through the reviews of its AIMS documents: the first approval after the
setup, the regular reviews, and the reviews of register entries, including the approval, the
extension and the end of exceptions (section 5) and the evaluation of AI objectives (section 6). For
the evaluation of risks (`registers/risks/`), use the skill `manage-risks`, and for impact
assessments of AI systems the skill `assess-impacts`; `review.py done` refuses both. The rules are in
`policy/control-of-documented-information.md`, sections 4 and 5; read them first. Not possible
before the AIMS is `operational` (key `aims_state` in `AGENTS.md`).

**Only persons review and approve.** Never approve a document, never assume an approval, and never
merge without one. You prepare the review, record it and check that nothing is missing.

## 1. Choose the documents

1. The working tree must be clean and the main branch up to date.
2. Run `python3 scripts/review.py due`. It lists all documents due today with their owner and
   approvers. For the first approval, these are all drafts.
3. Agree with the user which of them are reviewed now. For the first approval, propose all of them
   except `policy/statement-of-applicability.md`: it is based on the impact assessments and the risks, and stays
   a draft until it is completed with the skill `select-controls`.
4. For documents with `approval: yes`, every role in `approvers` that is to approve needs a holder
   in `policy/roles.md`. If there is none (e.g. "not assigned yet"), ask who holds the role. Enter the
   holder in the branch of step 4, so that the change is part of the same approval.

## 2. Review the content

For every document, help its owner to check that it is suitable and adequate: correct, complete,
understandable and consistent with the other documents, and that external documents it uses are
still valid. Name contradictions, outdated statements and gaps that you find, and propose changes.
The owner decides. For an entry of the register of AI systems, the owner is the function in the key
`responsible`; ask in particular whether the life cycle state is right. If it
becomes `retired`, its valid impact assessment is withdrawn in the same commit (skill `assess-impacts`,
section 6). List for every entry the
headings of the sections that are still "Not known yet." and ask whether anything of it is known now.
This is a hint: missing information does not prevent the review.

For `policy/context-of-the-organization.md`, compare the uses of AI described in its section 1 with
`reports/ai-systems.md`. Name uses that are missing or no longer correct and propose a correction.
Section 1 describes the uses in a few sentences; it does not have to name every AI system.

Ask the user to confirm for every document that its owner has reviewed it. Leave out documents
without this confirmation.

## 3. Documents with `approval: no`, e.g. entries of AI systems

Do this before step 4, directly on the main branch:

1. Make the agreed changes and record the review:

   ```bash
   python3 scripts/review.py done <file> <file>
   python3 scripts/reports.py
   ```

   The script sets `status: active`, so a draft takes effect, and calculates the next review; do not
   calculate dates yourself. If the owner wants an earlier one, add `--next-review <YYYY-MM-DD>`.
2. Show the user the changes. After their confirmation, commit them together with `reports/`.

## 4. Documents with `approval: yes`

Use one branch for all documents, even if their approvers differ.

1. Create the branch, e.g. `review-<YYYY-MM-DD>`, make the agreed changes there and record the
   review with the same commands as in step 3. The new status takes effect only with the merge.
2. Show the user the changes, and commit them together with `reports/` after their confirmation.
3. Prepare a table with every document, the roles in its `approvers` and their holders. For every
   document, one person in one of these roles must approve. For a risk, all roles
   in `approvers` of the branch must approve; the risk owner is the function in `responsible` (on the
   main branch, if the branch changes it). For all other documents: if the branch changes `approvers`, or
   `approval` from `yes` to `no`, the table contains the roles of the version on the main branch
   (`git show main:<file>`): they approve the change, also for a draft.

Then continue as section 5 of the policy describes, with or without a Git server.

**With a Git server:**

1. Ask the user whether you may push the branch. Then the user creates the pull request (merge
   request) on the Git server, or you do it with a tool of the Git server if the user wants that.
   Its description names the reason and contains the table.
2. The approvers approve the pull request on the Git server. If the Git server does not let an
   approver approve a pull request they created themselves, they write a comment in it that names
   their role and the documents they approve.
3. The pull request is merged only when every document in the table has its approval. If you cannot
   see the approvals yourself, ask the user. If the documents change after an approval, the
   approvers approve again.
4. Update the local main branch and delete the merged branch.

**Without a Git server:**

1. The approvers read the changes, e.g. in the branch or as an export: with the branch checked out,
   `python3 scripts/export.py <files> -o <file>.html` creates an HTML file, which a browser can print to
   a PDF.
2. Ask the user for every document who approved it, in which role and when.
3. When every document has its approval, merge the branch into the main branch with
   `git merge --no-ff`. The message names the approvers, their roles, the documents and the dates.
   Delete the merged branch.

If an approval is refused, make the requested changes in the branch and ask for the approval again,
or drop the change: take the document out of the branch. Until an approval, the version on the main
branch stays valid: a document in force stays in force unchanged, and a draft stays a draft.

## 5. Exceptions (`registers/exceptions/`)

An exception applies from `start` to `end`, both days included. Its owner is the AI Officer. The
script `review.py` sets its next review at the latest to its end date.

**Approval of a new exception:** the skill `add-exception` has already created the entry in a branch of
its own. Continue there with step 4. The approver is the role in `approvers`. Directly before the merge,
check that `start` has not passed: an exception is approved in advance. Otherwise move `start` and, if
the user wants it, `end`, record the review again and ask for the approval again. If the exception is
refused, delete the branch without merging it.

**When an exception is due,** compare `end` with today's date.

*Its end date has not passed yet:* ask the user what applies:

- **Continue until the end date:** if `end` is later than today, this is a regular review: check that the
  reason and the conditions still hold, and continue with step 4. If `end` is today, there is nothing
  to change; the exception is ended from tomorrow on.
- **Extend:** set a later `end` and continue with step 4. The new approval is needed before the old end
  date has passed. If it comes too late, create a new exception with the skill `add-exception`.
- **End earlier:** set an earlier `end`, at the earliest today, and continue with step 4, because this
  needs an approval.

*Its end date has passed:* the exception no longer applies, and `review.py done` refuses it. After the
user has confirmed it, set `status: withdrawn` by hand directly on the main branch, run
`python3 scripts/reports.py` and `python3 scripts/registers.py check`, and commit the entry together with
`reports/`. This needs no approval. Never delete the entry: it is evidence.

## 6. AI objectives (`registers/objectives/`)

The owner of every objective is the AI Officer; the key `responsible` names the function that works on
it. The script `review.py` sets the next review at the latest to the due date (`due`).

**Approval of a new objective:** the skill `add-objective` has already created the entry in a branch of its
own. Continue there with step 4.

**Evaluation of an objective in force** (`status: active`), when it is due or whenever the user wants it.
It needs no approval and is made directly on the main branch:

1. Ask the user for the measured value or the result, and where it comes from. Never invent or estimate
   one.
2. Discuss with the user what follows: is the objective on track, do the measures work, and does the
   objective still fit the AI policy, the requirements that apply and the AI systems?
3. Add a row to the table in the section "Evaluation" with the date, the measured value and the
   conclusion. Never change or delete earlier rows.
4. Run `python3 scripts/review.py done <file>`.
5. If the objective is finished, set `progress` to `achieved` or `not achieved` and `status: withdrawn` by
   hand. An objective that is not achieved but still wanted stays `open` and is extended, see below.
6. Run `python3 scripts/reports.py` and `python3 scripts/registers.py check`, show the user the changes, and
   commit them after their confirmation.

**Changes that need the approval of top management:** make them in a branch and continue with step 4.

- **Extend or change:** change `due`, the target or other contents, and give the reason in the commit
  message.
- **Drop:** record the review with `review.py done`, then set `progress: dropped` and `status: withdrawn` by
  hand, and add a row with the reason to the table of the evaluations.

Never delete an objective: it is evidence. After an approval, remind the user that the AI Officer informs
the people concerned (section 7 of the AI policy).

## 7. Check and report

**After every merge,** with or without a Git server, run `python3 scripts/registers.py check` on the
main branch. Two branches can have created the same ID: Git merges both files without a warning,
because their names differ. If an ID is used twice, correct it after the user has confirmed it:

1. Find out which of the entries was merged last, e.g. with
   `git log --first-parent -m --oneline -- <file>`. This entry gets a new ID, the other one keeps its ID.
2. The new ID is the highest ID of the register plus one. Rename the file with `git mv`, keep its short
   name, and change the key `id`.
3. Search for the old ID in the whole repository. Correct the references that mean the renumbered
   entry; if this is not clear, ask the user.
4. Run `python3 scripts/reports.py` and the check again, and commit everything together directly to the
   main branch. This needs no approval, because the meaning of the entry does not change.

**Then** run `python3 scripts/review.py due` on the main branch. Tell the user which documents are in force
now, when their next review is, and which documents are still due and why.
