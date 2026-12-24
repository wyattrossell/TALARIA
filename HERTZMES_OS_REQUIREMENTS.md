# What an operating system must provide to run Hertzmes

This file is for whoever (person or AI) is building an operating system image that has to
run Hertzmes. It lists what the program needs from the system underneath it. It was
written from the Hertzmes source at version 0.2.0 (December 2026).

Hertzmes is a touch-first ham radio station program: rig control, digital modes (FT8, FT4,
JS8, WSPR, PSK31, RTTY, CW, SSTV, ALE), APRS and packet, Winlink-style mail, satellite
tracking, rotator control, SDR reception, maps and logging. It is a desktop GUI program
written in Python with Qt (PySide6, QtWidgets). Source: https://github.com/wyattrossell/Hertzmes
(GPLv3).

**How sure each statement is.** Hertzmes was developed and tested on Windows 11 (x86-64).
On Linux it has only been run inside an x86-64 Ubuntu 24.04 container, with no radio, sound
card or rotator attached. It has never been run on ARM Linux. Statements below marked
**[tested]** were seen working; **[source]** means read from the code; **[expected]** means
it should follow but nobody has tried it. Treat everything on ARM as [expected] until tried.

## 1. Hard requirements

| Need | Detail |
|---|---|
| CPU | 64-bit ARM (aarch64 / ARMv8). 32-bit ARM will not work: PySide6 publishes no 32-bit ARM wheels. |
| C library | glibc. Not musl (Alpine-style): PySide6 publishes no musl wheels. The exact minimum glibc for the aarch64 PySide6 wheel must be checked on PyPI when the image is built; assume a recent one (2.28 or newer, possibly newer still). |
| Python | CPython 3.11 or newer; 3.12 is what the installers ship and what is tested. With `venv` and `pip`. |
| Display | A graphical session: X11 (tested path) or Wayland. No GPU acceleration is needed; the program draws with QtWidgets' software painter. |
| Screen | Designed for 853 x 533 logical pixels as the smallest case (a 7-inch 1280 x 800 touch screen at 150 % scaling). Anything larger works. |
| Memory | Plan for 1 GB free for the program; 2 GB of system RAM is a sensible floor, 4 GB comfortable. (Not measured precisely: about 31 MB of map data and several DSP threads are held in memory.) |
| Storage | About 600 MB for Python, packages and the program; more for optional map downloads (section 7). |
| Clock | Correct to within about 1 second. FT8, FT4, JS8 and WSPR fail without it. Provide NTP (chrony or systemd-timesyncd) and, for field use without internet, a real-time clock or a GPS time source. |

## 2. Python packages

From `requirements.txt`:

```
PySide6-Essentials>=6.6
pyserial>=3.5
cryptography>=42
numpy>=1.26
sgp4>=2.23
sounddevice>=0.4.6
esptool>=5.0
pytest>=8          # tests only, not needed to run
```

All of these publish aarch64 Linux wheels or are pure Python **[expected]**; confirm with
`pip download --only-binary=:all: --platform manylinux_2_28_aarch64 ...` before relying on it.
Only `PySide6-Essentials` is needed, not the full PySide6 (no web view, no QtMultimedia).
If a wheel is missing for the image's glibc, building PySide6 from source is a very large
job: choose the base system so the wheel fits.

## 3. System libraries

Not provided by the Python packages. This is the list that a bare Ubuntu 24.04 needed
before the program would start **[tested on x86-64]**; the aarch64 names are the same.

```
libportaudio2            sound (the sounddevice package loads it at run time)
libegl1 libgl1           Qt links against them even though no 3D is used
libxkbcommon-x11-0 libxcb-cursor0 libxcb-icccm4 libxcb-keysyms1 libxcb-shape0
                         Qt's X11 platform plugin
libfontconfig1           fonts
libdbus-1-3 libglib2.0-0 libgssapi-krb5-2
                         loaded by Qt
```

Also provide at least one ordinary sans-serif font and one monospace font. For Wayland
instead of X11, Qt's `wayland` platform plugin and `libwayland-client` are needed; only
X11 has been tried.

## 4. Sound

Sound is the heart of the digital modes: the program reads and writes the radio's USB
sound card as raw samples.

- It uses PortAudio through `sounddevice`, with PortAudio's default host API **[source]**.
  On Linux that is ALSA. PipeWire or PulseAudio in front of ALSA should work if their ALSA
  bridge is installed, but **nothing may process the radio's audio**: no echo cancelling,
  noise suppression, automatic gain or "communication" profiles on those devices. On
  Windows exactly this (the system's own noise suppression) silently destroyed the
  received signal until it was bypassed. The simplest safe setup is plain ALSA, or a
  PipeWire setup with no filters on USB audio devices.
- Rates used: 48,000 Hz to and from the device (the program resamples to 12,000 Hz itself).
  Devices must open at 48 kHz, 16-bit or float, mono or stereo.
- Devices are chosen **by name** in the program and the names are stored. Device names
  must therefore be stable across restarts and re-plugging. USB radio interfaces often all
  call themselves "USB Audio Device"; udev rules that give each a fixed, distinct name are
  worth having.
- **The radio's sound card must never be the system's default output or input.** Any
  system sound sent to it goes on the air, and some interfaces key the transmitter from
  sound alone. Hertzmes guards against this on Windows only; on Linux that guard is absent
  **[source]**, so the OS must do it: pin the default sink and source to the computer's own
  speaker and microphone and never let a newly plugged USB audio device become the default.
- A second, ordinary sound device (speaker and microphone of the computer) is used for
  voice pass-through, alert sounds and Morse side tone. It is optional.
- Latency: a transmission must start within a few hundred milliseconds of being asked for.
  Ordinary ALSA buffering is fine; a real-time kernel is not needed.

## 5. Serial ports, USB and Bluetooth

- Radios (CAT control and PTT keying by RTS / DTR), rotators and GPS receivers are reached
  through `pyserial` as `/dev/ttyUSB*`, `/dev/ttyACM*` and `/dev/rfcomm*`.
- **The user running Hertzmes must be able to open those devices** without root: put the
  user in `dialout` (or the image's equivalent) or install udev rules.
- Kernel drivers needed for the hardware this project has used:
  `cp210x` (Silicon Labs CP2102N, CP2105: Digirig interfaces),
  `ch341` (WCH CH340: ESP32 rotator controller; the CH342 in a Xiegu X6100 uses `cdc_acm`
  or WCH's own driver), `cdc_acm` (QRP Labs QMX and other radios with native USB),
  `ftdi_sio` (common CAT cables), `snd-usb-audio` (every radio sound interface).
- **Opening a serial port must not pulse RTS or DTR.** Those lines key transmitters. Do
  not run ModemManager, brltty or any other service that opens and probes new serial ports:
  they have keyed radios and they hold ports the program then cannot open.
- Stable port names matter as much as stable sound names: a preset stores the port. udev
  symlinks by USB serial number or by port path (`/dev/serial/by-id/...` is enough if the
  image ships the usual udev rules) keep presets working.
- The OpenRotator controller is also used over Bluetooth Classic serial (SPP). That needs
  BlueZ and an RFCOMM binding that appears as a `/dev/rfcomm*` device. Over WiFi the same
  controller is reached by TCP (ports 4533 and 4534) and announces itself by mDNS as
  `rotator-xxxx.local`, so mDNS name resolution (avahi with nss-mdns, or
  systemd-resolved) is useful.

## 6. Things that exist on Windows only today

The OS builder should know these are missing on Linux, because some of them shift work
onto the operating system. All are **[source]**.

| Feature | On Linux today | What it means for the OS |
|---|---|---|
| Stored passwords and keys (`secrets.json`) | Only obscured, not encrypted (Windows uses DPAPI) | Protect the data folder with file permissions (`0700`) and, ideally, an encrypted home or disk. |
| Keeping the system default sound off the radio | Absent | Do it in the OS (section 4). |
| Digirig Lite keying (C-Media CM108 GPIO pin over USB HID) | Absent: PTT method "Digirig Lite pin" finds no device | To support it later the user will need read-write access to the interface's `/dev/hidraw*` node (a udev rule for USB ID `0d8c:0012`). Serial RTS keying, CAT keying and VOX all work without it. |
| Spoken announcements (fox hunt page) | Absent (uses Windows SAPI) | Nothing needed. Ship `espeak-ng` if a port of this is planned. |
| Tuning knob / shortcut keypad support | Absent | Nothing needed. |
| Installing an update from inside the program | The package is downloaded and the user runs its installer | See section 9: on ARM the built-in updater must be switched off. |
| Raw (unprocessed) audio stream request | Windows-specific; plain stream on Linux | Covered by section 4. |

None of these stops the program starting or the main features working.

## 7. Files and folders

- **Program files** can live anywhere and be read-only. The Linux installer puts them in
  `~/.local/share/hertzmes`. Inside: the `hertzmes` package (about 44 MB, of which 31 MB is
  map data), `Standard_Forms` (Winlink form templates, 13 MB) and `firmware` (rotator
  controller images).
- **User data** needs a writable, persistent folder. By default on Linux that is
  `~/Hertzmes` **[source]** (the program uses `%APPDATA%` if set, otherwise the home
  folder). Set the environment variable `HERTZMES_HOME` to put it somewhere else, for
  example on a data partition that survives a system update. It holds the log database
  (SQLite), settings, radio presets, keys, mail, contacts and downloads. A read-only root
  file system is fine as long as this folder is writable.
- Pictures and exports go to `~/Documents/Hertzmes` by default.
- The SQLite log and JSON files are written often. On SD-card or eMMC storage, avoid
  mounting the data folder with options that delay or drop writes; the files are small.
- Optional downloads the operator can start, stored in the data folder: street data per
  county (about 150 KB each), terrain squares (about 1.4 MB each; a 400 km radius is about
  70 squares fetched as 680 MB), a signal-identification database, satellite elements.

## 8. Network

Everything works with no network at all; the program is meant for field use. When a
network is present it makes outgoing connections only when a feature is switched on:

- HTTPS (443) to various hosts: satellite elements, solar numbers, logbook services,
  callsign lookup, the update check (GitHub), map and terrain downloads.
- Outgoing TCP to: Winlink servers (8772 / 8773), DX cluster nodes (commonly 23 or 7300),
  APRS-IS (14580), a mail account's SMTP and IMAP ports, `rtl_tcp` (1234), `rigctld`
  (4532), the rotator (4533, 4534).
- It can **listen** on TCP 8772 (mail gateway) and 8774 (direct mail), on localhost only
  by default and on the LAN if the operator chooses; and on UDP 2237 for WSJT-X reports.
  A local web server on a random 127.0.0.1 port serves form pages to the system's web
  browser.
- So a firewall should allow outgoing connections, loopback, and (optionally) incoming
  8772 and 8774 from the LAN.
- **A web browser** must be installed and reachable through the system's default-browser
  mechanism (`xdg-open`): Winlink standard forms are filled in in the browser. Without one,
  only that feature is lost.

## 9. Installing and starting it on this OS

There is **no ready-made ARM Linux package**. The published installers are Windows x64,
Linux x86-64 and macOS (both kinds). On ARM Linux install from source:

```sh
git clone https://github.com/wyattrossell/Hertzmes.git /opt/hertzmes
python3 -m venv /opt/hertzmes/.venv
/opt/hertzmes/.venv/bin/pip install -r /opt/hertzmes/requirements.txt
cd /opt/hertzmes && .venv/bin/python -m hertzmes
```

- Start it from the project folder (or with that folder on `PYTHONPATH`) so that
  `Standard_Forms` and `firmware` beside the package are found.
- A desktop entry is in `packaging/hertzmes.desktop`; the icon is
  `hertzmes/art/icon.png`.
- Quick health check with no radio attached, usable in an image build or CI. It builds
  every page off screen and prints `SELFTEST OK`:
  the installers ship a start script `hertzmes_start.pyw --selftest` for this; from source,
  `QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest tests -q` runs the full test suite
  (about 1,700 tests, five to six minutes on a laptop; expect longer on a small ARM board,
  and a few timing-sensitive tests may fail under load).
- **Switch the built-in update check off on ARM**, or handle updates in the OS. The
  program asks GitHub for the newest release at each start and offers to download it, but
  for any Linux it picks the file ending `linux-x86_64.tar.gz` **[source:
  `hertzmes/updates.py`, `kind()`]**, which is the wrong architecture here. A copy run from
  source (no `hertzmes_start.pyw` beside the package) is only told that a newer version
  exists and is not offered the download, so a source install is safe as it stands. To
  silence the notice too, set `"update_check": false` in `settings.json` in the data
  folder. Updating is then `git pull` plus `pip install -r requirements.txt`.
- Touch screens: the program has its own on-screen keyboard (it can be switched off), so
  the OS does not need to supply one for it. Touch input reaches Qt as ordinary pointer
  events; a compositor or X server that delivers touch as mouse events is enough.
- Run it as an ordinary user, never as root.

## 10. Optional helper programs

Each is looked for on `PATH` and only used if the matching feature is used. None is needed
to start.

| Program | Package (Debian names) | Used for |
|---|---|---|
| `hackrf_transfer`, `hackrf_sweep`, `hackrf_info` | `hackrf` | HackRF receiver: waterfall, scanning, decoders. Needs USB access for the user (the package's udev rules, group `plugdev`). |
| `rtl_tcp` | `rtl-sdr` | RTL-SDR receiver. The program connects to a running `rtl_tcp`; it does not start it. Blacklist the kernel's `dvb_usb_rtl28xxu` driver so the stick is free. |
| `rigctld` | `libhamlib-utils` | About 200 radio models that Hertzmes drives through Hamlib rather than its own drivers. |
| `tqsl` | `trustedqsl` | Uploading contacts to ARRL's Logbook of The World. |
| ARDOP modem (`ardopcf` or similar) | from source | Winlink and direct mail over HF. Talks to Hertzmes over local TCP. |
| VARA | none: Windows only (runs under Wine on x86; not practical on ARM) | The same, with the VARA modem. Do not plan on it for ARM. |
| a GPS receiver on a serial port | none; Hertzmes reads NMEA itself | Position and time. It opens the port directly, so `gpsd` must **not** hold the same port. |
| a web browser | any | Winlink standard forms (section 8). |

## 11. Short checklist for the image

1. aarch64, glibc, Python 3.12 with venv and pip; PySide6-Essentials wheel installs.
2. The libraries in section 3; an X11 (or Wayland) session; fonts.
3. PortAudio with ALSA; no audio processing on USB sound devices; radio sound card never
   the default device; stable sound device names.
4. User in `dialout`; drivers `cp210x`, `ch341`, `cdc_acm`, `ftdi_sio`, `snd-usb-audio`;
   no ModemManager or brltty; stable serial names.
5. NTP, and a real-time clock or GPS time for offline use.
6. A writable, persistent data folder (`HERTZMES_HOME`), permissions `0700`.
7. Outgoing network allowed; nothing required.
8. Install from source; update check off or left as notice-only.
9. Optional: BlueZ with RFCOMM, mDNS, `hackrf`, `rtl-sdr`, `libhamlib-utils`, a browser.
