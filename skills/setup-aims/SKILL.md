---
name: setup-aims
description: Set up the AIMS of an organization with the generator. Use when the user asks to set up, create, generate or initialize an AIMS (AI management system) for an organization. Asks for the organization's and the project's name, the locations and the optional ISO/IEC 42001 source, creates the input repository, asks the setup steps and generates the AIMS with the setup script.
---

# setup-aims

Sets up the AIMS of an organization: creates its input repository, collects the input data
and generates the AIMS repository from it (`doc/architecture.md`, topics 1 and 9). Every step
that changes files is done by the setup script `python3 -m generator`; never write the files
of the input repository or of the AIMS yourself. Keep the user's answers as given.

Run all commands from the root of this repository. The commands and their options are
described in `doc/buildAndTest.md`, section "Set up an AIMS".

## 1. Check the prerequisites

- `python3 --version` (3.12 or later) and `git --version` work.
- `git config user.name` and `git config user.email` are set; both repositories get an
  initial commit. If not, ask the user to configure them and wait.

## 2. Ask for the basic data

Ask these questions together in one message, as plain text:

1. The **name of the organization** (one line, e.g. `Demo GmbH`).
2. The **name of the project** (one line, e.g. `Demo AIMS`): the input repository is a named
   project that contains all input data of the generator. Propose a name derived from the
   organization's name, e.g. `<organization> AIMS`.
3. The **location of the input repository**. Propose the default: next to the generator, i.e.
   `../<slug>-aims-input`, where `<slug>` is derived from the organization's name (e.g. `demo-gmbh`).
4. The **location of the AIMS repository**. Propose the default `../<slug>-aims`.
5. Optionally, an **ISO/IEC 42001 source**: a local path or URL of a licensed copy of the
   standard. It is stored in the AIMS and shared by all its users, so it must be reachable for
   them (e.g. a URL or a shared drive). Without it, the AIMS works without the source.

## 3. Create the input repository

```bash
python3 -m generator init-input --name '<name>' --project '<project>' [--dir <input location>]
```

Quote both names so that the shell passes them unchanged (e.g. in single quotes). Leave out
`--dir` for the default location. If the script reports an error (e.g. an existing
non-empty directory or a name that cannot be stored), tell the user, ask for a corrected
answer and run it again.

## 4. Setup steps

Ask for the input data of the AIMS, one setup step after the other, in the order listed
below. Each step asks its questions, proposes answers where possible, and has the setup script
write the answers into the input repository.

<!-- setup-steps:begin -->
<!-- Add the setup steps here, each as a subsection "### Step N: <topic>": first the
     management of documented information (TASK-0017), then the context of the organization
     (TASK-0020) and the role catalog (TASK-0023). -->

No setup steps yet: continue with section 5.

<!-- setup-steps:end -->

## 5. Generate the AIMS

```bash
python3 -m generator generate --input <input location> [--output <AIMS location>] [--iso-source <path or URL>]
```

Leave out `--output` for the default location and `--iso-source` if the user gave no source.
If the script reports an error, tell the user, fix the cause with the user and run it again.

## 6. Report

Report to the user:

- the locations of the input repository and of the AIMS repository (as printed by the script),
- the next steps printed by the script: push both repositories to the organization's Git
  server, then work in the AIMS repository with the AI assistant.
