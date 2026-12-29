# Developer Infrastructure

This document defines the tools that must be installed on every developer's computer.

AI coding agents working in this repository **can rely on these tools being available** and may use them
in scripts and while executing tasks. Agents must not assume any tool that is not listed here. If a new tool
is needed, add it to this document first, so the whole team installs it.

## Required tools

| Tool   | Minimum version | Purpose                                                    | Check installation  |
|--------|-----------------|------------------------------------------------------------|---------------------|
| Bash   | 3.2             | Shell for running the scripts in `aims-development/scripts/` | `bash --version`    |
| Python | 3.12            | Language of the AIMS scripts and their tests               | `python3 --version` |
| Git    | 2.20            | Version control                                            | `git --version`     |
| Ruff   | 0.17.6          | Static quality check of the Python code (lint and format)  | `ruff --version`    |
| mermaidx | 0.11.4        | Syntax check of the Mermaid diagrams (QA-16)               | `mermaidx --version` |

### Bash

- **macOS / Linux:** preinstalled.
- **Windows:** use [Git Bash](https://gitforwindows.org/) or WSL (Windows Subsystem for Linux).

macOS ships with Bash 3.2, so scripts must not use features of newer Bash versions
(e.g. associative arrays or `mapfile`) unless the minimum version above is raised.

### Python

- Install from [python.org](https://www.python.org/downloads/) or with a package manager
  (e.g. `brew install python` on macOS, `apt install python3` on Debian/Ubuntu).
- Call Python as `python3`; on some systems `python` is missing or points to Python 2.
- Scripts that need third-party packages must document them (e.g. in a `requirements.txt`)
  instead of assuming they are installed globally.

### Git

- **macOS:** run `git --version`; if Git is missing, macOS offers to install the Xcode Command
  Line Tools, which include it. Alternatively: `brew install git`.
- **Linux:** install with the package manager, e.g. `apt install git` on Debian/Ubuntu.
- **Windows:** install [Git for Windows](https://gitforwindows.org/), which also provides Git Bash.
  Enable symbolic links (see below).

Configure your name and email address once, otherwise commits fail:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### Ruff

Ruff is used for the static quality check (`ruff check`, `ruff format --check`, configured in
`ruff.toml`). Version 0.17.6 is the version the check was set up with; install it or a later
stable release, as findings can differ between versions. The CI uses exactly this version: change
`RUFF_VERSION` in `.github/workflows/checks.yml` together with it.

- **macOS:** `brew install ruff`, or `pipx install ruff==0.17.6` for exactly this version.
- **Linux / Windows:** `pipx install ruff==0.17.6` (see the
  [Ruff installation guide](https://docs.astral.sh/ruff/installation/)).

### mermaidx

[mermaidx](https://github.com/MohammadRaziei/mermaidx) (MIT license) runs the original Mermaid library
without Node.js and without a browser. Version 0.11.4 is the version the check was set up with. The CI
uses exactly this version: change `MERMAIDX_VERSION` in `.github/workflows/checks.yml` together with it.
The project marks itself as beta; the user accepted this in TASK-0014.

- **All systems:** `pipx install mermaidx==0.11.4`.
- **Macs with an Intel processor:** there is no ready-made package of the component `quickjs-ng` (state
  2026-12-28), so `pipx` has to build it with a C compiler, e.g. of the Xcode Command Line Tools
  (`xcode-select --install`). This has not been tested.

## Optional tools

These tools are only needed for some activities; scripts must not require them.

| Tool              | Purpose                                                       | Check installation |
|-------------------|---------------------------------------------------------------|--------------------|
| GitHub CLI (`gh`) | Read the result of the CI (QA-15, `perform-qa-measurements`)  | `gh --version`     |
| Pandoc, 3.15 or later | Export of the AIMS to HTML (`scripts/export.py`)          | `pandoc --version` |

Install `gh` with a package manager (e.g. `brew install gh`, or see the
[installation guide](https://cli.github.com/)) and log in once with `gh auth login`.

Install [Pandoc](https://pandoc.org/installing.html) with `brew install pandoc` on macOS and
`winget install --id JohnMacFarlane.Pandoc` on Windows. On Linux, use the package of the Pandoc project (see its
installation guide), because distributions often contain older versions. 3.15 is the only version the
export was tested with; older ones may work, too. The unit tests run without Pandoc; only the test with
the real tools is then skipped.

## GitHub Actions used by the CI

The workflow `.github/workflows/checks.yml` (see `aims-development/doc/buildAndTest.md`) uses
these actions. GitHub loads them; developers do not install them. Their versions are defined in
the workflow.

| Action                 | Purpose                               |
|------------------------|---------------------------------------|
| `actions/checkout`     | Check out the repository              |
| `actions/setup-python` | Install the Python version of the job |

## Git: symbolic links

The repository contains symbolic links, e.g. `.claude/skills` → `../skills`, which makes the skills
in `skills/` available to Claude Code. Git must check them out as real symbolic links.

- **macOS / Linux:** works out of the box.
- **Windows:** Git for Windows checks out symbolic links as plain text files by default, which
  silently breaks them. To enable symbolic links:
  1. Enable *Developer Mode* in the Windows settings (*System → For developers*), or run Git
     with administrator rights.
  2. Enable symbolic links in Git, either by selecting *Enable symbolic links* in the Git for
     Windows installer or with:

     ```bash
     git config --global core.symlinks true
     ```

  3. Clone the repository afterwards. For an existing clone, run `git config core.symlinks true`
     inside it and restore the links with `git checkout -- .claude/skills`.

  Check: `ls -l .claude/skills` must show `skills -> ../skills`, and `ls .claude/skills/` must
  list the skill directories.

## Adding a tool

1. Add a row to the table above with minimum version, purpose and a check command.
2. Add installation notes for the supported operating systems.
3. Tell the team, so everyone installs it.

Tools that do not have to be installed by everyone go into their own sections below the
required tools, created when the first such tool is added:

- **Tools loaded by the build:** tools the build downloads itself (e.g. a build tool wrapper
  and libraries), with a note where their versions are defined.
- **Optional tools:** tools only needed for some activities (e.g. a container runtime to start
  the application locally), in a table with purpose and check command. Scripts and the build
  must not require them.
