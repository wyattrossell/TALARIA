# HELIOS OS roadmap

Draft for approval, 2026-12-24. Milestones are small and each ends with something that can be checked. Nothing here starts until the spec is approved and the hardware review agrees with it (D57 in [docs/DECISIONS.md](docs/DECISIONS.md)).

**Needs** shows what a milestone depends on: *nothing* (can run today in CI and virtual machines), *Q6A* (the board and bench screen from stage 1 of the build sheet), or *power board* and other stage 2 hardware.

Every milestone from 3 onward reports measured idle and headless RAM against the budgets.

## Before construction

| # | Milestone | Done when | Needs |
|---|---|---|---|
| H | Hardware review | The hardware session has answered [docs/HARDWARE_REVIEW_PROMPT.md](docs/HARDWARE_REVIEW_PROMPT.md); `docs/hardware/HARDWARE_MAP.md` exists; the spec is updated to match; the owner approves both | Owner |

## Version 1

| # | Milestone | Done when | Needs |
|---|---|---|---|
| 0 | Repository and CI skeleton | Private `helios-os` repository exists with README, licence, folder layout and a CI job that builds the build container. ARM64 CI cost for a private repository is known. | nothing |
| 1 | Stock image and hardware inventory | The Q6A boots a stock Armbian Debian 13 image. An inventory report is saved: kernel version, loaded drivers, device tree, every bus and device, what works and what does not for display, touch, GPU, Wi-Fi, Bluetooth, audio, USB, NVMe, GPIO, I2C, serial; whether USB boot, suspend, hibernate and display colour adjustment work. | Q6A |
| 2 | Hertzmes on ARM64 Debian 13 | The Hertzmes test suite and self-test pass in an arm64 Debian 13 container in CI, on Python 3.13 or a pinned 3.12, under XWayland and under native Wayland. Failures are reported to the Hertzmes repository. | nothing |
| 3 | Generic ARM64 image | A reproducible image built in the container boots to a login prompt in a virtual machine. Headless RAM is measured. Two builds from the same inputs give the same checksum. | nothing |
| 4 | Desktop in the virtual machine | The image boots to labwc with the LXQt panel, menu, file manager, settings, foot and the on-screen keyboard at 150 % scaling. Idle RAM is measured. | nothing |
| 5 | Our kernel on the Q6A | A kernel built by this project, with the AIC8800 driver included, boots the Q6A through UEFI and systemd-boot. Wi-Fi, Bluetooth, GPU and the bench screen work, or each gap is recorded with its fallback. | Q6A |
| 6 | HELIOS image on the Q6A | The milestone 4 desktop runs on the Q6A in landscape with touch. Partition layout and data encryption with the on-screen passphrase prompt work. | Q6A |
| 7 | Audio and Hertzmes on the board | Speaker and microphone work. Sound and serial naming rules are in place. Hertzmes is installed from our package and makes a contact through the QMX. System sounds cannot reach the radio's sound card. | Q6A, QMX |
| 8 | GPS and time | gpsd holds the port, chrony follows it (with PPS if wired), Hertzmes receives position, and the clock stays within one second offline. | Q6A, GPS |
| 9 | Radio services and quick toggles | `helios-radio` and `helios-toggles` switch Wi-Fi, Bluetooth, GPS, LoRa and SDR, show true state, and tiles can be rearranged. Developed first against a simulated board in the virtual machine. | nothing, then stage 2 |
| 10 | Identity and themes | Logo set, boot splash, three themes, HELIOS terminology and theme pack install and export. | nothing |
| 11 | Night mode and power profiles | Night toggle, schedule, brightness control and the three power profiles. | Q6A |
| 12 | Energy | Gauges read through the multiplexer, tray removal handled, charger control and charge profiles, source display, low-battery shutdown, idle timers. Developed first against simulated chips. | power board |
| 13 | LoRa firmware switcher | Switch between Meshtastic and MeshCore with backup, confirmation and client install, driven by definition files. | LoRa module |
| 14 | Remote Connections | Keys, saved connections, terminal sessions, two-pane transfer and the SSH server switch. | nothing |
| 15 | First-boot wizard and installer | The USB image installs to the internal drive after confirmation, and the wizard completes every step, including browser choice with no network. | Q6A |
| 16 | Updates and firewall | Update checker, automatic security updates under the power rule, firewall and its Hertzmes switch. | nothing |
| 17 | Final screen | The Winstar panel shows a picture, dims smoothly and reports touch, with its own start-up table and device tree. | Winstar panel, adapter |
| 18 | Hardware test and release 1.0 | `helios-hwtest` passes on the assembled computer, the report and all source are published with the image, and RAM and power draw are measured and recorded. | assembled unit |

## After version 1

| Version | Content |
|---|---|
| 1.x | Hertzmes gpsd mode adopted and `/dev/ttyGPS` removed; sleep and hibernate if they pass testing; additional themes; additional LoRa firmware definitions |
| 2 | A/B image updates with automatic rollback; x86 ham radio programs through box64 and Wine, against a written test list; public release channel |
| 3 | Other ARM boards and the lite tier for 1 to 2 GB RAM; other languages; screen reader |

## Order of work without hardware

Milestones 0, 2, 3, 4, 10, 14 and 16, and the simulated halves of 9 and 12, need no hardware and can proceed as soon as construction is approved. Milestone 1 starts the day the Q6A arrives.
