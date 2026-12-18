# Build and Test

This document lists the commands to test and check aica-ai-ms and to set up an AIMS with the
generator. Run all commands from the repository root. The required tools are listed in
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

## Set up an AIMS

An organization sets up its AIMS with the skill `setup-aims` (e.g. `/setup-aims` in Claude
Code). The skill asks for the organization's and the project's name, the locations of the repositories and the
optional ISO/IEC 42001 source, asks the setup steps and calls the setup script for every step
that changes files. The setup script is the generator, `python3 -m generator`, with two
commands; they can also be called without an AI:

```bash
python3 -m generator init-input --name NAME --project PROJECT [--dir DIR]
python3 -m generator generate --input DIR [--output DIR] [--iso-source PATH_OR_URL]
```

Both commands create a new Git repository with an initial commit; Git needs a configured
`user.name` and `user.email` for it. Without `--dir` or `--output`, the repositories are
created **next to the generator**, i.e. in the parent directory of the generator repository,
as `<slug>-aims-input` and `<slug>-aims`. `<slug>` is derived from the organization's name:
lower case, letters without accents, every other character sequence replaced by `-` (e.g.
`Demo GmbH` becomes `demo-gmbh`). After each command, the script prints what it did and the
next steps; errors are printed as `error: ...` with exit code 1.

### Create the input repository: `init-input`

- `--name`: the organization's name, a single line. Leading and trailing spaces are removed;
  a name that cannot be stored as a flat value of the front matter subset (empty, multi-line,
  or starting with one of `[ { | > & * !`) is an error.
- `--project`: the project's name, a single line, with the same rules as `--name`.
- `--dir` (optional): the directory of the new input repository. It must not exist yet or
  must be empty.

### The named project

The input repository is the **named project**: it contains all information the generator
needs to create an AIMS, so the generation can be repeated at any time from the same data
(`doc/architecture.md`, topic 1). Its `organization.md` contains the organization's name
(`name`) and the project's name (`project`); `init-input` creates it:

```markdown
---
id: ORG
name: Demo GmbH
project: Demo AIMS
---

# Demo GmbH
```

### Generate the AIMS: `generate`

- `--input`: the input repository of the organization, i.e. the named project. Its
  `organization.md` must contain the keys `name` and `project` in its front matter (see
  above); a missing key is an error.
- `--output` (optional): the directory of the new AIMS repository. It must not exist yet or
  must be empty. The default is derived from the name in `organization.md`.
- `--iso-source` (optional): an external source of the ISO/IEC 42001 text, e.g. a licensed
  copy converted to Markdown: a local path (it must exist and is stored as an absolute path)
  or a URL. The generator stores it as `iso_source` in the front matter of the AIMS
  `AGENTS.md` together with instructions for the AI. It is committed, so all users of the AIMS
  must be able to reach it (e.g. a URL or a shared drive). Without it, the AIMS contains no
  such instructions.

The generator copies `aims-template/`, fills in the organization name and the generator version
in `AGENTS.md`, and creates a new Git repository with an initial commit. Afterwards, the
organization pushes the input repository and the AIMS repository to its own Git server.

### Test project "SW Vendor"

`tests/projects/sw-vendor/` is a named project of a fictitious software vendor with fixed
input data for everything the generator reads (today `organization.md` with the
organization's and the project's name). The unit tests generate an AIMS from it
(`tests/test_generator.py`). Every feature that adds input data extends this test project
with fixed values.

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
the option `--iso-source` of `python3 -m generator generate`.
