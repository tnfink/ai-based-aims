---
id: POL-0001
type: policy
title: Control of documented information
iso: [7.5]
owner: AIMS owner
status: draft
approval: yes
reviewed:
next_review:
---
# Control of documented information

This policy defines how the documented information of the AI management system (AIMS) is
created, changed, reviewed, approved, made available, protected and kept (ISO/IEC 42001,
chapter 7.5). It applies to every document of this AIMS repository and to the documented
information of external origin that the AIMS uses.

## 1. Which documented information the AIMS contains

The AIMS contains the documented information that ISO/IEC 42001 requires and the documented
information that the organization decides it needs for an effective AIMS: policies, process
descriptions, templates, register entries and records. The
[ISO/IEC 42001 requirements map](../iso42001-map.md) shows which documents implement which
requirement. The organization decides how much documentation it needs, depending on its size,
the complexity of its processes and the competence of its people; it keeps the AIMS as small
as possible.

## 2. Documents are Markdown files in Git

- Every AIMS document is a Markdown file (UTF-8 text) in the Git repository of the AIMS. Plain
  text keeps the documents readable without special software for as long as they are kept.
- Git provides the versioning: every change is a commit with author, date and description, and
  the complete history of every document can be shown and restored.
- The repository is hosted on the organization's Git server. The main branch of this
  repository is the only valid version of the AIMS; copies (e.g. exports or printouts) are for
  information only.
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
| `owner`       | Role responsible for the content and its review                                    |
| `status`      | `draft` (not yet in force), `active` (in force) or `withdrawn` (no longer in force) |
| `approval`    | `yes` if the document and its changes need an approval, `no` otherwise             |
| `reviewed`    | Date of the last review (`YYYY-MM-DD`); empty if it has never been reviewed        |
| `next_review` | Date of the next planned review (`YYYY-MM-DD`); empty means the first review is due |

Author and date of every change are not kept in the front matter: Git records them for each
commit. Because the meta information is machine-readable, scripts can use it to create
reports, e.g. a list of the documents whose review is due or of the documents without an
owner.

## 4. Creating and changing documents

- New documents and changes are made in a separate branch and proposed by a pull request
  (merge request) on the organization's Git server. The description of the pull request
  explains the reason for the change.
- A new document gets its own `id` and the meta information of section 3.
- Changes are always made in the AIMS repository, never in copies of it. Where the AIMS
  provides a script for a change, the script is used.
- The Git history is the change history; documents do not contain a separate change log.

## 5. Review and approval

- Documents with `approval: yes` take effect only after a pull request that contains them has
  been approved on the Git server by a person authorized to approve AIMS documents and has
  been merged. The approval of the pull request is the approval of the document; the Git
  server records who approved it and when.
- The branch protection of the Git server enforces this: the main branch can only be changed
  by approved pull requests.
- Every reviewer checks that a document is suitable and adequate: it is correct, complete,
  understandable and consistent with the other documents of the AIMS.
- The owner reviews every document by the date in `next_review` at the latest. A review that
  leads to no change of the content is also made by pull request: it updates `reviewed` and
  `next_review`, and sets `status: active` when a draft is approved for the first time.

## 6. Availability and distribution

- Everybody who works in the AIMS has read access to the AIMS repository on the Git server
  and finds every document there, also through the requirements map and the index
  [`AGENTS.md`](../AGENTS.md).
- People without access to the Git server receive the documents they need as exports or
  through the channels the organization has defined; these copies are not controlled.

## 7. Protection

- The access control of the Git server protects the confidentiality of the documents: read
  and write permissions are granted by role and reviewed regularly.
- Git protects the integrity: every change is recorded in the history, and the branch
  protection prevents unapproved changes of the main branch.
- Backups of the Git server protect the documents against loss.
- The AIMS repository does not contain secrets such as passwords or access tokens, and only
  the personal data that the AIMS processes need.

## 8. Retention and disposal

- Documents are kept as long as they are needed for the AIMS and as long as legal and
  contractual requirements demand it. The process description of a record states how long
  the record is kept.
- Git keeps every earlier version of a document. A document that is no longer needed is first
  withdrawn (`status: withdrawn`) and deleted after its retention period; the deletion is a
  change by pull request as well.
- If information must be removed completely, including from the Git history (e.g. personal
  data), the owner of the AIMS decides on it and documents the decision.

## 9. Documented information of external origin

- External documents that the AIMS needs (e.g. standards, laws, contracts, documentation of
  suppliers) are not copied into the repository. The AIMS documents reference them by link
  or by an unambiguous reference with their version.
- The systems of the organization that hold documented information (e.g. ticket systems or
  document management systems) are listed in the [registers](../registers/) of the AIMS, each
  with its owner and how it is accessed.
- The owner of a document that uses an external document checks during each review whether
  the external document is still valid and current.
