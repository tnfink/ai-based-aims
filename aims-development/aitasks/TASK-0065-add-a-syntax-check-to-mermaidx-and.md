# TASK-0065: Add a syntax check to mermaidx and contribute it upstream

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0065 |
| **Short description** | Add a syntax check to mermaidx and contribute it upstream |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | https://github.com/MohammadRaziei/mermaidx |
| **Dependencies**  | TASK-0064 |

## Motivation

The AIMS checks its Mermaid diagrams with the Python tool mermaidx (TASK-0014, TASK-0064). mermaidx has
no command that only checks whether a diagram is correct, so TASK-0064 has to create a picture and
discard it. A check in the tool itself is simpler, and as a contribution to the project it is maintained
there and also helps its other users.

## Task description

Enhance mermaidx with a check for correctness and give it upstream back to the project.

1. **Preparation:** read the section "Contributing" of the README of mermaidx, and search its issues and
   pull requests for a similar proposal. When this task was created (2026-12-28), a short search found
   none. Use the experience from the trial in TASK-0064.
2. **Ask first:** draft an issue that describes the need and the proposed command, so that the
   maintainer can comment on it before the work is done.
3. **Implementation:** in a fork, cloned outside of this repository. Proposal, to be agreed with the
   maintainer:
   - a command line option, e.g. `mermaidx --check -i diagram.mermaid`, that writes no picture, prints
     the error message with the line if Mermaid reports one, and exits with 0 for a correct and with
     another code for an incorrect diagram
   - the same check as a function of the Python API
   - it uses the parser of the original Mermaid library (`mermaid.parse`), so that it judges like
     Mermaid itself
   - tests and documentation in the style of the project
4. **Contribution:** a pull request from the fork to the project. React to the comments of the
   maintainer until it is accepted or refused.

**"Correct" means** that the syntax is valid for Mermaid, not that the content or the layout of the
diagram makes sense.

**Publishing:** the fork, the issue, the pull request and the comments are public and appear under the
GitHub account of the user. Show the user each text before it is published, and publish it only after
the user has agreed. The texts contain nothing about the organization or confidential matters.

**While waiting** for the maintainer, the task has the status `waiting`. TASK-0064 does not depend on this
task: the check of the AIMS works without the contribution.

Out of scope: using the new check in the AIMS. When a release of mermaidx contains it, propose a task for
it to the user. An own permanent variant of mermaidx is not maintained.

## Acceptance criteria

- [ ] The new check accepts valid diagrams and reports invalid ones with the error message and an exit
      code other than 0; it creates no picture. Automated tests in the fork cover both cases.
- [ ] All tests of mermaidx pass in the fork.
- [ ] The documentation of mermaidx describes the check (command line and Python API).
- [ ] The user agreed to every text before it was published.
- [ ] The pull request is submitted to the project, and its link is recorded in this task.
- [ ] The decision of the maintainer (accepted or refused, with the reason) is recorded in this task.
- [ ] If the contribution was accepted and released, a task for using it in the AIMS has been proposed to
      the user.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T17:25+0100 | open   | Task created  |
