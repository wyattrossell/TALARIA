# TALARIA-8 MK I: decision log

Every design decision for the OS is recorded here during the Phase 1 interview.
Status values: **Decided**, **Proposed** (recommended, awaiting answer), **Open**.

Reference documents: the build sheet (rev 7) and `HARDWARE_MAP.md`, `HARDWARE_REVIEW.md` and `OPEN_ITEMS.md` under `docs/hardware/`, and `docs/HERTZMES_OS_REQUIREMENTS.md` (Hertzmes 0.2.0).

## Given by the project brief and build sheet (fixed)

| Area | Fact |
|---|---|
| Purpose | Replace a Panasonic FZ-M1. Touch-screen clamshell for field radio work. |
| Board | Radxa Dragon Q6A, Qualcomm QCS6490, ARM64, 8 GB RAM, M.2 2230 NVMe |
| Screen | Final screen not selected: 8 to 9 inch touch, about 1,000 nits. The Radxa Display 8 HD (800x1280 DSI) is the bench screen only. |
| Input | Touch screen and CNKHTECH KH-SK59-197 keyboard (59 backlit keys, USB). No pointer device. The layout may lack arrow and function keys. |
| GPS | u-blox MAX-M10S on the board's serial pins |
| LoRa | RAK4631-class (nRF52840 + SX1262, 915 MHz) on internal USB; re-flashable between Meshtastic and MeshCore; off when the computer is off |
| SDR | Receive-only RTL-SDR class on internal USB; powered off when unused |
| USB | Internal USB 2.0 hub with switchable port power (model not selected) |
| Audio | One speaker with amplifier, one combined mic/headphone jack. Whether the Q6A jack has a mic input is unconfirmed. |
| Power | Internal 3S1P pack (about 54 Wh) and hot-swap 3S3P tray (about 162 Wh). One TI BQ25798 per pack on I2C. LTC4417 priority controller. Pololu S13V25F12 12 V regulator. 12 V DC input, 10 to 16 V. |
| Charging | OS sets charge rate over I2C: full for wall and vehicle, low for solar. Charging stops when the source falls to about 11.8 V. |
| Dock | Vehicle dock: 12 V and USB over spring pins |
| Radio | QRP Labs QMX over USB (audio and CAT), direct or through the dock |
| Targets | 12 hour runtime; about 6.5 to 7 W indoors (est.) |
| Future | Same OS on other ARM boards, down to 1 to 2 GB RAM |

## Verified upstream facts

Checked 2026-12-24. Each item lists how far it was verified.

| # | Fact | Source | Confidence |
|---|---|---|---|
| F1 | A basic mainline device tree for the Dragon Q6A was submitted by Radxa (Xilin Wu) in September 2025 and applied. | [LKML v5 thread](https://lkml.iu.edu/2510.3/11431.html) | Verified from list archive |
| F2 | A May 2026 six-patch series (Graham O'Connor) enables GPU, display pipeline, USB3 SuperSpeed and regulators, tested on mainline 7.0.9. | [LKML cover letter](https://lkml.iu.edu/2605.2/12735.html) | Posted; **merge status not verified** |
| F3 | Wi-Fi and Bluetooth come from a Quectel FCU760K module (AIC8800D80 chipset), **not** a Qualcomm WCN chip. It needs an out-of-tree AIC8800 driver; there is no mainline driver. | [LKML cover letter](https://lkml.iu.edu/2605.2/12735.html), [LinuxGizmos](https://linuxgizmos.com/radxa-rolls-out-dragon-q6a-featuring-qualcomm-qcs6490-12-tops-npu-and-6th-gen-ai-engine/) | Verified from two sources |
| F4 | Armbian publishes images for this board (26.11.3; Debian 13 minimal and Ubuntu 26.04 GNOME). The board boots through UEFI firmware and Armbian needs the latest UEFI release. | [Armbian board page](https://www.armbian.com/radxa-dragon-q6a/), [Radxa docs](https://docs.radxa.com/en/dragon/q6a/other-system/armbian) | Verified from search summary; pages not read in full |
| F5 | On Armbian, the AIC8800 DKMS driver has failed to rebuild after kernel upgrades, removing Wi-Fi until reinstalled. | [Armbian forum](https://forum.armbian.com/topic/60133-wifi-gone-on-current-version/) | User reports |
| F6 | Users report the Radxa Display 8 HD showing backlight but a black image on the Q6A. | [Radxa forum](https://forum.radxa.com/t/radxa-dragon-q6a-firmware-snapshot/28886) | User reports; current state unknown |
| F7 | Radxa's officially supported systems are Qualcomm Linux (Yocto) and Android 14. | [Radxa docs](https://docs.radxa.com/en/dragon/q6a) | Verified |
| F8 | Current PySide6-Essentials aarch64 wheels (6.10, 6.11) are tagged `manylinux_2_39`: they need glibc 2.39 or newer. Debian 12 (glibc 2.36) cannot install them; Debian 13 (glibc 2.41) can. | [PyPI](https://pypi.org/project/PySide6-Essentials), [Qt download mirror](https://download.qt.io/official_releases/QtForPython/pyside6-essentials/pyside6_essentials-6.11.1-cp310-abi3-manylinux_2_39_aarch64.whl.mirrorlist) | Wheel tag verified; install on Python 3.13 **not yet tried** |
| F9 | The BQ25798 has no mainline Linux driver. A driver for its sibling, the BQ25792, was in review in mid 2026 (v7, partly applied). | [patchew v7](https://patchew.org/linux/20260603-bq25792-v7-0-d487bed276d0@flipper.net/), [TI E2E](https://e2e.ti.com/support/power-management-group/power-management/f/power-management-forum/1510424/bq25798-inquiry-about-available-driver-support-for-bq25798) | Verified as of mid 2026; later merge not checked |
| F10 | The Winstar WF80GSYAUMNG0 is an 8 inch IPS panel, 800x1280, 900 nits typical, 4-lane MIPI DSI, driver IC "ILI9881C or equivalent", 5-point capacitive touch over I2C. Mainline Linux has an ILI9881C panel driver that takes per-panel start-up tables. | [Winstar product page](https://www.winstar.com.tw/products/tft-lcd/ips-tft/8-inch-touchscreen-display.html), [datasheet](https://www.winstar.com.tw/d/489/WF80GSYAUMNG0.pdf) | Specs verified from product page; **touch controller IC, start-up sequence and connector pinout not read** (datasheet text did not extract) |

### Not yet verified

- Whether suspend and resume work on this board under any kernel.
- Whether the DSI bench panel and its touch controller work on mainline, and which kernel version first carries the May 2026 series.
- State of audio (LPASS), video decode and the NPU on mainline.
- Whether the AIC8800 module can be fully powered down (enable pin) or only soft-blocked with rfkill.
- Whether the BQ25798 register map is close enough to the BQ25792 to reuse that driver.

## Constraints from Hertzmes

Hertzmes is the owner's own station program (Python 3.12, PySide6 QtWidgets, GPLv3) and the main application of this device. Its requirements file binds the OS as follows.

| # | Constraint | Effect on the OS |
|---|---|---|
| H1 | glibc, aarch64, PySide6 wheel must install | Rules out Alpine and postmarketOS (musl). Needs glibc 2.39 or newer (F8). |
| H2 | CPython 3.11 or newer; tested on 3.12 | Debian 13 ships 3.13: must be tested, in CI, before hardware arrives. |
| H3 | X11 is the tested display path; Wayland untried | A Wayland desktop needs XWayland or Qt's Wayland plugin, and a test. |
| H4 | Radio sound card must never be the default device and must receive no audio processing | Audio policy that pins defaults to the internal codec and leaves USB radio devices raw. |
| H5 | Stable names for sound devices and serial ports | udev rules for the QMX, Digirig and the internal devices. |
| H6 | Nothing may probe serial ports or pulse RTS/DTR | No ModemManager, no brltty. |
| H7 | Hertzmes opens the GPS port itself; gpsd must not hold the same port | Conflicts with system GPS time sync. Needs a sharing design. **Open.** |
| H8 | Clock within 1 second, offline | GPS time discipline or a real-time clock. |
| H9 | Built-in updater picks x86-64 files on Linux | The OS packages and updates Hertzmes itself. |
| H10 | Secrets are only obscured on Linux | Disk encryption and `0700` data folder. |
| H11 | A default web browser reachable through `xdg-open` | Required for Winlink forms. |
| H12 | VARA is not practical on ARM | Winlink over HF uses ARDOP. |

## Hardware design points raised by the OS work

These need an answer from the hardware side while the power board is still on paper.

| # | Point | Why it matters |
|---|---|---|
| R1 | The BQ25798 is a charger, not a fuel gauge. | **Resolved by D9:** a BQ40Z50-R2 gauge on each pack. |
| R2 | Every BQ25798 answers at the fixed I2C address 0x6B (confirmed by the owner). | **Resolved by D9:** one multiplexer branch per pack. |
| R3 | The swap tray's gauge sits on a removable sled. | **Resolved by D9:** the OS treats a missing gauge on the tray branch as "tray removed", not as a fault. |
| R6 | The Winstar panel needs a carrier or adapter between its flex cable and the Q6A's DSI connector, a backlight LED driver with PWM dimming for a 900-nit backlight, and its touch controller on an I2C bus with interrupt and reset lines. | The OS needs each of these described in the device tree. The touch controller IC must be known before a driver can be chosen. |
| R7 | The datasheet says "ILI9881C or equivalent". | Winstar may change the driver IC between production lots; a different IC needs a different start-up table or driver. Ask Winstar to confirm the IC and supply the start-up sequence for the lot you buy. |
| R8 | The MAX-M10S has a pulse-per-second (PPS) output. | Wiring PPS to a GPIO lets the clock be set to well under a millisecond; without it, serial timing alone gives tens of milliseconds, which is still inside FT8's 1 second need. |
| R4 | "Fully off" for GPS needs a switch. | The MAX-M10S on serial pins stays powered unless a load switch on a GPIO cuts its supply. |
| R5 | LoRa and SDR power go through the switchable USB hub. | The hub must support per-port power switching that really cuts VBUS; many hubs claim it and do not. |

## Decisions

| # | Area | Decision | Reason | Status |
|---|---|---|---|---|
| D1 | Approach | Custom Linux distribution on an existing base and the mainline kernel; no new kernel. | All the hardware has Linux drivers; a new kernel would take years and gain nothing. | Decided |
| D2 | Users | The owner is the main user: field operations and radio integration. Other, non-technical users follow, so the system must be usable without training. | Owner's answer, round 1. | Decided |
| D3 | Base system | Debian 13 (trixie), arm64, built with our own image tooling. Armbian is a reference for board support, not the base. | glibc 2.41 satisfies the PySide6 wheel (H1, F8). Largest package set, including Hamlib, rtl-sdr, Direwolf, FEX and Wine. Security updates come from Debian. Armbian already proves Debian 13 boots on this board (F4). | Decided |
| D4 | Hardware status | No parts in hand; parts selected and case CAD started. Early milestones run in emulation and CI. | Owner's answer, round 1. | Decided |
| D5 | Main application | Hertzmes is preinstalled, packaged by the OS and tested in CI on arm64. | It is the purpose of the device. | Decided |
| D6 | Version 1 definition of done | A flashable image that boots to a touch desktop with Hertzmes working with the QMX, plus Wi-Fi, Bluetooth, audio, GPS, battery readout, radio toggles, night mode and the LoRa firmware switcher. Deferred to later versions: x86 emulation, A/B updates, other boards. | Each deferred item is a project of its own and none blocks daily use. | Decided |
| D6a | Ham software set | Ship Hertzmes and its helpers only (`rigctld`, `rtl_tcp`, an ARDOP modem). WSJT-X, fldigi, JS8Call, Pat and Direwolf are installable but not preinstalled. | Hertzmes already covers those modes; duplicates cost storage and confuse new users. | Decided |
| D7 | Kernel | A pinned mainline kernel built by this project, with a short patch list. The AIC8800 Wi-Fi and Bluetooth driver is compiled into the same kernel package, not built on the device. Fallback: Radxa's vendor kernel for a release if mainline blocks a required part. | Building the driver with the kernel prevents Wi-Fi disappearing after a kernel update (F5). | Decided |
| D7a | Boot chain | Radxa's UEFI firmware, then systemd-boot. | UEFI is the supported boot path on this board (F4); systemd-boot is small and supports boot counting for later rollback. | Decided |
| D8 | Final screen | Winstar WF80GSYAUMNG0 (F10), a bare DSI panel, driven through the mainline ILI9881C driver with a start-up table added for this panel. The Radxa Display 8 HD stays as the bench screen. | Owner's choice. The driver IC already has mainline support, so the work is a table and a device tree, not a new driver. Open hardware points: R6, R7. | Decided |
| D9 | Battery gauge and power bus | Each pack carries a TI BQ40Z50-R2 (gauge, protection, balancing; replaces the separate BMS), read over SMBus by the standard `sbs-battery` driver. Each pack's BQ25798 and gauge share one branch of a TCA9548A-class I2C multiplexer on the power board. A missing gauge on the tray branch means the tray is out. | Owner's design. The gauge travels with the sled, so a swapped pack reports its own charge. | Decided |
| D10 | Desktop | labwc (Wayland compositor) with the LXQt panel, start menu, file manager (PCManFM-Qt) and settings, plus this project's own quick-toggle panel for radios, battery and night mode. Hertzmes runs through XWayland first; Qt's native Wayland mode is tested in CI and adopted if it passes. | Windows-like layout at low RAM; Wayland handles touch, rotation, scaling and night colour better than X11 (H3). | Decided |
| D11 | RAM budgets | Idle desktop at or under 450 MB; headless at or under 120 MB. Measured and reported after every build. | Starting estimates; revised once first measurements exist. | Decided |
| D12 | Scaling | 150 %, giving 853x533 logical pixels in landscape. | Matches the smallest layout Hertzmes was designed for and gives finger-sized touch targets. | Decided |
| D13 | On-screen keyboard | wvkbd, shown when a text field is tapped, with a layer for arrow and function keys. Hertzmes keeps its own keyboard. | Small, and covers keys the 59-key keyboard may lack. | Decided |
| D14 | Init | systemd. | Debian's default; settings panels, the wizard and services expect it. About 15 to 25 MB. | Decided |
| D15 | Networking | NetworkManager. ModemManager is not installed (H6). | Settings panels and the wizard talk to it. About 20 MB. | Decided |
| D16 | Audio | PipeWire with WirePlumber. Rules pin the default sink and source to the internal codec, never let a USB audio device become default, and apply no processing to radio sound cards (H4). | Desktop programs and Bluetooth audio expect it. About 30 MB. | Decided |
| D17 | GPS sharing | gpsd is the only program that opens the GPS port; it disciplines the clock through chrony (with PPS if wired, R8). Hertzmes gains a gpsd client mode and reads position and time from gpsd. Until that Hertzmes change ships, a virtual serial port `/dev/ttyGPS` carries the same NMEA stream so nothing is blocked. | One owner for the port is the reliable arrangement; a native gpsd client in Hertzmes is cleaner than a permanent virtual port. Resolves H7. | Decided |
| D18 | Storage layout | ext4. Two system slots of about 16 GB each (only one used in version 1; the second reserved for A/B updates) and one data partition for the rest of the drive, holding home folders and Hertzmes data (`HERTZMES_HOME`). | Reserving the second slot now avoids a re-flash when A/B updates arrive. User data survives system updates. | Decided |
| D19 | Swap | zram (compressed RAM swap) at half of RAM. No disk swap by default. | Cheap protection against running out of memory, most useful on 1 to 2 GB boards. Hibernate, if adopted (D22), would add an encrypted swap area. | Decided |
| D20 | Encryption | The data partition is encrypted (LUKS2) and unlocked at boot with a passphrase typed on an on-screen keyboard. System slots are not encrypted. | Protects Hertzmes secrets (H10) if the device is lost, while keeping updates and recovery simple. | Decided |
| D21 | Secure boot | Not in version 1. | Qualcomm secure boot burns keys into the chip permanently and can brick the board. Whether Radxa's UEFI offers a reversible option is **not yet verified**. | Decided |
| D22 | Idle and power timers | Settings offer separate timers for battery and external power: screen off, sleep, hibernate and power down. Sleep and hibernate are shown only if they pass testing on the real board; until then the working actions are screen off and power down. Radio programs can hold the system awake while they are operating. | Owner's request. Suspend and hibernate are unverified on this board, and hibernate also needs an encrypted swap area as large as RAM. | Decided |
| D23 | Power profiles | Performance, balanced and saver, selectable from the panel; each sets CPU speed limits and screen brightness. | Simple control over runtime. | Decided |
| D24 | Lid | No lid sensor in the current hardware. The screen turns off by timer or power button. | Owner's answer. Adding a Hall-effect sensor later needs only a device tree change (R9). | Decided |
| D25 | Radio power control | Software toggles only; no physical switches on the case. Wi-Fi and Bluetooth: radio blocked and driver unloaded. GPS, LoRa and SDR: see R4 and R5 for how the toggle reaches the hardware. | Owner's requirement. | Decided |
| D26 | Terminal | foot terminal emulator, bash, tmux, and git, vim, nano, htop, ripgrep, fzf and curl. apt is the package manager. | foot is the lightest full Wayland terminal; bash is what Debian documentation assumes. | Decided |
| D27 | Browser | The first-boot wizard asks the user to choose Firefox ESR or Chromium. Both are carried in the image so the choice works with no network; the one not chosen is removed to free space and can be installed later. | Owner's decision. A field device may be set up offline. | Decided |
| D28 | Application sources | Debian apt as the main source, behind a graphical app store. Flatpak is supported but not preinstalled. | Flatpak runtimes cost 1 GB or more of storage. | Decided |
| D29 | Default apps | File manager, text editor, image viewer, PDF viewer, media player, calculator, archive tool, the chosen browser, Hertzmes, and the mesh client for the active LoRa firmware. No office suite. | Small set covering ordinary use. | Decided |
| D30 | Firewall | Incoming blocked, outgoing allowed (nftables). A settings switch opens the Hertzmes mail ports (8772, 8774) to the local network. | Safe default for a device that joins unknown networks. | Decided |
| D31 | Security updates | Debian security updates install automatically, only on external power with a network connection. | Never spends battery or a metered field link. | Decided |
| D32 | Remote access tool | A graphical "Remote Connections" tool written for this project: saved connections; create, list, rename and delete SSH keys; copy a key to a remote host; open a terminal session; open a two-pane file transfer view over SFTP (the WinSCP role); and a switch for this device's own SSH server with its list of allowed keys. SSH server is off by default. | Owner's request. No existing Linux program combines key management with WinSCP-style transfer in a touch-friendly form; the nearest (FileZilla, Seahorse) are separate and not built for touch. The tool wraps OpenSSH, so the security-critical parts are not rewritten. | Decided |
| D33 | Updates in version 1 | Releases are published on GitHub as full images plus a package repository. A checker asks the project's GitHub repository for the newest release, at most once a day and only when online, and shows a panel notification. Installing uses apt. | Simple, and uses tooling Debian already provides. | Decided |
| D34 | Rollback | Version 1: the previous kernel stays bootable from the boot menu. Version 2: A/B image updates into the reserved second slot (D18) with automatic return to the last working system. | Full rollback needs A/B, which is deferred (D6). | Decided |
| D35 | LoRa firmware switcher | Supports Meshtastic client firmware and MeshCore companion firmware over USB. Firmware files are bundled in the image for offline switching; newer ones are fetched when online. Steps: back up settings to the data partition, put the module into its bootloader, copy the firmware, install and launch the matching client. Each firmware is described by a small definition file (name, firmware file, backup and restore commands, client package), so other firmware variants can be added later without changing the tool. | Owner's decision, including the extension point for future firmware. MeshCore settings export and the available Linux clients are **not yet verified**. | Decided |
| D36 | x86 and Windows programs | Deferred to a later update. The focus is ham radio programs; the list of programs to test will be written before that work starts. Planned approach: box64 with Wine. | Owner's decision. box64 needs no separate x86 system image, which suits low-RAM boards. | Decided |
| D37 | Night mode | One toggle that dims the backlight, shifts the screen to red and switches to a dark red theme, with an optional schedule from GPS-derived sunset. | Owner accepted the default. Red-shift depends on the Qualcomm display driver supporting colour adjustment: **not yet verified**. | Decided |
| D38 | Quick toggles | All toggles (Wi-Fi, Bluetooth, GPS, LoRa, SDR, night mode, keyboard backlight, power profile) live behind one icon at the bottom right of the taskbar. It opens a panel of tiles that the user can reorder, show or hide. A tile whose hardware is absent or not controllable on a given board is hidden. | Owner's decision. One place for every switch keeps the learning curve low. | Decided |
| D39 | Keyboard backlight | A tile in the quick-toggle panel. Whether the OS can control the KH-SK59-197 backlight is unknown (R10); the tile appears only if it can. | Owner's decision; hardware answer pending. | Decided |
| D40 | Installer | One image that boots from a USB drive and offers "Install to internal drive", showing the exact target and asking for confirmation before writing. If the Q6A cannot boot from USB under Radxa's firmware (**not yet verified**), the image is written to the NVMe drive from another computer. | One file serves trying, installing and recovery. | Decided |
| D41 | First-boot wizard | In order: language, keyboard layout, time zone (pre-filled from GPS), user name and password, encryption passphrase, Wi-Fi, browser, LoRa firmware, and an optional callsign and grid locator that pre-fill Hertzmes. | Covers everything a new user must decide, once. | Decided |
| D42 | Portability | One folder per board holds kernel settings, device tree, firmware and a hardware description file (which radios, chargers and switches exist). Everything else is shared. A generic ARM64 image for virtual machines is built first. | Keeps board differences in one place; the generic image serves CI while no hardware exists (D4). | Decided |
| D43 | RAM tiers | "Full" for 4 GB and up. "Lite" for 1 to 2 GB: lighter browser, no Chromium, fewer background services. | The same OS must fit small boards. | Decided |
| D44 | Languages | English only in version 1; every tool written for this project is translatable from the start. | Translation can be added without rework. | Decided |
| D45 | Accessibility | Large-text setting, high-contrast theme, touch targets of at least 44 logical pixels (about 9 mm on this screen at 150 %). Screen reader deferred: the usual one needs brltty, which probes serial ports (H6). | Fits the touch rules in `BRANDING.md`. | Decided |
| D46 | Names | The OS is **HELIOS OS**, "Field Operating System", tagline "Intelligence Beyond the Horizon." The hardware is TALARIA-8 MK1. Hertzmes keeps its own identity. | Owner's brief, recorded in `BRANDING.md`. "Helios" is a common product name: a trademark check is needed before publishing, as for TALARIA. | Decided |
| D47 | Visual identity | Palette, SOLAR SIGNAL logo, artwork set and touch rules as in `BRANDING.md`, applied through one central colour definition. | Owner's brief. | Decided |
| D48 | Terminology | The HELIOS terms in `BRANDING.md`, shown with the familiar word beside them wherever a new user must find something ("Archive · Files", "Command · Terminal"); search matches both. Horizon, Signals, Energy and Telemetry stand alone. | Keeps the identity without raising the learning curve (D2). | Decided |
| D49 | Licence | This project's own code is GPLv3. Each release publishes source for every GPL component. | Matches Hertzmes. Proposed in rounds 7 and 8 with no objection. | Decided |
| D50 | Firmware redistribution | Qualcomm firmware ships from linux-firmware. AIC8800 firmware ships in the image only if its terms allow; otherwise it is fetched at first boot. | AIC8800 terms **not yet verified**. | Decided |
| D51 | Themes | Three built-in variants from one palette: Standard (dark), Daylight (light, high contrast, for direct sun) and Night (red). Themes are packaged as theme packs: a folder or archive with a manifest, a colour definition, and optional wallpaper, icons and window frames. Users can install, export and share packs from Configuration; the owner will add more later. Packs contain data only, never programs or scripts. | Owner's decision. Data-only packs can be shared without becoming a way to run untrusted code. | Decided |
| D52 | Repository | `TALARIA` under the `wyattrossell` GitHub account (https://github.com/wyattrossell/TALARIA), **public**. It holds both the hardware documents and the OS. | Owner's decision when pushing, replacing the earlier `helios-os` private plan. A public repository gets free ARM64 CI machines and needs no token for the update checker. | Decided |
| D53 | Testing | Every change builds the image in a container, boots it in an ARM64 virtual machine, and checks that the desktop starts, Hertzmes passes its self-test, and RAM is inside the budgets (D11). Before each release a checklist script runs on the real board and saves a report on display, touch, each radio, audio, GPS, charging and battery readout. No release ships on CI alone. | The virtual machine cannot test hardware. | Decided |
| D54 | Wi-Fi and Bluetooth panels | A "Connections" panel for Wi-Fi and a matching Bluetooth pairing panel, both opened from the quick-toggle tiles. | Proposed in round 8 with no objection. | Decided |
| D55 | Location service | Programs get location from gpsd, only while the GPS toggle is on. | Proposed in round 8 with no objection. | Decided |
| D56 | Thermal | The CPU slows before the chip reaches about 85 °C, with a Signals warning. Real limits are set after measuring in the sealed case. | Proposed in round 8 with no objection. | Decided |
| D57 | Hardware agreement | Before OS construction starts, the hardware plan is checked against these decisions in a separate hardware review, and both sides are brought into agreement. | Owner's instruction, round 8. | Decided |
| D58 | Lid | Supersedes D24. A Hall-effect lid switch is now in the hardware (header pin 26). Closing the lid turns the screen and touch off; the computer keeps running. | Hardware map, revision 7. | Decided |
| D59 | Power bus layout | Amends D9. Multiplexer channel 0: internal pack charger and gauge. Channel 1: swap tray charger, which stays on the power board. Channel 2: swap tray gauge, on the sled. `TRAY_PRESENT_N` (header pin 27) tells the kernel's smart-battery driver whether the tray gauge is there. | Hardware map, revision 7. | Decided |
| D60 | Wi-Fi and Bluetooth power | Each toggle blocks its own radio. The module's supply (`WIFI_PWR_EN`) is cut only when both are off, because they share one module. | Hardware map: one supply switch for the module; its GPIO number is still to be confirmed by Radxa. | Decided |
| D61 | Lighting | Keyboard backlight and the two red status lights are driven by a PCA9633 dimmer and appear to the OS as ordinary LEDs. Night mode dims the status lights. Keyboard backlight control still depends on CNKHTECH allowing a separate LED supply (R10). | Hardware map, revision 7. | Decided |
| D62 | Charger watchdog policy | While the OS runs, the charger watchdog stays on and `helios-energy` feeds it, so a hung system falls back to the safe 1 A defaults. On a clean shutdown the OS writes the selected charge profile and turns the watchdog off, so the packs charge at the chosen rate with the computer off. | Without this, charging with the computer off would always be limited to 1 A per pack. The 11.8 V hardware inhibit protects the source in either case. | Decided |
| D63 | Charge profile selection | Vehicle dock or desk dock detected: Full. No dock: the profile the user last chose, shown on the Energy tile. | The dock ID contacts are the only hardware hint; wall, vehicle cable and solar cannot be told apart on the deck's own input. | Decided |
| D64 | Default artwork | `assets/backgrounds/helios-os-default.png` (rising sun with rays over a horizon, above the HELIOS OS wordmark, white on black, 1066x724) is the default desktop background, the idle-screen artwork and the standard artwork wherever the full emblem is needed. Shown centred on black and scaled to fit, never stretched or cropped. Whether it replaces the SOLAR SIGNAL logo of D47 is an open question. | Owner supplied the artwork on 2026-12-27. | Decided |

## Hardware review

`HARDWARE_MAP.md` (build sheet revision 7) was checked against these decisions on 2026-12-24. The pin, I2C, USB and power maps support every version 1 feature. Assignments are proposals on paper; nothing is built or tested.

### Kernel support for the chosen parts

From memory of the kernel source; each is to be confirmed against the pinned kernel in milestone 5.

| Part | Linux driver | Note |
|---|---|---|
| TCA9548A multiplexer | `i2c-mux-pca954x` | Supports a reset line and idle-disconnect, both used here. |
| TCA9535 I/O expander | `gpio-pca953x` | Interrupt-capable. |
| PCA9633 dimmer | `leds-pca963x` | |
| BQ40Z50-R2 gauge | `sbs-battery` | Has a battery-detect GPIO option that fits `TRAY_PRESENT_N`. |
| BQ25798 charger | none (F9) | Driven by `helios-energy` over I2C. |
| ILI2130 touch controller | `ilitek_ts_i2c` | Winstar says "or equivalent": confirm the chip. |
| GPS pulse per second | `pps-gpio` | |
| Hall lid switch | `gpio-keys` | |
| DS3231 clock (optional) | `rtc-ds1307` | |
| On-board clock RS4C411 | **unknown** | No driver found yet. Keep the DS3231 option until this is settled in milestone 1. |

### Problems found

| # | Problem | Proposed fix |
|---|---|---|
| X1 | **I2C address clash on bus A.** The PCA9633 dimmer answers by default to an "all call" address, 0x70, as well as its own 0x62. The multiplexer is also at 0x70, so every channel-select write would also be taken by the dimmer as a command. From memory of the NXP datasheet: confirm there. | Strap the multiplexer to 0x73. Avoid 0x71, 0x72 and 0x74, which are the dimmer's optional group addresses. |
| X2 | RTL-SDR Blog V4 uses a different tuner from the V3 and needs newer driver software. Whether Debian 13's `rtl-sdr` package supports it is **not yet verified**. | Choose the V3, or wait for verification before buying a V4. |

### Still open on the hardware side

These do not block the milestones that need no hardware.

- Radxa: GPIO numbers and levels on the display connector, `WIFI_PWR_EN` GPIO, power-off behaviour (whether `PWR_KILL` is needed), display-connector lane order.
- Winstar: driver chip and start-up sequence, touch controller chip and address.
- CNKHTECH: backlight supply, key layout, USB IDs.
- Bench: GPS baud rate and backup pin, 3.3 V header current limit, on-board hub port order.
- The full list is kept in `docs/hardware/OPEN_ITEMS.md`.

## Approval

The owner approved `docs/SPEC.md` and `ROADMAP.md` on 2026-12-24 and authorised milestone 0.
