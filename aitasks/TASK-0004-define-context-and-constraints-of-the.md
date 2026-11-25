# TASK-0004: Define context and constraints of the application

| Field             | Value                                                         |
|-------------------|---------------------------------------------------------------|
| **ID**            | TASK-0004 |
| **Short description** | Define context and constraints of the application |
| **Status**        | done <!-- One of: open, in-work, waiting, done, aborted -->   |
| **External link** | none |
| **Dependencies**  | TASK-0002, TASK-0003 |

## Motivation

The context and constraints of the application limit the options for the architecture and the
implementation. Knowing early which 3rd party systems must be included, which programming
languages or frameworks are prescribed, which licenses of the components and frameworks used
are acceptable, which legal or regulatory requirements apply and how the application will be
operated, distributed and hosted prevents design decisions that would later have
to be reverted, and gives humans and AI agents a documented basis for all further work.

## Task description

Define the context and constraints of the application by asking the user the following
questions:

- Are there 3rd party systems that must be included?
- Are there constraints on programming languages or frameworks?
- Which licenses are acceptable for the components and frameworks used to build the
  application (e.g. only permissive licenses such as MIT or Apache 2.0, no copyleft licenses
  such as the GPL, or a list approved by the company)?
- Under which open source license is the application itself published? `README.md` states
  that aica-ai-ms is open source under an open license, but no license has been chosen yet
  (e.g. MIT, Apache 2.0, EUPL 1.2 or GPL 3.0). The license must be compatible with the
  acceptable licenses of the components.
- Are there legal or regulatory requirements?
- Are there constraints on operations, distribution and hosting (e.g. cloud providers, hosting
  location, rules of the company's IT, an app store or a download website, code signing, how
  updates reach the users)?

Before each question, give the user a few examples of what it could mean for this
application, derived from `README.md` and `doc/qualityobjectives.md` (e.g. a company login
for "only authorized users", an email system for notifications, data protection such as the
GDPR if the application stores personal data, no copyleft licenses if the application is
sold as closed source, hosting that allows an easy move between clouds, or distribution as a
signed download). Base the examples also on how the application is made available, as
described in `README.md`. The examples only help the user; they do not suggest an answer.

Record the results in `doc/context.md`, with one section per question.

For the license of the application: add a `LICENSE` file with the standard text of the chosen
license in the repository root, and name the license with a link to `LICENSE` in the section
"Availability" of `README.md`.

This should be done after TASK-0002 and TASK-0003, so the domain, problems and features of the
application described in `README.md` and its quality objectives in `doc/qualityobjectives.md`
are known. The answers come from the user; the AI asks for them and does not invent them.

## Acceptance criteria

- [x] The AI has asked the user about 3rd party systems, constraints on programming languages
      or frameworks, acceptable licenses of components and frameworks, the license of the
      application, legal or regulatory requirements, and constraints on operations,
      distribution and hosting, and has given examples related to this application for each
      question.
- [x] `doc/context.md` exists and has one section per question.
- [x] `doc/context.md` describes the 3rd party systems that must be included, or states that
      there are none.
- [x] `doc/context.md` describes the constraints on programming languages and frameworks, or
      states that there are none.
- [x] `doc/context.md` describes the licenses that are acceptable for components and
      frameworks, or states that there are no restrictions.
- [x] `doc/context.md` names the open source license of the application, as chosen by the
      user.
- [x] `LICENSE` exists in the repository root and contains the standard text of the chosen
      license; the section "Availability" of `README.md` names the license and links to
      `LICENSE`.
- [x] `doc/context.md` describes the legal and regulatory requirements, or states that there
      are none.
- [x] `doc/context.md` describes the constraints on operations, distribution and hosting, or
      states that there are none.
- [x] The content of `doc/context.md` is based on the user's answers.

## History

<!-- All status changes, oldest first. Maintained by scripts/tasks.sh status; do not edit. -->

| Timestamp                | Status | Comment       |
|--------------------------|--------|---------------|
| 2026-11-11T16:22+0100 | open   | Task created  |
| 2026-11-25T10:53+0100 | in-work | Implementation started |
| 2026-11-25T11:07+0100 | done | All acceptance criteria and the Definition of Done are fulfilled |
