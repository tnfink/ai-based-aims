# TASK-0010: Example AIMS on GitHub and scenario tests (QA measure M2)

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0010 |
| **Short description** | Example AIMS on GitHub and scenario tests (QA measure M2) |
| **Status**        | open <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none|
| **Dependencies**  | TASK-0007, TASK-0029, TASK-0032, TASK-0034, TASK-0053 |

## Motivation

The AIMS template contains no organization, no AI systems and no approved documents. Whoever wants
to try the scripts and skills of an AIMS in operation must first set up an AIMS. An example AIMS on
GitHub that is already set up can be cloned and used immediately: to play with the scripts and
skills as in production, and to show interested organizations what the result of the setup looks
like. It only helps as long as it matches the AIMS template, so it must be easy to update.

The same scenario serves the QA measure **M2 (scenario tests)**, which the user decided in
TASK-0007 (`aims-development/doc/qameasures.md`): flexibility is the highest-rated quality objective
(5), so the setup is tested with several sample organizations.

## Task description

**1. Sample organizations**

Add at least two fictitious sample organizations with fixed answers for every setup task in
`setup/tasks/`, in a form that a script can feed to the scripts the setup tasks use:

- **Nordlicht Haushaltsgeräte GmbH**, the organization of the example AIMS: the profile in TASK-0036
  with its three AI systems, completed where the setup tasks ask for more. Different from the
  profile, its Git server is GitHub with the URL of the example repository, so that the documents
  match the place where the example is used.
- A company in a regulated domain, without a Git server.

All names, functions and addresses are fictitious (domains ending in `.example`, functions instead
of names of persons).

**2. Script that generates an AIMS from a sample organization**

Add a development script (Python, standard library only) that creates the AIMS of a sample
organization in a new directory outside this repository:

- It works on a copy of a commit of the template, runs the initialization script and the scripts of
  all setup tasks up to the state `operational`, with one commit per setup task, and then does the
  first approval as the skill `review-aims-documents` describes. It uses the existing scripts and does not
  repeat their logic. The changes that the AI makes by hand in the setup are part of the fixed
  answers.
- It never initializes or changes the repository of the template: `setup/scripts/init_aims.py`
  deletes the Git history and all remotes. It refuses a target directory that is not empty.
- It fails with a clear message if a setup task has no answers, e.g. after a new setup task was
  added.
- The commits have a fictitious author, not the Git identity of the person who runs the script. The
  date of the first approval is the day of the generation.
- For the example AIMS, some work is left, so that there is something to try: one entry of an AI
  system stays a draft and is due for review, and some information in the entries is "Not known
  yet.".

**3. Scenario tests (QA-11)**

- `unittest` tests generate the AIMS of every sample organization with this script and check the
  result: the state `operational`, the answers in the tailored documents, no placeholders, the
  expected documents due for review, and `aims-development/scripts/check.sh` passes in it.
- `aims-development/tests/test_setup_aims.py` already sets up complete AIMS with and without a Git
  server. Move these complete runs and their answers to the scenario tests instead of testing the
  same twice, so that the duration of `aims-development/scripts/check.sh` hardly grows.
- Set the row QA-11 in `skills/perform-qa-measurements/SKILL.md` to `active` with its command.

**4. Example AIMS on GitHub**

- Publish the generated AIMS of Nordlicht in a public GitHub repository of its own (proposed name:
  `ai-based-aims-example`, next to `ai-based-aims`). It is not a branch of the template, because an
  AIMS has its own history and is cloned on its own. Ask the user for the name and the consent before
  creating the repository and before the first push.
- Its `README.md` begins with a notice: the organization, its AI systems and all approvals are
  fictitious; the example does not claim conformity with ISO/IEC 42001; it is generated from the AIMS
  template (link and commit); changes in this repository are overwritten by the next update, so use a
  clone or a fork to play. Add a few suggestions what to try, e.g. list the documents due for review,
  review the draft entry, add an AI system.
- The initialization removes `LICENSE`. The example gets the license of the template (0BSD) again,
  otherwise nobody would be allowed to use the public repository.
- Link the example in the `README.md` of the template.

**5. Skill to update the example**

Add the development skill `update-example-aims`, which brings the example AIMS up to date after the
AIMS template was changed:

1. Compare the template commit named in the example with the pushed `main` of the template; if there
   is nothing to update, stop. Only a pushed commit is used, so that the link in the notice works.
2. If setup tasks or features were added or changed, complete the answers of the sample organizations
   with the user first, and run the scenario tests.
3. Generate the example into a temporary directory, and replace the content of a fresh clone of the
   example repository by it in **one new commit** that names the template commit. The history of the
   example is kept and never overwritten by a force push, so that existing clones can be updated.
4. If the example contains commits that were not made by this skill, show them to the user before
   they are overwritten.
5. Run `aims-development/scripts/check.sh` in the result, show the user a summary of the changes, and
   push only after their consent. Then check the GitHub Actions run of the example.

**6. Development of the template only**

- The skill, the script, the sample organizations and the scenario tests are template-only files: add
  them to `TEMPLATE_ONLY_FILES` in `setup/scripts/init_aims.py`. The initialization must also remove
  the empty directory of the skill and its row in the skills table of `AGENTS.md`; otherwise an AIMS
  refers to a skill it does not have.
- Document the example AIMS and how it is updated in `aims-development/doc/architecture.md` (topic
  9), and in `aims-development/doc/qameasures.md` (measure M2) that every new setup task, tailoring
  feature and AIMS process extends the sample organizations and the scenario tests.

**Out of scope:** updating the example automatically (e.g. by GitHub Actions); updating the AIMS of
real organizations (TASK-0033); testing the conversation with the AI during the setup (TASK-0054).

## Acceptance criteria

- [ ] At least two sample organizations with fixed answers for every setup task exist, one of them
      without a Git server.
- [ ] One call of the script generates the AIMS of a sample organization in the state `operational`
      with the first approval; tests show that it leaves the repository of the template unchanged,
      refuses a target directory that is not empty, and reports a setup task without answers.
- [ ] The scenario tests generate and check the AIMS of every sample organization, and
      `aims-development/scripts/check.sh` passes in each of them.
- [ ] In the generated example AIMS, `python3 scripts/review.py due` lists exactly the AI system
      whose entry was left as a draft.
- [ ] The example AIMS is in a public GitHub repository, with the notice described above and
      `LICENSE`, and its GitHub Actions run is successful. The `README.md` of the template links to it.
- [ ] In a fresh clone of the example, the AI adds an AI system with the skill `add-ai-system` and
      reviews the draft entry with the skill `review-aims-documents`; the user confirms that both work.
- [ ] The skill `update-example-aims` exists and is registered in `AGENTS.md`. It has been carried out
      once after a change of the template: the example has one new commit that names the new template
      commit, and its earlier history is unchanged.
- [ ] A test shows that an initialized AIMS contains neither the skill, its directory and its row in
      `AGENTS.md`, nor the script, the sample organizations and the scenario tests.
- [ ] The row QA-11 in `skills/perform-qa-measurements/SKILL.md` has a command and the status
      `active`, and the command succeeds.
- [ ] `aims-development/doc/architecture.md` and `aims-development/doc/qameasures.md` are updated as
      described above.
- [ ] `aims-development/scripts/check.sh` passes.

## History

<!-- All status changes, oldest first. Maintained by aims-development/scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-25T20:55+0100 | open   | Task created  |
