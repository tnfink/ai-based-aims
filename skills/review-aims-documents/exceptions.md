# Exceptions (`registers/exceptions/`)

Part of the skill `review-aims-documents`; "step 4" means section 4 of its [`SKILL.md`](SKILL.md).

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
