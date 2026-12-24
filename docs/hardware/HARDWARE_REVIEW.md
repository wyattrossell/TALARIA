# TALARIA-8 MK I: hardware review against the HELIOS OS decisions

Date: 24 December 2026. Answers the HELIOS OS hardware brief.

**Revision numbering.** The brief asks for build sheet "revision 5". The sheet was already at revision 6 when the brief arrived, so the sheet that goes with this review is **revision 7**.

**How to read the status column**

- **Met**: the current plan already satisfies it, and a vendor document supports that.
- **Change**: the plan needs a part or circuit added or altered. The change is in section 2 and in build sheet revision 7.
- **Unknown**: could not be settled from documents. Each one has a bench test or a vendor question in section 5.

Every fact carries a source tag from section 6. Anything tagged `[memory]` was not re-read in a datasheet during this review and must be checked before the board is laid out.

---

## 1. Requirement table

### Processor board

| # | Requirement | Status | Finding |
|---|---|---|---|
| P1 | Wi-Fi/BT module identity | Met | Module U21 is a Quectel FCU760K `[SCH]`; resellers and a third-party port give the chip as AIC8800D80 `[RESELLER]` `[NERVES]`. It connects by **USB**, not PCIe or SDIO `[SCH]`. Mainline has no in-tree driver as far as the third-party port shows; it uses Radxa's out-of-tree `aic8800` package `[NERVES]`. |
| P2 | Antenna connectors and antenna plan | Change | Two RF connectors, J9 and J4 `[SCH]` `[BRIEF]`. Connector series (U.FL or MHF4) not stated in any document read: vendor question R1. Carbon-fibre nylon will attenuate, so antennas go under the TPU corner bumpers with the shell cut away behind them (section 2, C12). |
| P3 | Wi-Fi/BT enable pin so "off" means unpowered | Met | Net `WIFI_PWR_EN` drives MOSFET Q20, which switches the module's supply `[SCH]`. So a true power cut exists on the board. The SoC GPIO number behind that net was not readable: question R2, or read it from Radxa's device tree. |
| P4 | UEFI boot: EDL button and its USB port reachable | Change | EDL needs the button held while 12 V is applied, then an A-to-A cable on the **USB 3.1 Type-A** port `[EDL]`. The button sits beside the audio jack `[REVIEW]`. Plan: the USB 3.1 port becomes the deck's external USB-A socket, and a printed plunger under the same TPU cover as the audio jack reaches the button (C9). |
| P5 | Debug serial on an internal header, separate from GPS | Met | Console is UART5 on header pins 8 (TX) and 10 (RX), 115200 8N1, `ttyMSM0` `[PIN]` `[NERVES]`. GPS goes on UART12, pins 23 and 24 `[PIN]`. Do not connect a USB-serial adapter's VCC wire `[REVIEW]`. |
| P6 | Clock within one second with no network or GPS | Change | The board has an RTC, U27 marked RS4C411ZAE, on its own I2C bus with a 2-pin 1.25 mm backup-cell connector `[SCH]` `[DOCS]`. A third-party port reports it at i2c10 address 0x68 with the `rtc-ds1307` driver, untested `[NERVES]`. No accuracy figure was found. An ordinary crystal RTC drifts about 1 to 2 seconds a day `[memory]`, so "within one second" holds for under a day. See section 4 for the proposed wording, and C11 for an optional better clock. |
| P7 | Storage of 128 GB or more | Met | M.2 M-key 2230 NVMe (PCIe Gen3 x2) and a combined eMMC/UFS module connector; UFS modules come in 128, 256 and 512 GB `[BRIEF]`. Sheet now calls for 256 GB. A UFS module is preferred over NVMe if one can be bought (C13). |
| P8 | USB port count and assignment | Change | The board has one USB 3.1 Type-A (host/OTG) and three USB 2.0 Type-A `[DOCS]`. Five devices need four ports, so one small hub is still required. Assignment is in `HARDWARE_MAP.md`. Dock and external socket do **not** share a port. |

### Display

| # | Requirement | Status | Finding |
|---|---|---|---|
| D1 | Driver chip and init sequence for the production lot | Unknown | Datasheet says "ILI9881C or Equivalent" and includes reference init code titled `ILI9881C_HSD_WF80G` `[WIN]`. "Or equivalent" means a later lot could differ: question W1. |
| D2 | Touch controller chip, address, voltage, interrupt and reset | Unknown | "ILI2130 or equivalent", I2C, 3.3 V supply (3.15 to 3.45 V, 70 mA typical), active-low `/RST` and `/INT` on a 10-pin 0.5 mm tail `[WIN]`. The I2C address is not in the datasheet: question W2. The Q6A's display connector already carries touch I2C, `TS_INT_N` and `TS_RESET_N` `[SCH]`, so no header pins are used. Their voltage level is unconfirmed: question R3. |
| D3 | Q6A DSI connector carries four lanes; adapter design | Change | Four data lanes plus clock are routed to J10, a 39-pin 0.3 mm pitch FPC connector `[SCH]` `[DSI]`. J10 also carries 3.3 V (switched by `LCD_VCC_EN`), 1.8 V, panel reset, backlight PWM and LED anode/cathode `[SCH]`. The pin-by-pin order could not be extracted from the schematic text: read page 31 of the PDF by eye, or question R4. Adapter spec is C1. |
| D4 | Backlight driver for 900 nits, PWM pin, enable, flicker-free low dimming | Change | Panel has two LED strings, each 9.0 V typical (8.1 to 10.2 V) at 240 mA typical, about 4.3 W together (my arithmetic) `[WIN]`. The Q6A's on-board LED driver was sized for Radxa's 300-nit screen and its current limit is unknown, so the adapter carries its own driver fed from the 12 V rail, dimmed by the Q6A's `EDP_BLPWM` net (C1). |
| D5 | Mounting orientation | Unknown | Panel is portrait-native 800x1280 and will be mounted landscape with the long edge along the hinge. Whether that is a 90 or 270 degree rotation depends on which short edge the FPC tail leaves from; the datasheet's pin list and drawing disagree with each other `[WIN]`, so this waits for Winstar's drawing (W3) or the part in hand. Display and touch take the same rotation. |

### GPS

| # | Requirement | Status | Finding |
|---|---|---|---|
| G1 | UART and voltage match | Met | SparkFun MAX-M10S breakout is 3.3 V supply and I/O `[SFE]`; the Q6A header is 3.3 V with 3.63 V tolerance `[BRIEF]`. UART12: pin 23 TX, pin 24 RX `[PIN]`. |
| G2 | PPS to a GPIO | Unknown | The product page does not list the broken-out pins `[SFE]`. A PPS pad is expected; confirm on the board or its schematic. Assigned to header pin 7. |
| G3 | GPIO load switch for power | Change | Add a 3.3 V load switch on header pin 16 (C3). Draw is 6 to 25 mA `[SFE]`. |
| G4 | Backup supply stays powered | Change | The breakout's on-board backup cell holds for only about five hours `[SFE]`. For hot starts after a longer power-off, feed the module's backup pin from an always-on source (C3). Whether the breakout exposes that pin is unconfirmed. |

### LoRa and SDR

| # | Requirement | Status | Finding |
|---|---|---|---|
| L1 | Toggles cut power completely | Change | Agree with the brief: use GPIO load switches, one per device (C2). Hub port-power control depends on the hub's strapping and few hubs do it correctly `[UHUB]`. |
| L2 | RAK4631 reset to a GPIO, or a recovery method | Change | Two quick pulses on RESET put the Arduino-bootloader RAK4631 into UF2 mode; RAK documents this being done from a Linux GPIO `[RAK]`. Route RESET to header pin 21 through an open-drain transistor. Buy the **RAK4631**, not the RAK4631-R, whose bootloader lacks double-reset `[RAKF]`. A corrupted bootloader needs an SWD probe `[RAKF]`: leave the SWD pads reachable. |
| L3 | LoRa unpowered when the computer is off | Change | The peripheral 5 V rail is enabled by the Q6A's own 3.3 V rail, and each load-switch enable has a pull-down, so the radio cannot be powered while the board is off (C2). |
| L4 | SDR is a true RTL2832U design | Met | Specify the RTL-SDR Blog V3 or V4: both use the RTL2832U `[RTL]`. The V4 is end-of-life and is being replaced by a V4L `[RTLEOL]`. Draw is 250 to 280 mA `[RTL]`. The V4 needs the RTL-SDR Blog driver or a recent Osmocom build `[RTL]`. |

### Batteries, charging and power path

| # | Requirement | Status | Finding |
|---|---|---|---|
| B1 | Mux bus, address, level, pull-ups, 100 kHz | Change | Proposed: I2C6 on header pins 3 (SDA) and 5 (SCL), 3.3 V `[PIN]`. TCA9548A at 0x70 `[memory]`, range set by three address pins `[TCA]`. It runs from 1.65 to 5.5 V and up to 400 kHz `[TCA]`; the BQ40Z50 SMBus range is 10 to 100 kHz `[BQ40]`, so the device tree sets 100 kHz. Pull-ups on the power board: one pair upstream of the mux, one pair per branch. The header reaches the SoC through level shifters (UM3304, UM3204H) `[SCH]`; whether they already pull the lines up is unknown: question R5. |
| B2 | Hot-plug-tolerant tray branch and tray-present GPIO | Change | TCA9548A supports hot insertion and has a reset input that frees a stuck bus `[TCA]`. The tray gauge gets its own mux channel, the sled connector makes ground first and "present" last, and tray-present goes straight to header pin 27 (C5). |
| B3 | EV2400 programming plan, including spares | Change | See C6. Every pack, spares included, needs the same golden image and its own calibration. |
| B4 | Charger power-on defaults safe for 3S and gentle for solar | Met | The PROG resistor sets cell count and frequency. For 3S the defaults are 12.6 V, 1 A charge, 9 V minimum system voltage `[BQ25]`. Input current limit powers up at 3 A and is capped in hardware by the ILIM_HIZ pin `[BQ25]`. At 1 A per pack the two chargers together take about 2.3 A from 12 V (my arithmetic). When the watchdog expires the charge registers fall back to these defaults `[BQ25]`. |
| B5 | Charging works with the computer off | Met | The charger completes a full cycle from its defaults with no host `[BQ25]`. At the 1 A default the 9-cell tray takes roughly 16 hours (my arithmetic). Section 4 proposes how the OS can leave a faster profile in place. |
| B6 | Charger interrupt lines to GPIOs | Change | INT is open-drain and gives a 256 microsecond low pulse `[BQ25]`. Too short for an I/O expander, so both chargers' INT lines are wire-ORed onto header pin 11, edge-triggered. The OS then reads both chargers. |
| B7 | Charge profile selection and dock identification | Change | Two ID contacts on the dock connector, read through the I/O expander (C7). The OS picks the profile from the dock ID or the user's choice. |
| B8 | 11.8 V rule enforced in hardware | Change | The charger's default input-voltage limit is "open-circuit voltage at plug-in minus 1.4 V" `[BQ25]`. From a 12.6 V battery that is 11.2 V, below the rule, so the charger alone does not enforce it. Add a voltage supervisor that holds both chargers' CE pins high below 11.8 V (C4). CE is active-low `[BQ25]`. |
| B9 | LTC4417 status outputs to GPIOs | Met | VALID1 to VALID3 are open-drain, pull low when that input is valid, and tolerate up to 42 V `[LTC]`. Pulled up to 3.3 V and read through the I/O expander. |
| B10 | Low-battery warning early enough before the 9.3 V cutoff | Met | Set by gauge configuration, not hardware: the BQ40Z50 has a Battery Trip Point interrupt at preset state-of-charge levels `[BQ40]`. Configure 0 percent at 9.6 V so the gauge reaches empty before the path cuts at 9.3 V. Five percent of the internal pack is about 16 minutes at 10 W (my arithmetic). |
| B11 | Power button, and whether applying 12 V starts the computer | Unknown | The board has a power button on the PMIC key input and nets named `AUTO_PWR_ON` and `DC_IN_PON` `[SCH]`, but the documents read do not say whether it starts when 12 V appears: question R6 and a bench test. The deck's button is a sealed switch wired across the board's button. A full power-off circuit is proposed as C8 once R6 is answered. |
| B12 | Switching frequencies against the QMX bands | Change | BQ25798 runs at 750 kHz or 1.5 MHz, set by the PROG resistor `[BQ25]`. At 750 kHz a harmonic lands at 14.25 MHz, inside 20 m. At 1.5 MHz the nearest are 18.0 MHz (68 kHz below 17 m) and 21.0 MHz (the bottom edge of 15 m). Choose **1.5 MHz: 10.5 kilohm for 3S** `[BQ25]`. Oscillator tolerance moves these, so the OS should also offer "pause charging while receiving". The Pololu regulator's frequency was not found: measure it. |

### Audio

| # | Requirement | Status | Finding |
|---|---|---|---|
| A1 | Q6A jack has a microphone input | Met | Radxa's page describes a four-segment jack with microphone input that drives 32 ohm headphones `[DOCS]`. The earlier fallback of a USB audio board is dropped. |
| A2 | Speaker amplifier enable GPIO | Change | No speaker output is brought to a header `[SCH]`. A small mono amplifier takes the headphone signal and is enabled from header pin 22 (C10). |
| A3 | USB audio board identity | Met | Not needed, so the only USB sound cards the OS will ever see are radios. |

### Keyboard

| # | Requirement | Status | Finding |
|---|---|---|---|
| K1 | Backlight control | Unknown | Nothing published. Questions C1 and C2 to CNKHTECH. The power board reserves one dimmer channel and a transistor for it either way. |
| K2 | Key layout | Unknown | Nothing published. Question C3. |

### Lid, lighting and case

| # | Requirement | Status | Finding |
|---|---|---|---|
| X1 | Lid sensor | Change | Add a Hall-effect switch on header pin 26 and a magnet in the lid (C10). |
| X2 | Red status lights on GPIO or PWM | Change | The product brief says the header supports PWM, but its pin table names no PWM function on any pin `[BRIEF]` `[PIN]`. So dimming uses an I2C LED dimmer chip instead (C10). Question R7 asks Radxa which pin, if any, has PWM. |
| X3 | Internal temperature in direct sun at 10 W | Change | Estimate only, not measured: the case has about 0.10 square metres of surface, which sheds 10 W at roughly 10 to 12 C above ambient if the heat were evenly spread. Direct sun adds far more: about 30 W absorbed by the dark upper face. Expect the shell at 60 to 70 C and the inside hotter on a 35 C day, which reaches the OS's 85 C throttle point and exceeds safe cell temperatures. A heat path to the shell is needed (C14). |
| X4 | Antennas and feed lines away from USB 3 and NVMe | Change | Layout rule added to the sheet (C12). Using a UFS module instead of NVMe removes one noise source. |

**Tally:** 12 met, 23 need a change, 7 unknown, out of 42.

---

## 2. Proposed changes

Money figures are single-quantity estimates from memory, not quotes. Space and power figures are estimates.

| ID | Change | Space | Power | Money |
|---|---|---|---|---|
| C1 | **Display adapter board**, in the lid. 39-pin 0.3 mm FPC in from the Q6A; 40-pin and 10-pin 0.5 mm ZIF out to the panel. DSI pairs routed at 100 ohm differential. Panel VCI from the Q6A's switched 3.3 V, IOVCC from its 1.8 V. Touch supply 3.3 V; footprint for an I2C level translator in case the Q6A's touch lines are 1.8 V. Two constant-current LED channels (240 mA each) fed from the 12 V rail, dimmed by `EDP_BLPWM`, with a second control input for analog dimming so brightness can go very low without visible flicker. Driver chip to be chosen; candidates not yet checked against datasheets. | About 30 x 45 mm | Up to 4.3 W at full brightness, already in the 10 W figure | About $15 in parts plus the PCB |
| C2 | **Peripheral 5 V rail and load switches.** A 5 V, 2.5 A buck from the 12 V rail whose enable is tied to the Q6A's 3.3 V pin. Three load switches with pull-downs: LoRa, SDR, spare. LoRa RESET through an open-drain transistor. | About 25 x 25 mm on the power board | Buck idle loss about 0.05 W | About $15 |
| C3 | **GPS power.** 3.3 V load switch for the breakout; always-on feed to the module's backup pin from a micro-power regulator on the internal pack. | 10 x 10 mm | Under 0.1 mW when off | About $3 |
| C4 | **11.8 V supervisor.** A voltage detector with hysteresis (off below 11.8 V, back on near 12.4 V) pulling both chargers' CE pins high. Its state also goes to the I/O expander. | 8 x 8 mm | Microwatts | About $2 |
| C5 | **Tray connector.** Staggered contacts (ground first, present last), 100 ohm series resistors and ESD clamps on the tray's SMBus lines, own mux channel, mux reset on header pin 15. | Part of the sled contact block | None | About $3 |
| C6 | **Pack programming.** Four-pin SMBus pads on every pack board; a pogo-pin jig that mates with the sled contacts so spares are programmed without opening them. TI EV2400 and bqStudio. One pack runs the learning cycle to produce the golden image; that image goes onto every other pack, followed by voltage, current and temperature calibration per pack. The cell's chemistry ID must be in TI's database or be matched by TI's tool. | Pads only | None | EV2400 about $250 |
| C7 | **I/O expander and dock ID.** One 16-bit I2C expander (TCA9535 class, address 0x20 `[memory]`) on the main bus with its interrupt on header pin 13. Inputs: three VALID lines, both gauge alert lines, supervisor state, two dock ID contacts, both charger STAT lines. Dock ID is two contacts tied to ground or left open in each dock. | 6 x 6 mm | Microwatts | About $2 |
| C8 | **True power-off (proposed, pending R6).** A push-button on/off controller that enables the 12 V regulator and is released by a Q6A GPIO after shutdown, so "off" drains microamps instead of the regulator's and board's standby current. Header pins 28 and 29 are reserved for it. Only practical if the Q6A starts by itself when 12 V appears, or if its power key can be pulsed. | 10 x 10 mm | Saves standby drain | About $6 |
| C9 | **External USB-A and EDL access.** Short shielded panel extension from the USB 3.1 port to the deck's USB-A socket. Printed plunger to the EDL button under the audio-jack cover. | Cable run | None | About $8 |
| C10 | **Small parts.** Mono class-D amplifier with shutdown pin for the speaker (PAM8302 class). Hall switch for the lid (DRV5032 class). Four-channel I2C LED dimmer (PCA9633 class, address 0x62 `[memory]`) for two red status lights and the keyboard backlight, with a transistor on the keyboard channel. | About 20 x 20 mm total | Amplifier off when idle; others microwatts | About $10 |
| C11 | **Optional better clock.** A temperature-compensated RTC (DS3231 class, address 0x68, about 2 ppm `[memory]`) on the power board bus, with the on-board RTC left unused. Holds one second for several days instead of under one. | 8 x 8 mm plus a coin cell | Microwatts | About $10 |
| C12 | **Antenna plan.** Wi-Fi and Bluetooth: two flexible antennas under TPU corner bumpers on the lid, shell cut away behind them. GPS: active patch under a plain-plastic window on the lid's top edge. LoRa and SDR: external SMA connectors on the side away from the USB 3.1 port. Keep GPS and LoRa coax at least 30 mm from the USB 3.1 port and the M.2 slot. | Case design | None | About $15 |
| C13 | **Storage.** 256 GB UFS module if obtainable, otherwise a 256 GB 2230 NVMe drive. | None | UFS is expected to idle lower than NVMe; not measured | To price |
| C14 | **Heat path.** A 1.5 to 2 mm aluminium plate set into the base floor (the pocket already reserved for a stiffener), with a thermal pad or copper shim from the SoC. The underside is shaded when the deck is open. A thermistor on each pack feeds the charger's TS pin so charging stops when cells are too hot or cold `[BQ25]`. | Uses the reserved pocket | None | About $10 |
| C15 | **Small USB 2.0 hub**, two ports used (SDR and dock). Any four-port hub chip; port-power switching not required. | 15 x 15 mm | About 0.2 W while a device is attached, near zero when suspended `[memory]` | About $5 |

Total, excluding the EV2400 and storage: roughly $105.

---

## 3. Pin budget

The header has 28 usable signal pins `[PIN]`. The proposed map uses 19 (two of them held for C8) and leaves 9 spare, so **the Q6A does not run out of pins**. The I/O expander in C7 is recommended, not forced: without it the nine slow status signals would take every spare pin. Part: TI TCA9535 or NXP PCA9535.

One constraint to know: each pin group belongs to one serial engine, and an engine runs one protocol at a time. Using I2C6 on pins 3 and 5 means UART6 on pins 16 and 18 is unavailable, and using UART12 on pins 23 and 24 means I2C12 on pins 19 and 21 is unavailable `[PIN]` `[QCS]`. Those four pins are used as plain GPIO in the map.

---

## 4. Software decisions to reconsider

1. **"Clock within one second with no network or GPS"** cannot be guaranteed by any crystal RTC for more than a day or so. Proposed wording: within one second for 24 hours offline with the on-board RTC, or for about five days with the C11 clock; the OS disciplines the RTC from GPS PPS whenever GPS is on, and shows the time as "unsynchronised" after that window.
2. **Charge rate with the computer off.** The charger's power-on default is 1 A and cannot be raised by a resistor. If the OS wants fast charging to continue after shutdown, it should write the chosen profile and disable the charger's watchdog as its last act; the charger keeps its registers while a battery or input is present. Limits written this way must be within the pack's ratings, since nothing will correct them until the next boot. The gauge's protection and the charger's thermistor input still apply.
3. **Brightness and lights by PWM GPIO.** No header pin is documented as PWM. Screen brightness uses the dedicated backlight PWM net on the display connector; status lights and keyboard backlight use an I2C dimmer chip (Linux `leds-pca963x` `[memory]`).
4. **Wi-Fi driver.** The module is USB-attached and currently depends on an out-of-tree driver. A self-built mainline kernel will need that module packaged and rebuilt with every kernel update.
5. **Hub port-power toggling** is not used. Load switches on GPIOs are the toggle; the OS should not depend on `uhubctl`.
6. **Header pin 33** is claimed by the PoE HAT fan in the stock device tree `[NERVES]`. The map leaves it spare; the HELIOS device tree should drop that node.

---

## 5. Vendor questions

Worded to send as written.

### Winstar (part WF80GSYAUMNG0)

- W1. The datasheet lists the driver IC as "ILI9881C or equivalent". For parts shipped now, which driver IC is fitted? Please send the initialization sequence and the DSI timing values (pixel clock, horizontal and vertical front porch, back porch and sync width) for that IC, and tell us if any production lot uses a different one.
- W2. Which touch controller is fitted (the datasheet says "ILI2130 or equivalent"), what is its I2C address, and what are the logic levels on SCL, SDA, /INT and /RST?
- W3. Section 10.1 and the section 13 outline drawing give different pin positions for VCI. Which is correct? Please send the current outline drawing showing which edge the 40-pin and 10-pin tails leave from and their lengths.
- W4. For the backlight: are VLED1 and VLED2 two independent strings to be driven at 240 mA each? What is the maximum current per string, and the lowest PWM duty and frequency range you recommend for dimming?
- W5. What is the module's weight, and its operating temperature range with the touch panel fitted?

### CNKHTECH (part KH-SK59-197)

- C1. Can the backlight be switched or dimmed over USB by the host computer? If so, by what method (HID report, vendor command)?
- C2. If not, can you supply the keyboard with the backlight on separate supply wires, and what are its voltage and current? Is a red backlight available?
- C3. Please send the key layout drawing. Does it include Esc, Tab, four arrow keys, F1 to F12 (directly or through an Fn layer) and a Super/Windows key?
- C4. What is the total thickness behind the mounting surface, the mounting method, and the cable length and connector?
- C5. What are the USB vendor and product IDs, and the current draw with the backlight on and off?

### Radxa (Dragon Q6A, hardware V1.21)

- R1. What connector series are the two Wi-Fi/Bluetooth antenna connectors (J4, J9), and which is the main antenna?
- R2. Which SoC GPIO drives WIFI_PWR_EN, and does pulling it low remove all power from the FCU760K module?
- R3. On the 39-pin display connector J10, what voltage levels are the touch I2C lines, TS_INT_N, TS_RESET_N and DISP0_RESET_N?
- R4. Please confirm the J10 pinout, the maximum current available on VCC_3V3_LCD and VCC_1V8 at that connector, and the output current and voltage range of the on-board LED backlight driver.
- R5. The 40-pin header passes through UM3304 and UM3204H level shifters. Are I2C pull-up resistors fitted on pins 3/5, 13/15 and 27/28, and are those shifters suitable for open-drain I2C at 100 kHz?
- R6. When 12 V is applied to the power header with no button pressed, does the board start by itself? Is that configurable, and what does the board draw from 12 V when shut down?
- R7. Which 40-pin header pins, if any, can output hardware PWM under mainline Linux?
- R8. What is the maximum continuous current from the header's 3.3 V pins and 5 V pins?
- R9. What is the accuracy of the on-board RTC (U27), and which I2C bus and address does it use?

---

## 6. Sources

| Tag | Document |
|---|---|
| `[DOCS]` | Radxa Dragon Q6A documentation, product page: https://docs.radxa.com/en/dragon/q6a |
| `[PIN]` | Radxa, 40-Pin GPIO Interface: https://docs.radxa.com/en/dragon/q6a/hardware-use/pin-gpio |
| `[BRIEF]` | Radxa Dragon Q6A Product Brief: https://dl.radxa.com/q6a/docs/radxa_dragon_q6a_product_brief.pdf |
| `[SCH]` | Radxa Dragon Q6A schematic V1.21: https://dl.radxa.com/dragon/q6a/hw/radxa_dragon_q6a_schematic_v1.21.pdf (read as extracted text; pin-level tables were not recoverable) |
| `[DSI]` | Radxa, MIPI DSI: https://docs.radxa.com/en/dragon/q6a/hardware-use/mipi-dsi |
| `[EDL]` | Radxa, EDL Button: https://docs.radxa.com/en/dragon/q6a/hardware-use/edl |
| `[QCS]` | Qualcomm QCS6490 data sheet: https://dl.radxa.com/dragon/q6a/hw/datasheets/80-23889-1_REV_AW_QCS6490_and_QCS5430_Data_Sheet.pdf |
| `[WIN]` | Winstar WF80GSYAUMNG0 datasheet: https://www.winstar.com.tw/d/489/WF80GSYAUMNG0.pdf |
| `[BQ25]` | TI BQ25798 datasheet: https://www.ti.com/lit/ds/symlink/bq25798.pdf (first 100,000 characters read; register map not reached) |
| `[BQ40]` | TI BQ40Z50-R2 datasheet, SLUSCS4: https://www.ti.com/lit/pdf/SLUSCS4 |
| `[TCA]` | TI TCA9548A datasheet, SCPS207: https://www.ti.com/lit/gpn/TCA9548A |
| `[LTC]` | Analog Devices LTC4417 datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/ltc4417.pdf |
| `[SFE]` | SparkFun MAX-M10S breakout page: https://www.sparkfun.com/sparkfun-gnss-receiver-breakout-max-m10s-qwiic.html |
| `[RAK]` | RAK19713 firmware and flashing guide: https://docs.rakwireless.com/product-categories/wislink/rak19713/firmware/ |
| `[RAKF]` | RAKwireless forum threads on RAK4631 bootloaders: https://forum.rakwireless.com/t/difficulty-entering-dfu-mode-during-firmware-update/13513 |
| `[RTL]` | RTL-SDR Blog V4 and V3 datasheets: https://www.rtl-sdr.com/wp-content/uploads/2024/12/RTLSDR_V4_Datasheet_V_1_0.pdf |
| `[RTLEOL]` | Hackster report on the V4 end of life: https://www.hackster.io/news/rtl-sdr-com-announces-the-end-of-the-line-for-its-popular-rtl-sdr-blog-v4-software-defined-radio-76f628f18e0d |
| `[UHUB]` | uhubctl README: https://github.com/mvp/uhubctl/ |
| `[NERVES]` | Third-party Nerves port for the Q6A (not a vendor document): https://github.com/bbangert/nerves_system_dragon_q6a |
| `[RESELLER]` | Reseller listing naming the Wi-Fi module (not a vendor document): https://evelta.com/dragon-q6a-qualcomm-qcs6490-octa-core-development-board-for-edge-ai/ |
| `[REVIEW]` | Third-party write-ups on the EDL button position and the UART warning: https://interfacinglinux.com/2025/10/27/dragon-q6a-8-cores-of-qualcomm/ and https://supekkupuru.page/en/blog/2025/12/radxa-dragon-q6a |
| `[memory]` | Not re-read in a datasheet during this review. Check before layout. |

### Not verified in this review

- Q6A display connector pin order, and the voltage of its touch and reset lines.
- Which SoC GPIO sits behind `WIFI_PWR_EN`, `LCD_VCC_EN` and the backlight PWM net.
- Whether any header pin has PWM, and whether the header's level shifters suit I2C.
- Current available from the header's 3.3 V and 5 V pins.
- RTC accuracy; RTC bus and address come from a third-party port only.
- Whether the SparkFun breakout exposes PPS and the backup-supply pin.
- I2C addresses for the TCA9548A (0x70), BQ40Z50 (0x0B), TCA9535 (0x20), PCA9633 (0x62) and DS3231 (0x68): standard values from memory.
- Which BQ25798 registers the watchdog resets beyond charge current, charge voltage and minimum system voltage; whether the input-voltage limit is among them.
- Pololu S13V25F12 switching frequency.
- Every price in section 2.
- The thermal figures: arithmetic estimates, not measurements.
