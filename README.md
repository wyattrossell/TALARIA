# TALARIA-8 MK I

A rugged clamshell field computer built around the Radxa Dragon Q6A, and its operating system, HELIOS OS.

This repository is the single source of truth for the project. A decision is not final until it is recorded here.

## Hardware documents

| File | What it is |
|---|---|
| `docs/hardware/HARDWARE_MAP.md` | Pin, I2C, USB and power assignments for the OS team |
| `docs/hardware/HARDWARE_REVIEW.md` | Hardware checked against the OS requirements, proposed changes, vendor questions, sources |
| `docs/hardware/OPEN_ITEMS.md` | Unknowns, vendor questions and bench tests still open |
| `docs/hardware/build-sheet/` | Build sheet PDF (revision 7) and the script that generates it |

To rebuild the build sheet: `pip install reportlab`, then `python3 docs/hardware/build-sheet/build_sheet.py "docs/hardware/build-sheet/TALARIA-8 MK I Build Sheet.pdf"`.

## HELIOS OS documents

HELIOS OS is a custom Linux distribution based on Debian 13 and a mainline kernel, built around the [Hertzmes](https://github.com/wyattrossell/Hertzmes) station program. *Intelligence Beyond the Horizon.*

| File | What it is |
|---|---|
| `docs/SPEC.md` | What version 1 of the OS is |
| `ROADMAP.md` | OS milestones, in order |
| `docs/DECISIONS.md` | Every OS design decision, with its reason and source |
| `docs/BRANDING.md` | Visual identity: palette, logo, terminology, touch rules |
| `docs/HARDWARE_REVIEW_PROMPT.md` | What the OS needs from the hardware design |
| `HERTZMES_OS_REQUIREMENTS.md` | What Hertzmes needs from the OS |
| `docs/reference/` | Palette and logo concept images |

## Status

Design stage. No hardware has been built or tested, and no OS build code exists yet. Pin assignments in the hardware map are proposals. The OS specification and roadmap are drafts awaiting approval.

## Licence

Code written for this project is licensed under GPLv3. Third-party components keep their own licences.
