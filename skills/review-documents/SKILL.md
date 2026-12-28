---
name: review-documents
description: Review and approve the documents of the AIMS. Use when the user asks to review or approve AIMS documents, to start the first approval after the setup, to put drafts into effect, or which documents are due for review. For the technical documentation in aims-development/doc/, use review-documentation instead.
---

# review-documents

Guides the organization through the reviews of its AIMS documents: the first approval after the
setup, the regular reviews, and the reviews of register entries. The rules are in
`policy/control-of-documented-information.md`, sections 4 and 5; read them first. Not possible
before the AIMS is `operational` (key `aims_state` in `AGENTS.md`).

**Only persons review and approve.** Never approve a document, never assume an approval, and never
merge without one. You prepare the review, record it and check that nothing is missing.

## 1. Choose the documents

1. The working tree must be clean and the main branch up to date.
2. Run `python3 scripts/review.py due`. It lists all documents due today with their owner and
   approvers. For the first approval, these are all drafts.
3. Agree with the user which of them are reviewed now. For the first approval, propose all of them.
4. For documents with `approval: yes`, every role in `approvers` that is to approve needs a holder
   in `policy/roles.md`. If there is none (e.g. "not assigned yet"), ask who holds the role. Enter the
   holder in the branch of step 4, so that the change is part of the same approval.

## 2. Review the content

For every document, help its owner to check that it is suitable and adequate: correct, complete,
understandable and consistent with the other documents, and that external documents it uses are
still valid. Name contradictions, outdated statements and gaps that you find, and propose changes.
The owner decides. For an entry of the register of AI systems, the owner is the function in the key
`responsible`; ask in particular whether the life cycle state is right. List for every entry the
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
   document, one person in one of these roles must approve. If the branch changes `approvers`, or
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

1. The approvers read the changes, e.g. in the branch or as a PDF export.
2. Ask the user for every document who approved it, in which role and when.
3. When every document has its approval, merge the branch into the main branch with
   `git merge --no-ff`. The message names the approvers, their roles, the documents and the dates.
   Delete the merged branch.

If an approval is refused, make the requested changes in the branch and ask for the approval again,
or take the document out of the branch.

## 5. Check and report

Run `python3 scripts/review.py due` on the main branch. Tell the user which documents are in force
now, when their next review is, and which documents are still due and why.
