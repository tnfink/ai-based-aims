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
| Unit tests            | `python3 -m unittest`           | The generator and the AIMS scripts, e.g. the report runner (tests in `tests/`), and that the Python code imports only the standard library (QA-13) |
| Lint                  | `ruff check`                    | Static quality check of the Python code, including the security rules `S` (QA-14) |
| Format                | `ruff format --check`           | Formatting of the Python code                   |

To fix formatting findings, run `ruff format` (this changes files).

## Run the generator

```bash
python3 -m generator --input DIR --output DIR [--iso-source PATH_OR_URL]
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
- `--iso-source` (optional): an external source of the ISO/IEC 42001 text, e.g. a licensed
  copy converted to Markdown: a local path (it must exist and is stored as an absolute path)
  or a URL. The generator stores it as `iso_source` in the front matter of the AIMS
  `AGENTS.md` together with instructions for the AI. It is committed, so all users of the AIMS
  must be able to reach it (e.g. a URL or a shared drive). Without it, the AIMS contains no
  such instructions.

The generator copies `aims-template/`, fills in the organization name and the generator version
in `AGENTS.md`, and creates a new Git repository with an initial commit. Git needs a configured
`user.name` and `user.email` for this commit.

## Configure the ISO/IEC 42001 source for the development

ISO/IEC 42001 must not be part of this project (see `doc/context.md`). A developer with a
licensed copy outside the repository (e.g. converted to Markdown) can make it available to the
AI in the file `local-settings.md` in the root of the repository. The file is listed in
`.gitignore`, so it is never committed:

```markdown
---
iso_source: /path/to/ISO_42001_AI_Readable
---
```

`iso_source` is a local path or a URL. `AGENTS.md` tells the AI when to consult it. Without
the file, the AI works without the source. To pass the same source to a generated AIMS, use
the generator option `--iso-source`.
