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

## Status

Design stage. No hardware has been built or tested. Pin assignments in the hardware map are proposals.
