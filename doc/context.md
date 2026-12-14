# Context and Constraints

This document describes the context and the constraints of aica-ai-ms (see `README.md`). They
limit the options for the architecture (`doc/architecture.md`) and the implementation. The
content is based on the user's answers.

aica-ai-ms is the application that generates an AI management system (AIMS). The constraints
below distinguish between **aica-ai-ms** itself and the **generated AIMS** that an organization
operates.

## 3rd party systems

- **aica-ai-ms** does not need to interact with any other systems besides the tools it uses,
  such as an AI. Optionally, the AI reads an external, licensed copy of ISO/IEC 42001 that a
  developer configures outside the repository (see `doc/architecture.md`, topic 11).
- **The generated AIMS** must at least reference other systems of the organization by URLs. It
  may also access these systems directly, e.g. through MCP servers.
- **The generated AIMS** can reference an external, licensed copy of ISO/IEC 42001, given at
  its generation, which the AI then consults.

## Programming languages and frameworks

- **aica-ai-ms** uses a minimal set of tools. They must be easily available on a modern macOS
  system.
- **The generated AIMS** uses the tools that are used in the target organization.

## Acceptable licenses of components and frameworks

Only permissive licenses (MIT, BSD, 0BSD, Apache 2.0, ISC) are acceptable for everything that
becomes part of aica-ai-ms or of the generated AIMS. Tools that are only used and not
distributed (e.g. Bash, Git) are not restricted.

## License of the application

- **aica-ai-ms** is published under the **BSD Zero Clause License (0BSD)** (see
  [`LICENSE`](../LICENSE)). It imposes no conditions, so organizations can freely tailor the
  copied templates, skills and scripts.
- **The generated AIMS** uses a license chosen by the organization.

## Legal and regulatory requirements

- **ISO/IEC 42001** is protected by copyright. Its text must not be included in this project,
  neither completely nor partially. Derived texts may be included, such as conformance
  questions and references to its chapters. Chapter and control numbers with short, generic
  headings or terms (e.g. "AI policy", "Competence", "Suppliers") may be used, even if they
  equal the headings of the standard; the wording of its requirements and guidance may not
  (user decision). A licensed copy outside the repositories may be referenced and read by the
  AI (see `doc/architecture.md`, topic 11).
- **aica-ai-ms** does not fall under any other legal or regulatory requirements.
- **The organization** operating the generated AIMS can fall under arbitrarily many
  regulations.

## Operations, distribution and hosting

- **Distribution:** aica-ai-ms is an application, not a template: it is distributed as a
  public GitHub repository that organizations clone and update with `git pull` (see
  `doc/architecture.md`, topic 9).
- **Updates:** the generator is updated with `git pull`; the organization's input data is
  kept separately, so it is not affected (see `doc/architecture.md`, topic 1). An existing
  generated AIMS is not updated automatically, because it differs from the template
  immediately after its creation.
- **Hosting:** the only constraint is a Git server that the organization must provide. This can
  change: if the AIMS includes HTML or PDF exports or Mermaid diagrams, these should be
  supported by the Git server (e.g. GitLab).
