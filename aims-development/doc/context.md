# Context and Constraints

This document describes the context and the constraints of aica-ai-ms (see `README.md`). They
limit the options for the architecture (`aims-development/doc/architecture.md`) and the
implementation. The content is based on the user's answers.

aica-ai-ms is a project template for an AI management system (AIMS): an organization clones it
and sets up its AIMS in place (see `aims-development/doc/architecture.md`, topics 1 and 9). The
constraints below distinguish between **aica-ai-ms** itself and the **AIMS** that an
organization creates from it and operates.

## 3rd party systems

- **aica-ai-ms** does not need to interact with any other systems besides the tools it uses,
  such as an AI. Optionally, the AI reads an external, licensed copy of ISO/IEC 42001 that a
  developer configures outside the repository (see `aims-development/doc/architecture.md`, topic
  11).
- **The AIMS** must at least reference other systems of the organization by URLs. It
  may also access these systems directly, e.g. through MCP servers.
- **The AIMS** can reference an external, licensed copy of ISO/IEC 42001, given during
  its setup, which the AI then consults.

## Programming languages and frameworks

- **aica-ai-ms** uses a minimal set of tools. They must be easily available on a modern macOS
  system.
- **The AIMS** uses the tools that are used in the target organization.

## Acceptable licenses of components and frameworks

Only permissive licenses (MIT, BSD, 0BSD, Apache 2.0, ISC) are acceptable for everything that
becomes part of aica-ai-ms or of an AIMS. Tools that are only used and not
distributed (e.g. Bash, Git) are not restricted.

## License of the application

- **aica-ai-ms** is published under the **BSD Zero Clause License (0BSD)** (see
  [`LICENSE`](../../LICENSE)). It imposes no conditions, so organizations can freely tailor the
  copied templates, skills and scripts.
- **The AIMS** uses a license chosen by the organization; the initialization script removes
  the template's `LICENSE`.

## Legal and regulatory requirements

- **ISO/IEC 42001** is protected by copyright. Its text must not be included in this project,
  neither completely nor partially. Derived texts may be included, such as conformance
  questions and references to its chapters. Chapter and control numbers with short, generic
  headings or terms (e.g. "AI policy", "Competence", "Suppliers") may be used, even if they
  equal the headings of the standard; the wording of its requirements and guidance may not
  (user decision). A licensed copy outside the repositories may be referenced and read by the
  AI (see `aims-development/doc/architecture.md`, topic 11).
- **aica-ai-ms** does not fall under any other legal or regulatory requirements.
- **The organization** operating the AIMS can fall under arbitrarily many
  regulations.

## Operations, distribution and hosting

- **Distribution:** aica-ai-ms is a project template, distributed like the original template
  for software development: a public GitHub repository that organizations clone. Right after
  the clone, an initialization script wipes the complete Git history and the link to the
  origin; the organization then pushes the new repository to its own Git server, if it has one (see
  `aims-development/doc/architecture.md`, topic 9).
- **Updates:** an AIMS is not updated automatically, because it differs from the template
  immediately after its setup. Usually there is only one AIMS per organization; an AIMS skill
  looks at the central template for improvements that may be ported to the AIMS
  (TASK-0033).
- **Hosting:** the organization provides a Git server, or stores the repository without one,
  e.g. on a notebook (TASK-0039). The Git server should display Mermaid
  diagrams (e.g. GitHub or GitLab).
- **Export:** people without access to the repository get documents, or the whole AIMS, as an HTML file
  (`scripts/export.py`; `aims-development/doc/architecture.md`, topic 8). It does not depend on the Git
  server.
