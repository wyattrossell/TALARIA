Review the TALARIA-8 MK1 hardware plan against the operating system decisions below, and bring the build sheet into agreement with them.

## Background

The TALARIA-8 MK1 is a handheld clamshell field computer for amateur radio work, built around a Radxa Dragon Q6A (Qualcomm QCS6490, 8 GB RAM, NVMe). Its build sheet is at revision 4, dated 24 December 2026; I will attach it or you already have it. The operating system, HELIOS OS, has just been designed in a separate session. It is Debian 13 on a mainline Linux kernel that we build ourselves, with every piece of hardware described in a device tree. That means the OS team needs exact answers about which chip sits on which pin, bus and address. Anything the OS cannot reach through a pin or a bus, it cannot control.

No parts have been bought yet, so this is the cheapest moment to change the hardware. Nothing gets built on the OS side until hardware and software agree.

## What I need from you

1. Go through every requirement in the list below and mark it **met**, **needs a hardware change**, or **unknown**, with your reason.
2. Check facts against current datasheets and vendor documentation. Do not rely on memory. Cite the document for each fact, and say plainly when you could not verify something. The Q6A's pin functions, voltage levels and connector pinouts matter most.
3. Where a change is needed, propose the specific part or circuit, and say what it costs in board space, power and money.
4. Produce an updated build sheet (revision 5) with the changes.
5. Produce a file called `HARDWARE_MAP.md` for the OS team containing:
   - a pin map: every Q6A pin in use, its signal, direction, voltage level and active state;
   - an I2C map: every bus, every device, its address and its interrupt pin;
   - a USB map: every port and hub port, and what is attached to it;
   - a power map: every rail, what feeds it and what can switch it off.
6. List the questions that must go to vendors (Winstar, CNKHTECH, Radxa), worded so I can send them as written.
7. If a software decision is unreasonable for the hardware, say so and propose the alternative. The software side can still change.

## Software decisions that the hardware must support

### Processor board

- The Wi-Fi and Bluetooth module on the Q6A is a Quectel FCU760K (AIC8800D80 chip), not a Qualcomm part. Confirm its antenna connectors and plan the antennas, given that carbon-fibre nylon weakens radio signals.
- The Wi-Fi and Bluetooth toggles block the radio and unload the driver. Find out whether the module has an enable or power pin the OS can drive, so "off" means unpowered.
- The board boots through Radxa's UEFI firmware. Recovering a bad firmware flash needs the board's emergency download mode: keep whatever button and USB port that uses reachable without destroying the case.
- Keep the debug serial port reachable on an internal header. It must be a different serial port from the one the GPS uses.
- The clock must stay correct to within one second with no network and no GPS fix. Confirm how the Q6A keeps time when off, and add a backup cell if it needs one.
- Storage: the layout is two 16 GB system slots plus a data partition, and optionally a swap area as large as RAM for hibernation. Choose a drive of 128 GB or more.
- Count the USB ports. The keyboard, the internal hub (LoRa and SDR), the dock contacts, the external USB-A socket and possibly a USB audio board all need one. State which Q6A port each uses, and whether the dock and the external socket share a port.

### Display: Winstar WF80GSYAUMNG0

The OS will drive this panel with the mainline Linux ILI9881C driver plus a start-up table for this panel. The datasheet says "ILI9881C or equivalent" and I could not read its details.

- Get the exact driver chip and the start-up (initialisation) sequence from Winstar for the production lot being bought. Without the sequence the panel will show a backlight and no picture.
- Identify the touch controller chip, its I2C address and its voltage level. It needs an interrupt line and a reset line, each on a Q6A GPIO.
- Confirm the Q6A's display connector carries four MIPI DSI lanes, and design the adapter between it and the panel's flex cable: pinout, lane order, supply rails and the panel reset line on a GPIO.
- The backlight needs an LED driver sized for 900 nits, with brightness on a PWM-capable Q6A pin and an enable line. The OS dims the screen for night mode and power saving through that pin, so it must dim smoothly down to a very low level without flicker.
- State the panel's mounting orientation. The OS rotates the picture and the touch coordinates to landscape.

### GPS: u-blox MAX-M10S

- State which Q6A serial port it uses and confirm the voltage levels match.
- Wire the pulse-per-second output to a GPIO. The OS uses it to set the clock precisely.
- The GPS toggle must cut power. Add a load switch (a small power-switching chip, not a physical switch) driven by a GPIO.
- Keep the module's backup supply powered while the main supply is switched off, so it gets a fix quickly when switched back on.

### LoRa module and SDR

- The LoRa and SDR toggles must cut power completely. The build sheet plans to do this through the USB hub's port power. Many hubs advertise per-port switching and leave the port live. Either name a hub chip whose per-port power switching is confirmed to work under Linux (with the `uhubctl` tool) and include the power switches it needs, or give each device its own GPIO-driven load switch. I recommend the load switches.
- The OS re-flashes the RAK4631 by asking its running firmware to enter the bootloader over USB. If the firmware is corrupt, that request fails. Route the module's reset line to a GPIO so the OS can force the bootloader, or state how the module will be recovered without opening the case.
- The LoRa module must be unpowered whenever the computer is off. Show how the design guarantees that.
- The SDR will be used with the standard RTL-SDR software. Confirm the chosen board is a true RTL2832U design.

### Batteries, charging and power path

The agreed design: each pack carries a TI BQ40Z50-R2 gauge and protector, and has a TI BQ25798 charger. The charger address is fixed at 0x6B, so each pack's charger and gauge sit together on their own branch of a TCA9548A-class I2C multiplexer on the power board. Linux reads the gauges with its standard smart-battery driver. A small OS service sets the chargers directly over I2C, because Linux has no BQ25798 driver.

- State which Q6A I2C bus the multiplexer is on, its address, the voltage level and where the pull-up resistors are. Confirm the Q6A can run that bus at the slow speed SMBus needs.
- The swap tray is removed while the computer runs. The I2C branch to the tray must tolerate hot-plugging: ground makes contact first, and a half-connected tray cannot lock the bus. Add a tray-present signal on a GPIO so the OS knows at once that the tray is in or out.
- Each BQ40Z50-R2 must be programmed for the chosen cells before it reports correct values. Plan for the TI programming adapter and the configuration of each pack, including spare sleds.
- The BQ25798 has a watchdog. If the OS stops talking to it, it returns to its default settings. Those defaults, set by resistors, must be safe for a 3-series pack and gentle enough for a solar source, because they apply whenever the OS is not running: computer off, booting or crashed. State the default charge voltage, charge current and input limits.
- Charging must work with the computer off. Confirm it does.
- Route each charger's interrupt line to a GPIO, so the OS learns about plug, unplug and fault events without polling.
- The OS offers charge profiles: full rate for wall and vehicle, low rate for solar. It cannot tell these sources apart on a single 12 V input. Either the user picks the profile, or the hardware gives a hint. Give the dock an identification contact so the OS knows it is docked.
- The rule that charging stops when the source falls to about 11.8 V should be enforced in hardware or in the charger's own input-voltage limit, not only by the OS.
- Route the LTC4417's status outputs to GPIOs so the OS can show which source is powering the computer.
- The OS must shut down cleanly before the power path cuts off at 9.3 V per pack. Check that the gauge's low-battery warning arrives early enough at full load.
- Describe the power button: what it is wired to, how the computer turns on, and whether applying 12 V turns it on by itself.
- Check the charger and regulator switching frequencies against the QMX receiver's bands, as the build sheet already plans.

### Audio

- Confirm whether the Q6A's audio jack has a microphone input. The whole audio design depends on this.
- Give the speaker amplifier an enable line on a GPIO, so the OS can silence it to save power and avoid pops.
- If a USB audio board is added, it must be told apart from a radio's USB sound card. The radio's sound card must never become the system's default sound device, because system sounds would be transmitted. Choose a board with a distinct USB identity and a fixed internal port.

### Keyboard: CNKHTECH KH-SK59-197

- The OS has a keyboard backlight tile. Ask CNKHTECH whether the backlight can be set from the computer over USB. If not, ask whether the backlight LEDs can be powered separately, then drive them from a PWM pin through a transistor. Otherwise the OS cannot control it.
- Get the key layout. The OS needs to know whether Escape, Tab, the arrow keys, function keys and a Super (Windows) key exist. Missing keys are supplied by an on-screen keyboard layer.

### Lid, lighting and case

- There is no lid sensor. A magnet and a Hall-effect switch on a GPIO would let the OS turn the screen off when the lid closes. Recommended, not required.
- The dim red status lights should be driven from a GPIO or PWM pin so night mode can dim them or switch them off.
- The OS slows the processor before the chip reaches about 85 °C. Estimate the temperature inside the sealed case in direct sun at 10 W, and say whether the low-profile heatsink needs a thermal path to the shell.
- USB 3 ports and cables radiate noise around 2.4 GHz and can deafen GPS and LoRa receivers. Keep those antennas and feed lines away from the USB 3 ports and the NVMe drive.

## What a good answer looks like

A table with one row per requirement above and its status; revision 5 of the build sheet; `HARDWARE_MAP.md`; and the vendor questions. Flag anything where the Q6A has run out of suitable pins, since that would force a GPIO expander chip, which the OS can support if it is told the part number.
