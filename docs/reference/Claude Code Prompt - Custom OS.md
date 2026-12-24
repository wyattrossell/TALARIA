# Claude Code prompt: custom OS for the cyberdeck

Paste everything below the line into Claude Code in VS Code, in an empty project folder.

---

You are helping me design and build a custom operating system for a handheld ARM computer I am building. Before writing any build code, interview me until every part of the OS is decided and written down.

## What I am building

- Board: Radxa Dragon Q6A (Qualcomm QCS6490, ARM64, 8 GB RAM, NVMe storage).
- Screen: the final panel is a Winstar WF80GSYAUMNG0, an 8 inch 800x1280 4-lane MIPI DSI panel (ILI9881C driver IC, about 900 nits) with an ILI2130 capacitive touch controller on I2C and a PWM-dimmed LED backlight on a custom adapter board. It is used rotated to landscape. Bringing this panel up (device tree entry, start-up code from Winstar's datasheet, touch, backlight) is part of the OS work. Until it arrives, development uses a Radxa Display 8 HD, which has the same size, resolution and interface.
- Input: touch screen and a 59-key sealed silicone USB keyboard (CNKHTECH KH-SK59-197). There is no touchpad or mouse. The keyboard may lack a function row and other keys, so plan key layers, shortcuts and on-screen keys that cover what is missing.
- Name: the computer is called TALARIA-8 MK I.
- GPS: u-blox MAX-M10S on a serial port.
- LoRa: a built-in RAK4631-class module (nRF52840 with SX1262, 915 MHz) on an internal USB port. It must be re-flashable between Meshtastic and MeshCore firmware from the computer. It is off whenever the computer is off.
- Audio: one small speaker and one combined microphone and headphone jack.
- SDR: a built-in receive-only SDR (RTL-SDR class) on an internal USB port, powered off when not in use.
- Power: custom 3-series lithium packs (one internal, one hot-swappable) behind a 12 V regulator. Each pack has a TI BQ25798 charger (I2C address 0x6B) and a TI BQ40Z50-R2 smart-battery fuel gauge (SMBus), and each pack sits on its own branch of a TCA9548A-class I2C multiplexer. The computer charges from a 12 V DC input: a wall brick, a vehicle outlet, or a solar charge controller.
- Dock: a vehicle dock supplies 12 V and USB through spring-pin contacts.
- Radio: a QRP Labs QMX transceiver connects by USB, directly or through the dock, for audio and CAT control.
- Later: the same OS should run on many other ARM boards, including ones with 1 to 2 GB of soldered RAM.

## Goals

1. Feel as easy as Windows for an ordinary user: a taskbar, a start menu, a file manager, settings panels and a first-boot setup wizard, all usable by touch on an 8-inch screen.
2. Offer an excellent terminal experience for Linux users.
3. Use as little RAM as possible. Propose measurable budgets (for example idle desktop RAM and headless RAM), and report measured numbers after every build.
4. Work around the x86-to-ARM gap so x86 Linux and Windows programs can run where practical.
5. Support drivers, Wi-Fi, Bluetooth, audio, GPU acceleration, GPS, web browsers and normal desktop programs.
6. Give quick on-screen toggles for Wi-Fi, Bluetooth, GPS, the LoRa radio and SDR power. There are no hardware kill switches, so the OS must switch each radio fully off.
7. Read battery level, charge state and input power from the BQ25798 chargers, show them in the panel, and offer charge-rate profiles (full rate for wall and vehicle, low rate for solar).
8. Include a night mode with a dimmed, red-shifted screen, and control of the keyboard backlight.
9. Include a simple tool that switches the LoRa radio between Meshtastic and MeshCore firmware, backs up the radio's settings first, and installs the matching client software for whichever firmware is active.

## Be realistic with me

- I expect this to be a custom Linux distribution built on the mainline kernel and an existing base, not a kernel written from scratch. If you think another approach is better, say so and explain why.
- If something I ask for is unrealistic, expensive or likely to fail, tell me plainly and offer the nearest workable option.
- Check current upstream documentation and source for facts about this board, its Wi-Fi and Bluetooth chip, kernel support and firmware. Do not rely on memory, and tell me when you could not verify something.

## Phase 1: interview me

Ask your questions a few at a time (no more than four per turn) and wait for my answers. For each question, give your recommended default and the reason in one or two sentences. Record every decision in `docs/DECISIONS.md` as we go. Cover at least these areas:

- Users, use cases and what "done" looks like for version 1.
- Base system: Debian or Armbian, Alpine or postmarketOS, Buildroot, Yocto. Explain the trade-offs for RAM use, package availability and maintenance.
- Kernel and board support: mainline versus vendor kernel, device trees, firmware blobs, boot chain and bootloader.
- Display and touch: the DSI panel, rotation, brightness control, on-screen keyboard, scaling.
- Graphics and audio stack.
- Wi-Fi, Bluetooth and networking tools.
- GPS, time sync from GPS, and location services.
- Power: battery level reporting from my custom packs, suspend and resume, CPU governors, screen dimming, thermal limits.
- Storage: filesystem, encryption, swap or zram, read-only root, A/B updates.
- Init system and background services, with a RAM cost for each choice.
- Desktop: compositor, panel, launcher, file manager, settings, theme, touch gestures.
- Terminal: shell, terminal emulator, multiplexer, default tools, package manager.
- Browsers: full browsers versus lighter ones, and what each costs in RAM.
- Applications: package sources, sandboxed app formats, default app set.
- x86 compatibility: FEX-Emu or box64, Wine, binfmt setup, and a test list of the programs I care about.
- Amateur radio software: WSJT-X, fldigi, JS8Call, Pat (Winlink), Direwolf and Hamlib.
- Security: disk encryption, firewall, secure boot feasibility, automatic security updates.
- Updates: releases published on GitHub, an update checker that queries the project repository and notifies the user when an update is available, and rollback.
- Portability: how per-board differences are isolated, RAM tiers, a generic ARM64 image.
- Installer and imaging: flashable images and the first-boot wizard.
- Accessibility and languages.
- Licensing: GPL compliance and firmware redistribution.
- Name and branding.
- Testing: emulated ARM64 builds in CI and testing on the real board.

## Phase 2: write the plan

When the interview is complete, write `docs/SPEC.md` and `ROADMAP.md` with small milestones, starting with booting a stock image and taking a hardware inventory. Stop and wait for my approval before building anything.

## Working rules

- This project lives in its own GitHub repository. Set up the repository structure, a README and CI.
- Make builds reproducible and run them in containers.
- Never run a command that writes to a disk, flashes firmware or deletes files without showing me the exact command and getting my approval first.
- Commit in small steps with clear messages.
- Explain choices in plain language. I am comfortable with Linux and programming but I have not built a distribution before.

Start now with your first group of questions.
