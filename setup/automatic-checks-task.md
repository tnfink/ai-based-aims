## Motivation

The AIMS contains automatic checks for GitHub, but the organization uses another Git server. Until
this server runs the checks, errors in the AIMS are only found if somebody runs
`aims-development/scripts/check.sh` locally, also in changes that are approved by merge request.

## Task description

- Set up a pipeline on the Git server of the organization
  (`policy/control-of-documented-information.md`, section 2) that runs
  `aims-development/scripts/check.sh` on Linux for every push to the main branch and every merge
  request (pull request). If a check fails, the pipeline fails.
- The pipeline uses Python, Ruff and mermaidx in the versions named in
  `aims-development/doc/developerInfrastructure.md`. It also needs Git and Bash. Add the tools and
  images the pipeline uses to this document.
- Ask the user before the implementation:
  - which runners the Git server provides for Linux;
  - whether the workflow for GitHub, `.github/workflows/checks.yml`, is deleted, because it has no
    effect on another Git server. If so, also remove or adapt the texts that describe it; search
    for `.github/workflows`, `checks.yml` and `QA-15`.
- Describe the pipeline in the table "Structure of the AIMS" of
  `policy/context-of-the-organization.md`, in `aims-development/doc/buildAndTest.md` and in
  `aims-development/doc/architecture.md`, topic 10. The policy needs an approval, so make the change
  in a branch.

## Acceptance criteria

- [ ] The pipeline has run successfully on the Git server for a push to the main branch and for a
      merge request.
- [ ] The pipeline failed for a merge request with a deliberate error, which was not merged.
- [ ] The documents listed above describe the pipeline.
- [ ] The decision of the user on the workflow for GitHub is carried out.
- [ ] `aims-development/scripts/check.sh` passes.
