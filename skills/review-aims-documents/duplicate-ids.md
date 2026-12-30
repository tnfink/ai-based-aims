# An ID is used twice

Part of the skill `review-aims-documents`. Correct a duplicate ID after the user has confirmed it:

1. Find out which of the entries was merged last, e.g. with
   `git log --first-parent -m --oneline -- <file>`. This entry gets a new ID, the other one keeps its ID.
2. The new ID is the highest ID of the register plus one. Rename the file with `git mv`, keep its short
   name, and change the key `id`.
3. Search for the old ID in the whole repository. Correct the references that mean the renumbered
   entry; if this is not clear, ask the user.
4. Run `python3 scripts/reports.py` and the check again, and commit everything together directly to the
   main branch. This needs no approval, because the meaning of the entry does not change.
