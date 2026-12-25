# SETUP-02: Source of the ISO/IEC 42001 text

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-02 |
| **Short description** | Source of the ISO/IEC 42001 text |
| **Status**            | open |

## Purpose

The AIMS does not contain the text of ISO/IEC 42001, because it is protected by copyright. If
the organization has a licensed copy that all users of the AIMS can read, the AI can consult it
there.

## Questions

1. Does the organization have a licensed copy of ISO/IEC 42001 that all users of the AIMS can
   read, outside of this repository? If yes, what is its path or URL? *Proposal:* a URL or a
   path on a shared drive. If there is no common copy: none. Everything works without it, and a
   user can still configure a personal copy (`aims-development/doc/buildAndTest.md`).

## Steps

1. With a common copy, run
   `python3 setup/scripts/setup_aims.py set-iso-source "<path or URL>"`; the path must exist
   on this computer, and it is committed and visible to all users of the AIMS.
2. Without one, run `python3 setup/scripts/setup_aims.py set-iso-source --none`.

## Documents tailored

- `AGENTS.md`: the key `iso_source`, only with a common copy

## Completion check

- The front matter of `AGENTS.md` contains the agreed `iso_source`, or no such key.
- If a source is configured, the AI can read it.
