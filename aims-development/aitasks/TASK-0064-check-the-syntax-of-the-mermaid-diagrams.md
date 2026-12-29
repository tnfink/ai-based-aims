# TASK-0064: Check the syntax of the Mermaid diagrams (QA measure M8)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0064 |
| **Short description** | Check the syntax of the Mermaid diagrams (QA measure M8) |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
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

1. **Installation:** mermaidx is not installed on the user's computer yet. Tell the user the command,
   e.g. `pipx install mermaidx==0.11.4` (or a later release), and wait until it is installed.
2. **Trial first:** TASK-0014 compared the tools only by their documentation. Before anything else is
   built, check on the user's computer (macOS):
   - All diagrams of the repository are rendered. At the moment, these are the diagrams in
     `aims-development/doc/swDevelopmentProcess.md` and
     `policy/control-of-documented-information.md`.
   - Diagrams with typical errors lead to an exit code other than 0 and a comprehensible message, e.g. an
     unknown diagram type, a bracket that is not closed, and an incomplete arrow. Check in particular
     that mermaidx does not create a picture that shows the error and exit with 0.
   - How long one diagram takes, because every call loads the complete Mermaid library.

   Linux is tested by the first run on GitHub, because the project has no Linux on the user's computer.
   If mermaidx is not suitable, stop, set the task to `waiting` and ask the user; the alternative
   discussed was mmdflux.
3. **Check:** a Python script `aims-development/scripts/check_diagrams.py`; Python as in topic 5 of the
   architecture, because reading Markdown with Bash is error-prone.
   - It searches all Markdown files of the repository that Git tracks or would add
     (`git ls-files --cached --others --exclude-standard`), and checks every fenced `mermaid` block in
     them, including indented ones. A `mermaid` block that is only shown as an example inside another
     code block is not checked.
   - mermaidx has no command that only checks. The script passes each diagram to
     `mermaidx -i - -f svg` and discards the picture.
   - An error names the file, the line where the block starts and the message of Mermaid. For an
     invalid diagram, mermaidx presumably ends with a Python traceback (its command line does not catch
     this error); show only the message and not the traceback. All blocks are checked, even if an
     earlier one has an error.
   - If mermaidx is missing, the script fails and names the command to install it, but only if there is a
     diagram to check.
   - It uses only the standard library and calls mermaidx as a command. Add
     `aims-development/scripts` to `CHECKED_DIRS` in `aims-development/tests/test_stdlib_only.py`
     (QA-13).
4. **Integration:** `aims-development/scripts/check.sh` runs the script as a step "Diagrams" of its own;
   update its help text, too. The jobs for Linux and macOS in `.github/workflows/checks.yml` install
   the version in a new variable `MERMAIDX_VERSION`, like `RUFF_VERSION`. The Windows job runs only the unit
   tests, so these must pass without mermaidx.
5. **Tests:**
   - unit tests of the script in `aims-development/tests/`, with a small Python script instead of
     mermaidx, so that they also run on Windows and without mermaidx
   - `aims-development/scripts/test.sh`: `check.sh` now has one more step
   - `aims-development/tests/template_copy.py`: add mermaidx to `CHECK_TOOLS`, so that the tests that
     run the real `check.sh` in a set-up AIMS are skipped without it
6. **Documentation:**
   - `aims-development/doc/developerInfrastructure.md`: required tool with version, purpose, check
     command and installation with `pipx`. For Macs with an Intel processor there is no ready-made package
     of a component (`quickjs-ng`, state 2026-12-28), so `pipx` builds it there with a C compiler (Xcode
     Command Line Tools). This cannot be tested on the available computers; say so.
   - `aims-development/doc/buildAndTest.md`, `aims-development/doc/architecture.md` (topic 10) and
     `aims-development/doc/qameasures.md` (QA-16 with the result of the trial)
   - the skill `perform-qa-measurements`: QA-16 becomes `active`, with its command
   - texts that name Ruff as the only additional tool: `AGENTS.md` (tech stack),
     `setup/scripts/init_aims.py`, `setup/starter/aims-development/doc/architecture.md` and
     `setup/automatic-checks-task.md` (tools of the pipeline of an organization)

Out of scope: checking the layout or the content of the diagrams, creating pictures for an export
(TASK-0008), and a check command in mermaidx itself (TASK-0065).

## Acceptance criteria

- [x] The result of the trial is recorded in `aims-development/doc/qameasures.md`: version, systems, the
      kinds of errors that are found and the time per diagram.
- [x] `aims-development/scripts/check.sh` checks every `mermaid` block of the repository and passes.
- [x] With a syntax error in a diagram, `check.sh` fails and names the file, the line and the error, without
      a traceback (tried with the real mermaidx).
- [x] Without mermaidx, `check.sh` fails and says how to install it.
- [x] Automated tests cover a valid diagram, an invalid diagram, several blocks in one file (one of them
      indented), a `mermaid` block inside another code block, a repository without diagrams and the missing
      tool; they pass without mermaidx.
- [x] The check of the standard library (QA-13) includes the new script.
- [x] mermaidx is listed in `aims-development/doc/developerInfrastructure.md` with the same version as in
      `.github/workflows/checks.yml`.
- [x] A set-up AIMS passes `check.sh` with the new step (`aims-development/tests/test_setup_aims.py`), and
      its documents name mermaidx where they name Ruff.
- [x] After the push, all three jobs of the workflow on GitHub pass. Until then, the task is `waiting`.
      *Result:* passed on all three systems, see the
      [run for commit `69be9db`](https://github.com/tnfink/ai-based-aims/actions/runs/52340560078).

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-12-28T17:22+0100 | open   | Task created  |
| 2026-12-28T17:45+0100 | in-work | Implementation started |
| 2026-12-28T17:47+0100 | waiting | Waiting for a GitHub run in which all three jobs pass |
| 2026-12-28T18:12+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
