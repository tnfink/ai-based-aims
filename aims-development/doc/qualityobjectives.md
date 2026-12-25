# Quality Objectives

This document defines the quality objectives of aica-ai-ms (see `README.md`). They are based on
the 9 quality characteristics of the product quality model of **ISO/IEC 25010:2023** and guide
the architecture and the QA measures of the project.

**Rating scale:** each characteristic is rated from **1 (least important)** to
**5 (most important)** for this application. The ratings and explanations were given by the
user.

| Characteristic         | Rating | Explanation |
|------------------------|--------|-------------|
| Functional suitability | 4      | Compliance with ISO/IEC 42001 is important for regulatory requirements. |
| Performance efficiency | 3      | The speed is mainly determined by the AI used. Therefore the skills and all AI instructions must be optimized for minimum token usage, and the documents the AI needs to read must be focused on the AIMS processes, so that the AI does not need to filter too much information and what it reads stays in the context window. |
| Compatibility          | 4      | The AIMS must work with all relevant AI models and providers. The Markdown syntax and embedded tools (such as Mermaid) must be widely available and easy to use. Only standard Git may be used. |
| Interaction capability | 3      | The user needs to understand Markdown, Git and AI usage. The AI must provide an interface that supports the user in natural language in all ways. The AI must never corrupt the AIMS: all activities that can be scripted must be scripted to ensure the consistency of all documents, and the AI mainly uses these scripts to access the AIMS. |
| Reliability            | 4      | It is very important that the AIMS is not corrupted and stays consistent. Every change must be explainable. |
| Security               | 3      | The usual security requirements apply: every access must be authenticated and authorized, and every change must be recorded. Most of this is provided by Git itself. |
| Maintainability        | 4      | An AIMS is in operation for many years, so its processes are continuously improved and changed according to the needs of the organization. New versions of ISO/IEC 42001 must also be incorporated. |
| Flexibility            | 5      | The AIMS must be tailored to the exact needs of the organization: its processes, the tools it uses, the domain it works in and the competences of its users. |
| Safety                 | 1–5    | Depends on the domain the organization works in and cannot be decided yet: for an organization operating a web shop it is of the lowest importance, for an organization using AI for medical purposes it is a 5. |
