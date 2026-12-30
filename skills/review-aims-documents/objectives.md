# AI objectives (`registers/objectives/`)

Part of the skill `review-aims-documents`; "step 4" means section 4 of its [`SKILL.md`](SKILL.md).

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
