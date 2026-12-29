# Setup of an AIMS

This directory contains everything used only to turn the AIMS template into the AIMS of an
organization. The final setup task removes it.

| Path              | Content                                                                |
|-------------------|------------------------------------------------------------------------|
| `scripts/`        | `init_aims.py` (initialization), `setup_aims.py` (steps of the setup), `check_state.py` (state check) |
| `skills/`         | the setup skill `setup-aims`                                           |
| `automatic-checks-task.md` | text of the AI task for automatic checks on a Git server other than GitHub |
| `no-git-server.md` | texts for an AIMS without a Git server                                |
| `objectives-issue.md` | text of the issue that reminds the organization of its AI objectives |
| `impacts-issue.md` | text of the issue that reminds the organization of the impact assessments of its AI systems |
| `risks-issue.md`  | text of the issue that reminds the organization of the assessment of its AI risks |
| `statement-issue.md` | text of the issue that reminds the organization of its statement of applicability |
| `starter/`        | documents a new AIMS starts with, at the paths of their targets        |
| `tasks/`          | the setup tasks                                                        |

## States

The front matter key `aims_state` of `AGENTS.md` records the state of the repository:

| State                  | Meaning                                                    |
|------------------------|------------------------------------------------------------|
| `template-development` | the AIMS template and every fresh clone of it              |
| `initialized`          | AIMS of an organization, setup not started                 |
| `in-setup`             | setup in progress                                          |
| `operational`          | set up and in operation; never returns to an earlier state |

`python3 setup/scripts/check_state.py` (QA-16) checks the state: until the end of the setup, the
files in this directory must be complete and well-formed. `aims-development/scripts/check.sh`
runs it as long as it exists.

## 1. Initialize the AIMS

In a fresh clone of the template, run:

```bash
python3 setup/scripts/init_aims.py
```

**The script deletes the complete Git history and all remotes of the clone.** It asks for a
confirmation on standard input, and only `yes` continues. It removes the files needed only to
develop the template, puts the documents of `setup/starter/` in place, sets the state
`initialized` and makes one initial commit, whose message names the commit of the template. It
refuses to run in another state, with uncommitted changes, or if no Git name and email are set
outside the repository (`git config --global`). If it fails before the initial commit is made, it
keeps the Git history.

## 2. Set up the AIMS

Start your AI coding assistant in the repository and ask it to "start the setup". It follows
`setup/skills/setup-aims/SKILL.md`, asks the questions of every setup task and makes one commit
per task after you have confirmed the result. The setup can be interrupted and continued at any
time. The skill uses this script:

| Command of `setup/scripts/setup_aims.py` | What it does                              |
|------------------------------------------|-------------------------------------------|
| `next`                                   | shows the next open setup task; the first call sets the state `in-setup` |
| `done SETUP-01`                          | marks a setup task as done                |
| `set organization_name "Example Ltd"`   | fills in the placeholder with this key in all files; a value of a key ending in `_url` must be an http(s) URL, one ending in `_months` a whole number |
| `set external_issues --file <file>`      | the same with the lines of a UTF-8 text file: for table rows (as many cells as the header has) and for texts whose placeholder is on a line of its own |
| `set-iso-source <path or URL>`, `--none` | sets or leaves out the source of the ISO/IEC 42001 text |
| `no-git-server`                          | replaces all texts on the Git server and pull requests by those of `no-git-server.md`; run it before the storage place, access and backup are filled in |
| `finish --check`                         | checks whether the setup can be finished  |
| `finish`                                 | checks again, sets the state `operational`, and removes this directory and the sections "Setup of the AIMS" in `AGENTS.md` and `README.md` |

## Layout of a setup task

A setup task is a file `setup/tasks/SETUP-<NN>-<slug>.md`. Its ID gives the order. The IDs are
consecutive from `SETUP-01`, and the last setup task is always `finish-setup`. A new setup task
is inserted at its place, and the later ones are renumbered (file name, title and the row
**ID**); this is only allowed in the state `template-development`.

- **Title:** `# SETUP-<NN>: <short description>`
- **Header table** with the rows **ID**, **Short description** and **Status** (`open` or
  `done`; changed only by `setup_aims.py done`; always `open` in the template)
- **Sections**, exactly these and in this order:
  - *Purpose*: why the organization needs this step
  - *Questions*: the questions to ask, with proposed answers; in several rounds only if later
    answers depend on earlier ones
  - *Steps*: the scripts to run, and the changes to make by hand
  - *Documents tailored*: the files that change
  - *Completion check*: how to check the result

The questions are documented only in the setup task. During operation, the tailored documents
are changed like every other document.

Values the setup fills in are placeholders of the form `TO-BE-SET(<key>)`, which
`setup_aims.py set` fills in. The placeholder for the rows of a table is on a line of its own
directly below the header of the table. List new ones in
`aims-development/tests/test_template_content.py`. A setup script that is needed only for the
setup belongs to `setup/scripts/`; its tests are template-only files (`TEMPLATE_ONLY_FILES` in
`setup/scripts/init_aims.py`).
