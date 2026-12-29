# Texts for an AIMS without a Git server

The documents of the AIMS contain the texts for an AIMS on a Git server. If the organization has
none, the command `setup_aims.py no-git-server` replaces every passage below by its text for an
AIMS without a Git server.

Format: a heading per file, and below it pairs of code blocks. The first block of a pair is the
passage, which must occur exactly once in the file, the second one its replacement. The paths
are those of the initialized AIMS: `README.md` and the files in `aims-development/doc/` come from
`setup/starter/`. Whoever changes a passage in a document also changes it here; otherwise
`aims-development/tests/test_setup_aims.py` fails.

## policy/control-of-documented-information.md

```text
| Git server | TO-BE-SET(git_server), <TO-BE-SET(git_server_url)> |
```

```text
| Storage | Git repository without a Git server; storage place: TO-BE-SET(storage_place) |
```

---

```text
| Changes | By pull request; minor
```

```text
| Changes | In a branch that is merged after the approval; minor
```

---

```text
in one of the roles in `approvers`, on the Git server |
```

```text
in one of the roles in `approvers`, recorded in the merge commit |
```

---

```text
| People without access to the Git server |
```

```text
| People without access to the repository |
```

---

```text
| Retention of records |
```

```text
| Access | TO-BE-SET(repository_access) | [7](#7-protection) |
| Backup | TO-BE-SET(repository_backup) | [7](#7-protection) |
| Retention of records |
```

---

```text
- The repository is hosted on the organization's Git server: TO-BE-SET(git_server),
  <TO-BE-SET(git_server_url)>. The main
```

```text
- The organization uses no Git server for the repository. Storage place:
  TO-BE-SET(storage_place). The main
```

---

```text
  directly on the Git server.
```

```text
  with every program that shows Markdown.
```

---

```text
meaning are made in a separate branch and proposed by a pull request (merge request) on the
  organization's Git server. The description of the pull request explains the reason for the
  change.
```

```text
meaning are made in a separate branch, which is merged into the main branch after the
  approval (section 5). The commit messages explain the reason for the change.
```

---

```text
A pull request can still be used,
```

```text
A branch can still be used,
```

---

```text
  pull request. A change is minor
```

```text
  separate branch. A change is minor
```

---

```text
take effect only after a pull request that contains them has
  been approved on the Git server by a person in one of the roles listed in `approvers` and
  has been merged. The approval of the pull request is the approval of the document; the Git
  server records who approved it and when. If the Git server does not let the approver approve a
  pull request they created themselves, the approver writes a comment in it that names their role
  and the documents they approve; this comment is the approval.
```

```text
take effect only after a person in one of the roles listed in
  `approvers` has approved them in their branch and the branch has been merged into the main
  branch. The merge is always a separate merge commit (`git merge --no-ff`), and its message
  names the approver, their role and the date of the approval; it is the record of the
  approval.
```

---

```text
- The roles with write access to the AIMS repository may commit directly to the main branch,
```

```text
- An approver without access to the repository receives the proposed changes, e.g. as an
  export created with [`export.py`](../scripts/export.py) (section 6).
- The roles with write access to the AIMS repository may commit directly to the main branch,
```

---

```text
need no pull request.
  The Git server cannot tell a minor change from other changes; the authors are responsible
  for following this policy, and
```

```text
need no separate
  branch. Git does not enforce the approval and cannot tell a minor change from others; the
  authors are responsible for following this policy, and
```

---

```text
  `approval: yes` it is made by pull request; for
```

```text
  `approval: yes` it is made in a branch and approved; for
```

---

```text
has read access to the AIMS repository on the Git server
```

```text
has read access to the AIMS repository
```

---

```text
- People without access to the Git server receive
```

```text
- People without access to the repository receive
```

---

```text
- The access control of the Git server protects the confidentiality of the documents: read
  and write permissions are granted by role and reviewed regularly.
```

```text
- The access control of the storage place protects the confidentiality of the documents and is
  reviewed regularly. Access:
  TO-BE-SET(repository_access).
```

---

```text
`approval: yes` are approved by pull request (section 5).
```

```text
`approval: yes` are approved before the merge (section 5).
```

---

```text
- Backups of the Git server protect the documents against loss.
```

```text
- Backups of the complete repository, including its Git history, protect the documents against
  loss. Backup:
  TO-BE-SET(repository_backup).
```

---

```text
  by pull request, for a document with `approval: no`
```

```text
  in a branch and approved, for a document with `approval: no`
```

## AGENTS.md

```text
  and reviews in a branch and propose them by pull request; a person in one of the roles in
  `approvers` approves the pull request, and this is the approval of the document.
```

```text
  and reviews in a branch. There is no Git server and there are no pull requests: after a person
  in one of the roles in `approvers` has approved the changes, merge the branch into the main
  branch with `git merge --no-ff` and name the approver, their role and the date of the approval
  in the message of the merge commit. Never merge without this approval, and never invent it:
  ask the user who approved the changes and when.
```

---

```text
- Merges on the Git server do not run the hook.
```

```text
- Merges do not run the hook.
```

## README.md

```text
1. Clone this repository and install the tools listed in
   `aims-development/doc/developerInfrastructure.md`.
```

```text
1. Open this repository at its storage place (`policy/control-of-documented-information.md`,
   section 2) and install the tools listed in
   `aims-development/doc/developerInfrastructure.md`.
```

## aims-development/doc/architecture.md

```text
The AIMS is read through the Markdown rendering of the organization's Git server.
```

```text
The AIMS is read as Markdown files in the repository, with any program that shows Markdown.
There is no Git server.
```

---

```text
changes that need approval are made by pull request. The AIMS was
created from the AIMS template aica-ai-ms and is
```

```text
changes that need approval are made in a branch and merged after the
approval, which the merge commit records. The AIMS was created from the AIMS
template aica-ai-ms and is
```

---

```text
On GitHub, the workflow
`.github/workflows/checks.yml` runs the checks for every push and pull request; an AIMS that is
not on GitHub does not need it and can delete it.
```

```text
The workflow
`.github/workflows/checks.yml` is only needed on GitHub and can be deleted.
```

## aims-development/doc/context.md

```text
- The AIMS is hosted on the organization's Git server, which provides access control and
  approvals by pull requests.
```

```text
- The AIMS is stored without a Git server. Storage place, access, backups and approvals follow
  the policy `policy/control-of-documented-information.md`.
```

## aims-development/doc/qualityobjectives.md

```text
mostly by Git and the Git server.
```

```text
mostly by Git and the access control of the storage place.
```
