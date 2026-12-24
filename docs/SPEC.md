# HELIOS OS specification

Version 0.2 (draft for approval), 2026-12-24. Updated to match [HARDWARE_MAP.md](hardware/HARDWARE_MAP.md), build sheet revision 7.

HELIOS OS is the operating system of the TALARIA-8 MK1 field computer. This document says what version 1 is. Each statement traces to a numbered decision (D), upstream fact (F), Hertzmes constraint (H) or hardware point (R) in [DECISIONS.md](DECISIONS.md). The visual identity is in [BRANDING.md](BRANDING.md).

**Status of this draft.** No hardware exists yet. Everything about the Q6A, its Wi-Fi module, the Winstar panel and the power board is taken from documentation, not measurement. Section 17 lists what is unverified. The hardware plan has been checked against this spec (D57). Pins, buses, addresses and rails are in HARDWARE_MAP.md and are not repeated here; that file is the source for the device tree.

## 1. Purpose and users

A handheld clamshell for field radio operation, replacing a Panasonic FZ-M1. The owner is the first user. Later users will be non-technical and will not read a manual, so every routine task must be discoverable by touch (D2).

Goals, in priority order:

1. Hertzmes works reliably with the QMX radio.
2. An ordinary user finds a taskbar, start menu, file manager, settings and setup wizard that behave as they expect.
3. Linux users get a first-rate terminal.
4. RAM use stays low and is measured on every build.
5. Every radio can be switched fully off in software.

## 2. Version 1 scope

**In (D6):** a flashable image that boots to a touch desktop on the Q6A with Hertzmes working with the QMX; Wi-Fi; Bluetooth; audio; GPS and GPS time; battery and charging display; charge profiles; quick toggles; three themes and theme packs; night mode; the LoRa firmware switcher; the Remote Connections tool; first-boot wizard; update checker.

**Deferred:** x86 and Windows programs (D36), A/B image updates and full rollback (D34), other boards and the lite tier beyond the build structure (D42, D43), screen reader (D45), secure boot (D21), other languages (D44).

## 3. Architecture

| Layer | Choice | Decision |
|---|---|---|
| Base | Debian 13 (trixie), arm64 | D3 |
| Kernel | Pinned mainline, built by this project, short patch list; AIC8800 driver built with it | D7 |
| Boot | Radxa UEFI firmware, systemd-boot | D7a |
| Init | systemd | D14 |
| Network | NetworkManager; no ModemManager | D15 |
| Audio | PipeWire, WirePlumber | D16 |
| Display server | Wayland: labwc, with XWayland | D10 |
| Desktop | LXQt panel, menu, PCManFM-Qt, settings | D10 |
| Main application | Hertzmes | D5 |

### Components written for this project

Resident programs are written in C++ with Qt to keep RAM low. Programs opened on demand are written in Python with PySide6. All are GPLv3 (D49) and translatable (D44).

| Component | Kind | Job |
|---|---|---|
| `helios-toggles` | Resident, in the panel | Quick-toggle tiles (D38) |
| `helios-energy` | Resident service | Charger control, charge profiles, battery state, idle timers, power profiles (D22, D23) |
| `helios-radio` | Resident service | Carries out radio on and off requests using the board's hardware description (D25) |
| `helios-setup` | On demand | First-boot wizard (D41) |
| `helios-lora` | On demand | LoRa firmware switcher (D35) |
| `helios-remote` | On demand | Remote Connections: SSH keys, sessions, file transfer (D32) |
| `helios-update` | Timer | Update checker (D33) |
| `helios-theme` | On demand | Theme pack install, export, switch (D51) |
| `helios-hwtest` | On demand | Hardware checklist and report (D53) |

## 4. RAM budgets

| Measure | Budget | Decision |
|---|---|---|
| Idle desktop, after login, no applications | 450 MB or less | D11 |
| Headless (no display session) | 120 MB or less | D11 |

Measured as total RAM minus `MemAvailable`, 60 seconds after login, and reported by CI for every build with a per-process breakdown. A build that exceeds a budget fails.

Expected breakdown. These are estimates to be replaced by measurements:

| Part | Estimate |
|---|---|
| Kernel, systemd, journal | 60 MB |
| NetworkManager | 20 MB |
| PipeWire, WirePlumber | 30 MB |
| gpsd, chrony | 8 MB |
| labwc, XWayland (idle) | 60 MB |
| LXQt panel, session, notifications, desktop | 150 MB |
| HELIOS resident programs | 50 MB |
| Total | about 380 MB |

## 5. Kernel, firmware and boot

- Kernel: one pinned mainline version per release. Patches live in the board folder, each with a note on its upstream status. The starting set is expected to be the May 2026 Q6A series (F2) if it is not yet merged, the Winstar panel table (section 6) and the AIC8800 driver (F3).
- The AIC8800 driver is compiled as part of the kernel package and never built on the device (D7, F5).
- Fallback: if mainline cannot run a part that version 1 requires, that release uses Radxa's vendor kernel and the gap is recorded (D7).
- Firmware: Qualcomm files from linux-firmware. AIC8800 firmware is included only if its licence allows redistribution; otherwise the wizard fetches it (D50).
- Boot: UEFI to systemd-boot to a unified kernel image. The previous kernel remains in the boot menu (D34).
- Drivers required by Hertzmes: `cp210x`, `ch341`, `cdc_acm`, `ftdi_sio`, `snd-usb-audio`. The `dvb_usb_rtl28xxu` driver is blocked so the SDR is free for `rtl_tcp`.

## 6. Display, touch and input

- Final panel: Winstar WF80GSYAUMNG0, 800x1280, 4-lane DSI, driven by the mainline ILI9881C driver with a start-up table for this panel (D8, F10). Bench panel: Radxa Display 8 HD.
- Orientation: landscape, set in the device tree so the boot splash, the passphrase prompt and the desktop all agree. Touch coordinates rotate with it.
- Scaling: 150 %, 853x533 logical pixels (D12).
- Brightness: PWM backlight, controlled from the panel, the power profiles and night mode.
- On-screen keyboard: wvkbd, shown on text focus, with a layer for arrow, function and other keys the 59-key keyboard lacks (D13). Hertzmes uses its own.
- Touch rules: no dependence on hover or right-click in HELIOS components; targets of 44 logical pixels or more (D45, BRANDING). Third-party programs need a working long-press for context menus; this is a test item.
- Physical keyboard: full shortcut set, Tab navigation, a Super key binding for Helios Core.

## 7. Desktop

| Element | Implementation | HELIOS name (D48) |
|---|---|---|
| Desktop | PCManFM-Qt desktop | Horizon |
| Start menu | LXQt menu, touch-sized, with search matching both names | Helios Core |
| Taskbar | LXQt panel, bottom edge | |
| File manager | PCManFM-Qt | Archive · Files |
| Settings | LXQt settings plus HELIOS pages | Configuration · Settings |
| Notifications | LXQt notification service | Signals |
| System monitor | qps or equivalent | Telemetry |
| Power settings | `helios-energy` page | Energy |
| Network | Wi-Fi and Bluetooth panels (D54) | Connections |
| Terminal | foot | Command · Terminal |

### Quick toggles (D38)

One icon at the bottom right of the taskbar opens a panel of tiles: Wi-Fi, Bluetooth, GPS, LoRa, SDR, night mode, keyboard backlight, power profile. The user can reorder, show and hide tiles. A tile is hidden when the board's hardware description says the hardware is absent or not controllable. Each tile shows the real state read back from the hardware, not the last request.

### Themes (D51)

Standard (dark), Daylight (light, high contrast) and Night (red). All colours come from one definition per theme. A theme pack is a folder or archive containing a manifest, the colour definition and optional wallpaper, icons and window frames. Packs are data only. Configuration can install, export and remove them.

### Night mode (D37)

One toggle: backlight dimmed, screen shifted to red, Night theme applied, status lights dimmed if the hardware allows. Optional schedule from sunset and sunrise computed from the GPS position.

## 8. Terminal (D26)

foot, bash, tmux, git, vim, nano, htop, ripgrep, fzf, curl. apt for packages. The default user has `sudo`.

## 9. Applications

- Browser: the wizard offers Firefox ESR or Chromium; both are in the image; the other is removed (D27). It is registered as the default for `xdg-open` (H11).
- Default set (D29): file manager, text editor, image viewer, PDF viewer, media player, calculator, archive tool, browser, Hertzmes, mesh client.
- Sources (D28): apt behind a graphical store. Flatpak supported, not preinstalled.

### Hertzmes integration

| Requirement | How the OS meets it |
|---|---|
| Installation (H1, H2, H9) | Packaged by this project as a Debian package containing a Python virtual environment with pinned wheels. Updated through the OS, with its own update check switched off. |
| Data folder | `HERTZMES_HOME` on the encrypted data partition, mode `0700` (H10). |
| Sound (H4) | WirePlumber rules: default sink and source pinned to the internal codec; USB audio devices never become default; no processing on radio devices. |
| Stable names (H5) | udev rules naming the QMX, Digirig and internal devices, for both sound cards and serial ports. |
| Serial safety (H6) | ModemManager and brltty are not installed and are blocked from installation. The user is in `dialout`. |
| GPS (H7, D17) | Hertzmes reads from gpsd. Until its gpsd mode ships, `/dev/ttyGPS` carries the NMEA stream. |
| Clock (H8) | chrony disciplined by gpsd, with PPS if wired. |
| Helpers (D6a) | `rigctld`, `rtl_tcp` and an ARDOP modem installed. `rtl_tcp` starts when the SDR tile is switched on. |
| Wizard | Optional callsign and grid locator written to Hertzmes settings (D41). |
| CI | The Hertzmes test suite and self-test run on arm64 Debian 13 for every build (D53). |

Other ham programs (WSJT-X, fldigi, JS8Call, Pat, Direwolf) are installable, not preinstalled (D6a).

## 10. Radios and their switches (D25)

| Radio | "On" | "Off" | Depends on |
|---|---|---|---|
| Wi-Fi | Radio unblocked | Radio blocked; module supply cut when Bluetooth is also off (D60) | `WIFI_PWR_EN`; GPIO number to be confirmed |
| Bluetooth | Radio unblocked | Radio blocked; module supply cut when Wi-Fi is also off | Same module |
| GPS | Supply on, gpsd started | gpsd stopped, supply cut | `GPS_PWR_EN` load switch |
| LoRa | Supply on, client started | Client stopped, supply cut | `LORA_PWR_EN` load switch |
| SDR | Supply on, `rtl_tcp` started | `rtl_tcp` stopped, supply cut | `SDR_PWR_EN` load switch |

Where the hardware cannot cut power, the tile says "standby" instead of "off". The switches for each board are listed in its hardware description file, so the same tiles work on other boards (D42).

### LoRa firmware switcher (D35)

1. Read the current firmware type and back up its settings to the data partition.
2. Put the module into its bootloader, show the exact target and firmware file, and ask for confirmation. If the running firmware does not respond, the `LORA_RESET` line forces the bootloader.
3. Copy the firmware and verify the module restarts with it.
4. Install and start the matching client; offer to restore a previous backup for that firmware.

Each firmware is a definition file: name, firmware file, how to detect it, backup and restore commands, client package. Version 1 ships Meshtastic client and MeshCore companion definitions with firmware files in the image.

## 11. GPS, time and location

gpsd owns the GPS port (D17). chrony takes time from gpsd, from the PPS signal if wired (R8), and from network servers when online. Programs get location from gpsd only while the GPS tile is on (D55). The wizard pre-fills the time zone from a fix.

## 12. Power

- Battery data: one BQ40Z50-R2 per pack through the kernel's `sbs-battery` driver, behind an I2C multiplexer (D9, D59). The tray-present signal tells the OS at once when the tray is pulled. The power source in use comes from the LTC4417 status lines. The panel shows each pack's percentage, time remaining, and which source is powering the computer. A missing tray is shown as "tray removed".
- Charging: `helios-energy` writes the BQ25798 settings directly over I2C, since there is no kernel driver (F9). Profiles: Full (wall, vehicle) and Solar (low rate). The service keeps the charger's watchdog fed; if the service stops, the charger falls back to its hardware defaults (12.6 V, 1 A). On a clean shutdown the selected profile is left in place with the watchdog off, so charging continues at that rate while the computer is off (D62). A detected dock selects Full; otherwise the user's last choice applies (D63). Charging below an 11.8 V source is blocked in hardware.
- Input power, charge state and faults are read from the charger and shown in the Energy page.
- Low battery: warnings at set levels, then a clean shutdown before the hardware cutoff.
- Timers (D22): separate settings for battery and external power for screen off, sleep, hibernate and power down. Sleep and hibernate are offered only after passing on the real board. Programs can hold the system awake while operating.
- Profiles (D23): performance, balanced, saver.
- Thermal (D56): throttle before 85 °C with a warning.
- Lid (D58): closing the lid turns the screen and touch off; the computer keeps running.
- Lighting (D61): keyboard backlight and red status lights are dimmable LEDs; night mode dims the status lights.

## 13. Storage and security

| Item | Choice | Decision |
|---|---|---|
| Layout | EFI partition; system slot A (16 GB); system slot B (16 GB, reserved); data partition (rest) | D18 |
| Filesystem | ext4 | D18 |
| Swap | zram at half of RAM | D19 |
| Encryption | Data partition, LUKS2, passphrase on an on-screen keyboard at boot | D20 |
| Secure boot | No | D21 |
| Firewall | nftables: incoming blocked, outgoing open; optional LAN access to ports 8772 and 8774 | D30 |
| SSH server | Installed, off; managed in Remote Connections | D32 |
| Security updates | Automatic, on external power with a network only | D31 |

### Remote Connections (D32)

Saved connections; SSH key creation, listing, renaming and deletion; one-step copy of a key to a host; terminal sessions in foot; a two-pane file transfer view over SFTP; and the switch and allowed-key list for this device's own SSH server. It calls the OpenSSH programs and does not implement any cryptography itself.

## 14. Updates (D33, D34)

Releases are published in the project's GitHub repository as an image and a package repository. `helios-update` checks for a newer release at most once a day when online and raises a Signals notification. Installation uses apt. While the repository is private (D52), the checker needs an access token on the device; this is acceptable for a single owner and must be replaced by a public release channel before other users receive devices.

## 15. Installation and first boot

One image boots from USB and offers "Install to internal drive", naming the target drive and asking for confirmation before any write (D40). The wizard then runs (D41): language, keyboard, time zone, user and password, encryption passphrase, Wi-Fi, browser, LoRa firmware, callsign and locator.

## 16. Build, repository and testing

- Repository: `helios-os`, private (D52).
- Builds run in a pinned container and are reproducible: package versions come from a dated Debian snapshot, and the same inputs must produce the same image checksum.
- Layout:

```text
boards/<board>/     kernel config, patches, device tree, firmware list, hardware description
boards/generic-arm64/   virtual machine image used by CI
rootfs/             package lists and system configuration shared by all boards
components/         the helios-* programs
assets/             branding, backgrounds, icons, themes
build/              container definition and build scripts
tests/              virtual machine smoke tests and helios-hwtest
docs/
```

- CI (D53): build in the container, boot in an ARM64 virtual machine, check desktop start, Hertzmes self-test and RAM budgets, and publish the measured numbers.
- Hardware testing (D53): `helios-hwtest` on the real board before each release, with the saved report attached to the release.
- Any command that writes to a disk, flashes firmware or deletes files is shown to the owner and approved before it runs.

## 17. Unverified items and risks

| # | Item | Effect if it goes wrong | Resolved by |
|---|---|---|---|
| 1 | Mainline kernel state for the Q6A: GPU, display, audio, USB 3 (F2) | Vendor kernel fallback | Milestone 1 |
| 2 | Suspend and hibernate on the Q6A | Timers offer only screen off and power down | Milestone 1 |
| 3 | Winstar driver chip, start-up sequence, touch controller (F10, R6, R7) | No picture or no touch on the final screen | Vendor answers, hardware review |
| 4 | Red-shift through the Qualcomm display driver | Night mode limited to dimming and the red theme | Milestone 1 |
| 5 | GPIO number for the Wi-Fi module supply switch | Wi-Fi and Bluetooth "off" means blocked, not unpowered | Radxa answer |
| 6 | AIC8800 firmware redistribution terms (D50) | Firmware fetched at first boot; no Wi-Fi offline until then | Before first release |
| 7 | PySide6 wheel on Python 3.13; Hertzmes on arm64 and on Wayland (F8, H2, H3) | Pin Python 3.12, or run Hertzmes under XWayland | Milestone 2 |
| 8 | Q6A boot from USB (D40) | Image written to NVMe from another computer | Milestone 1 |
| 9 | Keyboard backlight control (R10) | No backlight tile | Vendor answer |
| 10 | MeshCore settings backup and Linux clients (D35) | Backup step limited for MeshCore | Before the switcher milestone |
| 11 | Long-press context menus in third-party programs | Some menus unreachable by touch | Desktop milestone |
| 12 | ARM64 CI cost for a private repository (D52) | Slower emulated builds | Milestone 0 |
| 13 | Trademark status of HELIOS and TALARIA (D46) | Rename before publishing | Owner |
| 14 | I2C address clash between the multiplexer and the dimmer's all-call address (X1) | Power bus misbehaves | Hardware: move the multiplexer to 0x73 |
| 15 | Linux driver for the on-board clock chip | Fit the optional DS3231 | Milestone 1 |
| 16 | RTL-SDR Blog V4 support in Debian 13 (X2) | Use the V3 | Before buying the SDR |
| 17 | Power-off behaviour of the Q6A with 12 V always present | "Shut down" leaves the board in standby, or it restarts | Radxa answer; `PWR_KILL` circuit if needed |
