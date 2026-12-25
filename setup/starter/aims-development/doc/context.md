# Context and Constraints

This document describes the context and the constraints for changing this AI management system
(AIMS). They limit the options for its architecture (`aims-development/doc/architecture.md`). It
started as a version of the AIMS template: complete the parts marked *to be completed*. The
context of the organization that ISO/IEC 42001 requires belongs to the AIMS documents, not here.

## Systems of the organization

The AIMS references other systems of the organization by URLs and may access them directly,
e.g. through MCP servers (`aims-development/doc/architecture.md`, topic 7).

*To be completed: the systems that matter for changing the AIMS.*

## Tools

The AIMS needs only the tools in `aims-development/doc/developerInfrastructure.md`. The scripts
use the Python standard library only.

## License

*To be completed: the license or confidentiality of this AIMS.* The template was published
under the BSD Zero Clause License (0BSD), which imposes no conditions.

## Legal and regulatory requirements

- **ISO/IEC 42001** is protected by copyright. Its text must not be copied into this repository,
  neither completely nor partially. Reference it by chapter or control number and write derived
  texts in your own words. Short, generic headings (e.g. "AI policy") may be used. A licensed
  copy outside the repository may be read (`aims-development/doc/architecture.md`, topic 11).
- *To be completed: other regulations that limit how the AIMS may be changed.*

## Operations and hosting

- The AIMS is hosted on the organization's Git server, which provides access control and
  approvals by pull requests.
- The AIMS is not updated automatically from the AIMS template; it evolves on its own.
