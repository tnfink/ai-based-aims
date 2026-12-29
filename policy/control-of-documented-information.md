---
id: POL-0001
type: policy
title: Control of documented information
iso: [7.5]
owner: AI Officer
status: draft
approval: yes
approvers: [AI Officer]
reviewed:
next_review:
review_interval_months: TO-BE-SET(review_interval_months)
---
# Control of documented information

This policy defines how the documented information of the AI management system (AIMS) is
created, changed, reviewed, approved, made available, protected and kept (ISO/IEC 42001,
chapter 7.5). It applies to every document of this AIMS repository and to the documented
information of external origin that the AIMS uses.

Overview of the key features; the sections contain the complete rules. A change of a rule also
changes its row in this table.

| Topic | Rule | Section |
|-------|------|---------|
| Documents | Markdown files in Git; the main branch is the only valid version | [2](#2-documents-are-markdown-files-in-git) |
| Git server | TO-BE-SET(git_server), <TO-BE-SET(git_server_url)> | [2](#2-documents-are-markdown-files-in-git) |
| Meta information | In the front matter of every document | [3](#3-identification-and-meta-information) |
| Changes | By pull request; minor changes and changes of documents that need no approval directly on the main branch | [4](#4-creating-and-changing-documents) |
| Approval | By a person in one of the roles in `approvers`, on the Git server | [5](#5-review-and-approval) |
| Review | At the latest on the date in `next_review`; interval in months: key `review_interval_months` in the front matter of this policy | [5](#5-review-and-approval) |
| People without access to the Git server | TO-BE-SET(document_copies) | [6](#6-availability-and-distribution) |
| Retention of records | TO-BE-SET(retention_period), if nothing else is defined | [8](#8-retention-and-disposal) |

## 1. Which documented information the AIMS contains

The AIMS contains the documented information that ISO/IEC 42001 requires and the documented
information that the organization decides it needs for an effective AIMS: policies, process
descriptions, templates, register entries and records. The
[ISO/IEC 42001 requirements map](../iso42001-map.md) shows which documents implement which
requirement. The organization decides how much documentation it needs, depending on its size,
the complexity of its processes and the competence of its people; it keeps the AIMS as small
as possible.

The issues in the directory [`issues/`](../issues/) are work items, e.g. problems and questions to be
solved, and not documents in the sense of this policy. They are Markdown files in Git, too, but the
rules of the sections 3 to 5 do not apply to them: their front matter has other keys, each of them
contains a history of its states, and they need neither a review nor an approval. Changes are
committed directly to the main branch. Solved issues stay in the directory as evidence. Issues
contain no confidential information and no names of persons, because the Git history keeps them
permanently.

## 2. Documents are Markdown files in Git

- Every AIMS document is a Markdown file (UTF-8 text) in the Git repository of the AIMS. Plain
  text keeps the documents readable without special software for as long as they are kept.
- Git provides the versioning: every change is a commit with author, date and description, and
  the complete history of every document can be shown and restored.
- The repository is hosted on the organization's Git server: TO-BE-SET(git_server),
  <TO-BE-SET(git_server_url)>. The main branch of this repository is the only valid version of
  the AIMS; copies (e.g. exports or printouts) are for information only.
- Documents link each other with relative Markdown links, so they can be read and navigated
  directly on the Git server.

## 3. Identification and meta information

Every document starts with a front matter (lines between `---` at the top of the file) with
flat `key: value` pairs and lists in the form `[a, b]`. The front matter is the only place of
the meta information: it is visible in the document itself and is stored and versioned in Git
together with the content. The meta information is not substituted into the text and not
repeated in a header of the body.

| Key           | Content                                                                            |
|---------------|------------------------------------------------------------------------------------|
| `id`          | Stable identifier with a prefix per document type (e.g. `POL-0001`); never changes |
| `type`        | Document type (e.g. `policy`, `process`, `record`)                                 |
| `title`       | Title of the document                                                              |
| `iso`         | ISO/IEC 42001 chapters and Annex A controls the document implements (e.g. `[7.5]`) |
| `owner`       | Role of the [role catalog](roles.md) responsible for the content and its review    |
| `status`      | `draft` (not yet in force), `active` (in force) or `withdrawn` (no longer in force) |
| `approval`    | `yes` if the document and its changes need an approval, `no` otherwise             |
| `approvers`   | Roles of the [role catalog](roles.md) allowed to approve the document as a list (e.g. `[AI Officer]`); any one of them may approve, with the exception of accepted high risks (section 5). Required with at least one role if `approval: yes`; empty or absent if `approval: no` |
| `reviewed`    | Date of the last review (`YYYY-MM-DD`); empty if it has never been reviewed        |
| `next_review` | Date of the next planned review (`YYYY-MM-DD`); empty means the first review is due |

`owner` and `approvers` contain only role names of the [role catalog](roles.md); a new role is
added to the catalog before a document uses it.

This policy has the further key `review_interval_months` (section 5), and the entries of a register
can have further keys, too. The templates of the AIMS are in the directory
`templates/`; they describe these keys and are not documents of their own.

Author and date of every change are not kept in the front matter: Git records them for each
commit. Because the meta information is machine-readable, scripts can use it to create
reports. The script [`reports.py`](../scripts/reports.py) creates the reports in `reports/`
with every commit, e.g. `reports/reviews.md`, the list of all documents that need a review,
sorted by the date of their next review. Reports are generated and never edited by hand; a
change of a report alone is not a change of the meaning of a document.

## 4. Creating and changing documents

- **Documents that need approval** (`approval: yes`): new documents and changes of their
  meaning are made in a separate branch and proposed by a pull request (merge request) on the
  organization's Git server. The description of the pull request explains the reason for the
  change.
- **Documents that need no approval** (`approval: no`): every change, also a change of the
  meaning, can be committed directly to the main branch. A pull request can still be used,
  e.g. to discuss a change.
- **Minor changes** of any document can be committed directly to the main branch without a
  pull request. A change is minor if it does not change the meaning of the document, e.g. the
  correction of typos, grammar or wording, formatting, or the repair of broken links. Every
  change that changes what a document requires, allows or describes is not minor. The author
  of a change decides whether it is minor and is responsible for this decision; Git records
  who changed what and when.
- The commit message explains the reason for a change that is committed directly.
- A new document gets its own `id` and the meta information of section 3.
- A role named in the text of a document is a role of the [role catalog](roles.md) and is
  linked to its row in the catalog (e.g. [AI Officer](roles.md#ai-officer)).
- Changes are always made in the AIMS repository, never in copies of it. Where the AIMS
  provides a script for a change, the script is used.
- The Git history is the change history; documents do not contain a separate change log.

## 5. Review and approval

The diagram shows the way of a document from a draft or a change to the next review. It only
illustrates the most important rules; the text below is complete and applies.

```mermaid
flowchart TD
    draft(["Draft of a document"])
    change(["Change of the meaning<br/>of a document in force"])
    review["Review by the owner"]
    needed{"Approval needed?<br/>(key approval)"}
    approver{"Decision of a person<br/>in one of the roles<br/>in approvers"}
    correct["Correct the document<br/>in its branch"]
    dropped(["Change is dropped,<br/>main branch stays valid"])
    merge["Merge the branch<br/>into the main branch"]
    direct["Commit directly<br/>to the main branch"]
    active["Document is in force<br/>(status: active)"]
    due["Next review is due<br/>(at the latest on the date<br/>in next_review)"]

    draft --> review
    change --> needed
    review --> needed
    needed -- yes --> approver
    needed -- no --> direct
    approver -- approved --> merge
    approver -- refused --> correct
    approver -- refused --> dropped
    correct -- submit again --> approver
    merge --> active
    direct --> active
    active --> due
    due --> review
```

- Documents with `approval: yes` take effect only after a pull request that contains them has
  been approved on the Git server by a person in one of the roles listed in `approvers` and
  has been merged. The approval of the pull request is the approval of the document; the Git
  server records who approved it and when. If the Git server does not let the approver approve a
  pull request they created themselves, the approver writes a comment in it that names their role
  and the documents they approve; this comment is the approval. This applies to new documents and
  to every change of their meaning; minor changes (section 4) need no new approval, because they
  do not change what was approved.
- If an approval is refused, the document is corrected in its branch and submitted for approval again,
  or the change is dropped. Until an approval, the version on the main branch stays valid: a document
  in force stays in force unchanged, and a draft stays a draft.
- If a change also changes the key `approvers` of a document, or its key `approval` from `yes` to
  `no`, a person in one of the roles that were listed in `approvers` before the change approves it.
  "Before" is the version on the main branch, also if the document is still a draft. A new document
  is approved by a person in one of the roles it lists itself.
- The roles with write access to the AIMS repository may commit directly to the main branch,
  so that minor changes and changes of documents with `approval: no` need no pull request.
  The Git server cannot tell a minor change from other changes; the authors are responsible
  for following this policy, and the Git history makes every direct change traceable.
- Every reviewer checks that a document is suitable and adequate: it is correct, complete,
  understandable and consistent with the other documents of the AIMS.
- Review interval: the key `review_interval_months` in the front matter of this policy contains
  the number of months until the next review. At every review, the script
  [`review.py`](../scripts/review.py) calculates `next_review` from it; the owner may choose an
  earlier date. The next review of an exception is at the latest on its end date, and that
  of an AI objective at the latest on its due date, until this date has come. The class of a risk
  determines its next evaluation, which is never later than the review interval allows; the same
  applies to the impact assessment of an AI system, with the interval of its process.
- The owner reviews every document by the date in `next_review` at the latest; the report
  `reports/reviews.md` shows which reviews are due next (section 3). A review that
  leads to no change of the content updates `reviewed` and `next_review`. The
  first review of a draft also sets `status: active`; if the document needs an approval, it takes
  effect with this approval. For a document with
  `approval: yes` it is made by pull request; for a document with `approval: no` it can be
  committed directly to the main branch.
- The evaluation of an [AI objective](ai-policy.md#4-ai-objectives) that is in force is recorded
  directly on the main branch without an approval, because a result does not change what was
  approved. The first review of an objective, a change of its meaning, e.g. of its target or its due
  date, and dropping it need the approval.
- A [risk](../processes/ai-risk-management/ai-risk-management.md) is approved by its risk owner, i.e. the
  function in the key `responsible` of its entry; if a high risk is accepted, the risk owner and top
  management must both approve it. If the risk owner changes, the function named on the main branch
  before the change approves it. An evaluation that changes neither the class nor the handling of the
  risk is recorded directly on the main branch without an approval. The process describes the details.
- An [impact assessment](../processes/ai-impact-assessment/ai-impact-assessment.md) of an AI system is approved
  by the AI Officer, or by top management if the AI Officer is the owner of this AI system. If the rating or
  the result changes, or if a negative consequence with 2 or 3 is added, a new assessment is approved. A
  repeated assessment without such a change is recorded directly on the main branch without an approval, as
  is the withdrawal of the assessment when the AI system is retired.

## 6. Availability and distribution

- Everybody who works in the AIMS has read access to the AIMS repository on the Git server
  and finds every document there, also through the
  [requirements map](../iso42001-map.md) and the description of the structure of the AIMS in
  [Context of the organization](context-of-the-organization.md#structure-of-the-aims).
- People without access to the Git server receive the documents they need in this way:
  TO-BE-SET(document_copies). These copies are not controlled. The script
  [`export.py`](../scripts/export.py) creates them from single documents or the whole AIMS as an HTML
  file, which a browser can print to a PDF.

## 7. Protection

- The access control of the Git server protects the confidentiality of the documents: read
  and write permissions are granted by role and reviewed regularly.
- Git protects the integrity: every change is recorded in the history with its author.
  Only the roles with write access can change the main branch, and changes of the meaning of
  documents with `approval: yes` are approved by pull request (section 5).
- Backups of the Git server protect the documents against loss.
- The AIMS repository does not contain secrets such as passwords or access tokens, and only
  the personal data that the AIMS processes need.

## 8. Retention and disposal

- Documents are kept as long as they are needed for the AIMS and as long as legal and
  contractual requirements demand it. The process description of a record states how long
  the record is kept; if it does not, the retention period is: TO-BE-SET(retention_period).
- Git keeps every earlier version of a document. A document that is no longer needed is first
  withdrawn (`status: withdrawn`) and deleted after its retention period. Withdrawal and
  deletion change the meaning of the AIMS: for a document with `approval: yes` they are made
  by pull request, for a document with `approval: no` they can be committed directly.
- An [exception](ai-policy.md#6-exceptions) no longer applies after its end date, even if nobody has
  changed its entry. It is then withdrawn directly on the main branch and stays in the register as
  evidence. This needs no new approval, because the approval was valid only until the end date. Ending
  an exception earlier or extending it changes its meaning and needs an approval.
- An AI objective that is evaluated as achieved or not achieved is withdrawn in the same way and stays in
  the register as evidence. An objective that is dropped is withdrawn, too, but this needs an approval.
- If information must be removed completely, including from the Git history (e.g. personal
  data), the [AI Officer](roles.md#ai-officer) decides on it and documents the decision.

## 9. Documented information of external origin

- External documents that the AIMS needs (e.g. standards, laws, contracts, documentation of
  suppliers) are not copied into the repository. The AIMS documents reference them by link
  or by an unambiguous reference with their version.
- A register of the systems of the organization that hold documented information (e.g. ticket
  systems or document management systems), each with its owner and how it is accessed, is set up
  in the [registers](../registers/) of the AIMS when it is needed.
- The owner of a document that uses an external document checks during each review whether
  the external document is still valid and current.
