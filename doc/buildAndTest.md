# Build and Test

This document lists the commands to test and check aica-ai-ms and to run the generator. Run
all commands from the repository root. The required tools are listed in
`doc/developerInfrastructure.md`.

**There is no build step:** the generator is Python with the standard library only, so nothing
is compiled or packaged (see `doc/architecture.md`, topic 10).

## All tests and checks

```bash
scripts/check.sh
```

Runs all of the following steps, prints one line per step (`OK` or `FAIL`) and the output of
every failed step, and exits with 1 if a step failed. Run it before every commit.

| Step                  | Command                         | What it checks                                  |
|-----------------------|---------------------------------|-------------------------------------------------|
| Tests of the scripts  | `scripts/test.sh`               | The Bash scripts in `scripts/`                  |
| Consistency checks    | `scripts/check-consistency.sh`  | Scripts, task files, skills and Markdown links  |
| Unit tests            | `python3 -m unittest`           | The generator (tests in `tests/`) and that the Python code imports only the standard library (QA-13) |
| Lint                  | `ruff check`                    | Static quality check of the Python code, including the security rules `S` (QA-14) |
| Format                | `ruff format --check`           | Formatting of the Python code                   |

To fix formatting findings, run `ruff format` (this changes files).

## Run the generator

```bash
python3 -m generator --input DIR --output DIR
```

- `--input`: the input repository of the organization. It must contain `organization.md`
  with the key `name` in its front matter, e.g.:

  ```markdown
  ---
  id: ORG
  name: Demo GmbH
  ---
  ```

- `--output`: the directory of the new AIMS repository. It must not exist yet or must be
  empty.

The generator copies `aims-template/`, fills in the organization name and the generator version
in `AGENTS.md`, and creates a new Git repository with an initial commit. Git needs a configured
`user.name` and `user.email` for this commit.
