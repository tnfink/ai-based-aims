# AI management system

This repository contains the AI management system (AIMS) of our organization according to
ISO/IEC 42001. All documents are Markdown files in Git, and an AI coding assistant supports
the AIMS processes with skills and scripts. The AIMS was created from the AIMS template
aica-ai-ms.

## Getting started

1. Clone this repository and install the tools listed in
   `aims-development/doc/developerInfrastructure.md`.
2. Activate the Git hooks once per clone: `git config core.hooksPath .githooks`. They update
   the generated reports with every commit.
3. Start your AI coding assistant in the repository. It reads its instructions from
   `AGENTS.md`.

## Setup of the AIMS

This AIMS is not set up yet. Start your AI coding assistant in the repository and ask it to
"start the setup" (or to continue it); see `setup/README.md`. The end of the setup removes this
section and the directory `setup/`.

## Where to find what

- The section "The AIMS" of the policy `policy/context-of-the-organization.md` describes the
  directories and files of the AIMS.
- `AGENTS.md` contains the instructions for the AI assistant.
- `aims-development/` contains the files used only to change the AIMS; they do not belong to the
  AIMS itself.

## Changing the AIMS

Changes of the documents follow the policy `policy/control-of-documented-information.md`.
Changes of the structure, skills and scripts are specified as tasks in
`aims-development/aitasks/` and follow `aims-development/doc/swDevelopmentProcess.md`;
`aims-development/scripts/check.sh` runs all tests and checks (see
`aims-development/doc/buildAndTest.md`).
