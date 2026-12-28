# TASK-0064: Check the syntax of the Mermaid diagrams (QA measure M8)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0064 |
| **Short description** | Check the syntax of the Mermaid diagrams (QA measure M8) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0014 |

## Motivation

A Mermaid diagram with a syntax error is shown on the Git server as an error message instead of a
picture, and this is noticed only when somebody opens the page. In TASK-0014, the user decided to keep
Mermaid and to check the syntax of the diagrams automatically (QA-16, measure M8 in
`aims-development/doc/qameasures.md`).

## Task description

Implement the check with [mermaidx](https://github.com/MohammadRaziei/mermaidx) (MIT license), a Python
package that runs the original Mermaid library without Node.js and without a browser. The user decided
on 2026-12-28 that the check is mandatory everywhere, like Ruff, and accepted that mermaidx is marked
as beta.

1. **Trial first:** TASK-0014 compared the tools only by their documentation. Install a fixed version of
   mermaidx (0.11.4 or a later release) and check whether it renders all diagrams of the repository,
   and whether it fails with a comprehensible message for diagrams with typical errors (e.g. an unknown
   diagram type, a bracket that is not closed, an incomplete arrow). It has no command that only checks,
   so the check creates a picture and discards it. Test it on macOS and Linux. If it is not suitable,
   stop, set the task to `waiting` and ask the user; the alternative discussed was mmdflux.
2. **Check:** a script in `aims-development/scripts/` finds all fenced `mermaid` blocks in the Markdown
   files of the repository and checks each one. An error names the file, the line of the block and the
   message of mermaidx. The script itself uses only the standard library and calls mermaidx as a
   command, as `check.sh` calls Ruff, so that QA-13 (only the standard library) still holds. If
   mermaidx is missing, the check fails and says how to install it.
3. **Integration:** `aims-development/scripts/check.sh` runs the check as a step of its own, and the jobs
   for Linux and macOS in `.github/workflows/checks.yml` install the fixed version. The Windows job runs
   only the unit tests, so these must pass without mermaidx.
4. **Tests:** test the script with a stub instead of mermaidx, as
   `aims-development/scripts/test.sh` does for Ruff. Adapt the tests that run `check.sh`, e.g. the
   list `CHECK_TOOLS` in `aims-development/tests/template_copy.py`.
5. **Documentation:** `aims-development/doc/developerInfrastructure.md` (required tool with version and
   installation, e.g. with `pipx`), `aims-development/doc/buildAndTest.md`,
   `aims-development/doc/architecture.md` (topic 10), `aims-development/doc/qameasures.md` (QA-16), the
   skill `perform-qa-measurements`, and `setup/automatic-checks-task.md`, which names the tools of the
   pipeline of an organization. Check also the tech stack in `AGENTS.md` and
   `setup/scripts/init_aims.py`.

Out of scope: checking the layout or the content of the diagrams, and creating pictures for an export
(TASK-0008).

## Acceptance criteria

- [ ] The result of the trial is recorded in `aims-development/doc/qameasures.md`: version, systems and the
      kinds of errors that are found.
- [ ] `aims-development/scripts/check.sh` checks every `mermaid` block of the repository and passes.
- [ ] With a syntax error in a diagram, `check.sh` fails and names the file, the line and the error.
- [ ] Without mermaidx, `check.sh` fails and says how to install it.
- [ ] Automated tests cover a valid diagram, an invalid diagram, several blocks in one file, a file without
      diagrams and the missing tool; they pass without mermaidx.
- [ ] mermaidx is listed in `aims-development/doc/developerInfrastructure.md` with the same version as in
      `.github/workflows/checks.yml`.
- [ ] After the push, all three jobs of the workflow on GitHub pass.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T17:22+0100 | open   | Task created  |
