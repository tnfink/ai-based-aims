# TASK-0021: Policy 7.5: direct minor changes, approver in metadata

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0021 |
| **Short description** | Policy 7.5: direct minor changes, approver in metadata |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0016 |

## Motivation

The policy "Control of documented information" (`aims-template/policy/control-of-documented-information.md`,
TASK-0016) requires that every change of an AIMS document is made in a branch and merged by a
pull request (merge request), and the branch protection allows changes of the main branch only
by approved pull requests. For minor changes, such as fixing a typo, this is more effort than
it is worth and slows down the maintenance of the AIMS. In addition, the policy says that an
approval is given by "a person authorized to approve AIMS documents", but no document states
who this is: an auditor and the people working in the AIMS cannot see from a document who may
approve it. The policy should therefore be slightly changed.

## Task description

Change the policy "Control of documented information" slightly (user's wording):

- **Minor changes directly in the main branch:** minor changes that do not change the
  semantics can be done directly in the main branch without a merge request. Define in the
  policy what counts as such a minor change (e.g. typos, wording, formatting, broken links)
  and that every change that changes the meaning of a document with `approval: yes` still
  needs a pull request. The rule applies to all documents, including those with
  `approval: yes`, because a change that does not change the semantics does not change what
  was approved (user decision).
  The author of a change decides whether it is minor and is responsible for it; Git records
  who changed what.
- **Branch protection:** the Git server cannot tell minor changes from other changes. The
  roles with write access to the AIMS repository may push directly to the main branch (user
  decision); replace the statements that the branch protection allows changes of the main
  branch only by approved pull requests.
- **Documents without approval:** every change of a document with `approval: no`, also a
  change of its meaning, can be pushed directly to the main branch (user decision). Pull
  requests are required only for documents with `approval: yes`.
- **Reviews without a change of content:** a review that leads to no change of the content
  (it updates `reviewed` and `next_review`, and may set `status: active`) is made by pull
  request if the document needs an approval (`approval: yes`); otherwise it can be pushed
  directly to the main branch like every other change of such a document (user decision).
- Adapt all statements that conflict with this, at least section 4 (creating and changing
  documents), section 5 (review and approval, branch protection), section 7 (protection,
  branch protection) and section 8 (deletion by pull request), so that the policy stays
  consistent.
- **Approver in the metadata:** if an approval is needed (`approval: yes`), the metadata
  (front matter) of the document should contain an entry defining who is allowed to give an
  approval. Use the key `approvers` with a list of roles, e.g. `approvers: [AIMS owner]`; any
  one of the listed roles may approve (user decision). Roles, not names, so that a change of
  people does not require a change of the documents. Define the key, its format and when it
  is required (required and non-empty with `approval: yes`; empty or absent with
  `approval: no`) in the table of section 3 and use it in section 5.
- Add the new key to the front matter of every template document that has `approval: yes`
  (today the policy itself and `aims-template/iso42001-map.md`) with a generic role (e.g.
  the AIMS owner), since the values of the organization are asked by TASK-0017.
- Record the changed conventions in `doc/architecture.md`, topic 3 (table of meta information
  keys, example front matter, the rule on approvals by pull request) and in the section
  *Conventions* of `aims-template/AGENTS.md`.
- Update the tests in `tests/test_generator.py`: `META_KEYS` is checked as a subset of the
  front matter keys of every document, so the new key, which is required only with
  `approval: yes`, needs its own check (e.g. the generated policy and requirements map, both
  `approval: yes`, have `approvers` with a non-empty list).
- Out of scope: asking the organization who approves and filling it in (TASK-0017); scripts
  that enforce or report the new rules; the general validation of the front matter of all
  template documents (TASK-0009, which should then also check `approvers`).

## Acceptance criteria

- [x] The policy allows minor changes that do not change the semantics directly in the main
      branch without a merge request for all documents and defines what a minor change is.
- [x] The policy states that every change of a document with `approval: no` can be pushed
      directly to the main branch, and that all other changes of a document with
      `approval: yes` are made by pull request.
- [x] The policy states that the roles with write access may push directly to the main
      branch; no statement says that the main branch can only be changed by approved pull
      requests.
- [x] The policy states that a review without a change of content is made by pull request
      for documents with `approval: yes` and can be pushed directly for documents with
      `approval: no`.
- [x] No statement in the policy contradicts the rule for minor changes (sections 4, 5, 7 and
      8 checked).
- [x] The table of section 3 of the policy defines the key `approvers` (list of roles), its
      format and that it is required and non-empty with `approval: yes`; section 5 refers to
      it.
- [x] Every document in `aims-template/` with `approval: yes` contains `approvers` with at
      least one role.
- [x] `doc/architecture.md`, topic 3, and the section *Conventions* of
      `aims-template/AGENTS.md` describe the key `approvers`, the rule for minor changes, the
      rule for documents with `approval: no` and the rule for reviews without a change of
      content.
- [x] A test in `tests/test_generator.py` checks that the generated policy and requirements
      map contain `approvers` with a non-empty list, and `scripts/test.sh` passes.
- [x] The requirements map `aims-template/iso42001-map.md` is updated accordingly: the status
      and the implementation links of every ISO/IEC 42001 requirement or Annex A control the
      change affects (at least 7.5).

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-15T15:47+0100 | open   | Task created  |
| 2026-12-16T11:56+0100 | in-work | Implementation started |
| 2026-12-16T11:56+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
