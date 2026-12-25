# SETUP-01: Name of the organization

| Field                 | Value |
|-----------------------|-------|
| **ID**                | SETUP-01 |
| **Short description** | Name of the organization |
| **Status**            | open |

## Purpose

The AIMS names the organization it belongs to.

## Questions

1. What is the name of the organization, as it should appear in the AIMS?
   *Proposal:* the full legal name, e.g. "Example Ltd". If the AIMS covers only a part of the
   organization, name this part.

## Steps

1. Run `python3 setup/scripts/setup_aims.py set organization_name "<name>"`.

## Documents tailored

- `AGENTS.md`: the key `organization` and the title

## Completion check

- The title of `AGENTS.md` contains the name exactly as the user gave it.
