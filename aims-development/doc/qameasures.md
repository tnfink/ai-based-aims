# QA Measures

This document lists the automated QA measures of aica-ai-ms and the quality objectives of
`aims-development/doc/qualityobjectives.md` they address. The measures were decided by the user
in TASK-0007. The skill `perform-qa-measurements` executes them (IDs QA-1 to QA-16);
`aims-development/scripts/check.sh` runs all local measurements at once (see
`aims-development/doc/buildAndTest.md`).

## Existing measures

| ID   | Measure                                       | Command                        | Quality objectives |
|------|-----------------------------------------------|--------------------------------|--------------------|
| QA-1 | Tests of the Bash scripts                     | `aims-development/scripts/test.sh`              | Reliability, Maintainability |
| QA-2 | Syntax and permissions of the scripts         | `aims-development/scripts/check-consistency.sh` | Reliability |
| QA-3 | Task files are readable and well-formed (unique ID, equal in file name, header table and title; all sections; no template comments left) | `aims-development/scripts/check-consistency.sh` | Maintainability |
| QA-4 | Task dependencies exist and contain no cycle  | `aims-development/scripts/check-consistency.sh` | Maintainability |
| QA-5 | Skills are well-formed and registered         | `aims-development/scripts/check-consistency.sh` | Compatibility, Interaction capability |
| QA-6 | Links in Markdown files are valid             | `aims-development/scripts/check-consistency.sh` | Reliability, Interaction capability |
| QA-7 | Unit tests of the AIMS scripts and documents  | `python3 -m unittest discover -s aims-development/tests -t aims-development` | Functional suitability, Reliability |
| QA-8 | Lint                                          | `ruff check`                   | Maintainability, Reliability |
| QA-9 | Format check                                  | `ruff format --check`          | Maintainability |

## Decided measures

| ID    | Measure | Quality objectives | Task |
|-------|---------|--------------------|------|
| QA-10 | **M1 Template validation:** tests check every Markdown document of the AIMS in the main directory and in a set-up AIMS: valid front matter subset, unique `id`, valid relative links, `iso` values only as chapter or control numbers | Reliability, Functional suitability | TASK-0009 |
| QA-11 | **M2 Scenario tests:** setup tests with several sample organizations (e.g. a small company, a regulated company): a copy of the template is initialized and set up to the state `operational`; every setup task and tailoring feature extends the sample organizations and the scenario tests | Flexibility, Functional suitability | TASK-0010 |
| QA-12 | **M3 Token budget:** a check of size limits for every `SKILL.md` and `AGENTS.md` of the AIMS (e.g. at most 500 lines per skill) | Performance efficiency | TASK-0011 |
| QA-13 | **M4 Standard-library-only check:** a test (`aims-development/tests/test_stdlib_only.py`) that the scripts in `scripts/` and `aims-development/tests/` import only modules of the Python standard library (`aims-development/tests/` added by the user's decision in TASK-0012, the setup scripts by TASK-0031); the AIMS scripts may import each other, and the tests the AIMS scripts and their helpers (TASK-0024, TASK-0030) | Compatibility | TASK-0012 |
| QA-14 | **M5 Security rules in Ruff:** Ruff's built-in security rules (`S`) are enabled | Security | TASK-0012 |
| QA-15 | **M6 CI on GitHub Actions:** `aims-development/scripts/check.sh` runs on every push and pull request on Linux and macOS, the unit tests also on Windows, all with Python 3.12 (TASK-0059; `.github/workflows/checks.yml`) | Compatibility, Reliability | TASK-0013 |
| QA-16 | **M8 Mermaid syntax check:** every Mermaid diagram is checked with `mermaidx` by `aims-development/scripts/check.sh`, mandatory on every computer and in the CI | Compatibility, Reliability | TASK-0064 |

**Rationale:** *proposed by the AI, accepted by the user* for M1 to M6. They close the gaps of
the existing measures: M1 the consistency of the AIMS documents (Reliability), M2 the
tailoring to different organizations (Flexibility, the highest-rated objective), M3 the token
usage (Performance efficiency), M4 the minimal tools (Compatibility), M5 the security of the
code (Security), and M6 the execution on the supported platforms and Python versions
(Compatibility, Reliability). M4 and M5 are implemented together, because both are small.

**Mermaid syntax check (M8; user decisions in TASK-0014, 2026-12-28):** in TASK-0007, M8 was not chosen,
because `mermaid-cli` needs Node.js. It is now done with [mermaidx](https://github.com/MohammadRaziei/mermaidx)
(MIT license), a Python package that needs neither Node.js nor a browser. It runs the original Mermaid
library, so its result should be close to that of the Git server, for all diagram types. The check is
mandatory everywhere, so that errors are found before the push. Accepted disadvantages: one more tool
for everybody who runs the checks, also in every AIMS; mermaidx is marked as beta, is mainly maintained
by one person and has no command that only checks, so the check draws the diagrams and discards the
pictures.

*Trial (TASK-0064, 2026-12-28):* mermaidx 0.11.4 on macOS (Apple processor, Python 3.15) draws all diagrams
of the repository, in about 1 to 2 seconds each; the check also passes on Linux (GitHub Actions, Python
3.12). It ends with an error for an unknown diagram type, a
bracket that is not closed, an arrow without a target and a wrong arrow (`->`). The line in the message can
be wrong: for a bracket that is not closed, it is the end of the diagram. The check therefore names the
line where the diagram starts.

Alternatives discussed:

- *No automatic check:* no new tool, but an error is missed if nobody looks at the diagram.
- *`mermaid-cli` only on GitHub:* the official tool, but it needs Node.js and a browser, and errors show
  up only after the push.
- *mmdflux:* a single program file with a command for the check, but it rebuilds Mermaid, so it can judge
  differently from the Git server, and it supports only four diagram types.
- *Own simple check in Python:* no new tool, but it finds only gross errors.
- *Mandatory only in the CI, optional locally:* nobody has to install anything, but errors can show up
  only after the push.

## Suggested measures not chosen

| Measure | Quality objectives | Rationale for not choosing it |
|---------|--------------------|-------------------------------|
| M7 Test coverage with coverage.py and a minimum threshold | Maintainability | *Proposed by the AI, accepted by the user:* coverage.py needs `pip` and a virtual environment, which `aims-development/doc/architecture.md`, topic 10, rejected for pytest. |
| M9 Secret scanning with gitleaks | Security | *Proposed by the AI, accepted by the user:* an additional tool, and Git servers usually provide secret scanning already. |
