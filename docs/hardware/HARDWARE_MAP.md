# TALARIA-8 MK I hardware map

For the HELIOS OS team. Matches build sheet revision 8, 24 December 2026. Part numbers and sources are in `BOM.md`.

**Status of this map.** The Q6A pin functions come from Radxa's pin table. The *assignments* are proposals: no board has been built, and nothing here has been tested. Rows marked **TBC** depend on a vendor answer or a bench test listed in `HARDWARE_REVIEW.md`. Treat every address marked "from memory" as unconfirmed until the datasheet is checked.

All header signals are 3.3 V logic (tolerance 3.63 V). They reach the SoC through level shifters on the Q6A.

---

## 1. Pin map: Q6A 40-pin header

Direction is from the Q6A's side.

| Pin | SoC GPIO | Function used | Signal | Dir | Active | Notes |
|---|---|---|---|---|---|---|
| 1 | - | 3V3 | 3V3_Q6A | out | - | Feeds mux, expander, dimmer, Hall switch, GPS switch, pull-ups. Also the "computer is on" sense for the 5 V peripheral rail. Current limit TBC. |
| 2, 4 | - | 5V | not used | - | - | Peripherals use their own 5 V buck. |
| 3 | GPIO_24 | I2C6_SDA | PWR_SDA | bidir | - | Power board bus, 100 kHz. |
| 5 | GPIO_25 | I2C6_SCL | PWR_SCL | out | - | Pull-ups on the power board; on-board pull-ups TBC. |
| 7 | GPIO_96 | GPIO | GPS_PPS | in | rising edge | One pulse per second from the GPS. Pad on the breakout TBC. |
| 8 | GPIO_22 | UART5_TX | DBG_TX | out | - | Serial console, 115200 8N1, `ttyMSM0`. Internal 3-pin header with pin 6 ground. |
| 10 | GPIO_23 | UART5_RX | DBG_RX | in | - | |
| 11 | GPIO_29 | GPIO | CHG_INT_N | in | low, falling edge | Both chargers' INT, wire-ORed. 256 microsecond pulse: use an edge interrupt. Pull-up 10 k to 3.3 V. |
| 12 | GPIO_97 | - | spare | - | - | I2S clock if an I2S amplifier is ever wanted. |
| 13 | GPIO_0 | GPIO | IOEXP_INT_N | in | low | I/O expander interrupt. Level-held until the expander is read. |
| 15 | GPIO_1 | GPIO | I2C_MUX_RESET_N | out | low | Resets the mux to free a stuck bus. Pull-up on the power board. |
| 16 | GPIO_26 | GPIO | GPS_PWR_EN | out | high | 3.3 V load switch. Pull-down, so off by default. |
| 18 | GPIO_27 | GPIO | LORA_PWR_EN | out | high | 5 V load switch. Pull-down. |
| 19 | GPIO_49 | GPIO | SDR_PWR_EN | out | high | 5 V load switch. Pull-down. |
| 21 | GPIO_48 | GPIO | LORA_RESET | out | high = reset asserted | Drives a transistor that pulls the RAK4631 RESET low. Two pulses about 0.1 s apart enter the UF2 bootloader. |
| 22 | GPIO_57 | GPIO | SPK_AMP_EN | out | high | Speaker amplifier shutdown pin. Pull-down. |
| 23 | GPIO_50 | UART12_TX | GPS_RXD | out | - | To the GPS receive pin. |
| 24 | GPIO_51 | UART12_RX | GPS_TXD | in | - | From the GPS transmit pin. Default baud rate TBC on the bench. |
| 26 | GPIO_55 | GPIO | LID_CLOSED_N | in | low = closed | Hall switch. Polarity TBC with the chosen part. |
| 27 | GPIO_8 | GPIO | TRAY_PRESENT_N | in | low = tray fitted | Last contact to make, first to break. Pull-up 100 k. |
| 28 | GPIO_9 | GPIO | PWR_KILL | out | TBC | Reserved for the power-off controller (review item C8). Unused until Radxa answers R6. |
| 29 | GPIO_31 | GPIO | PWR_BTN_REQ_N | in | low | Reserved, same item. |
| 31 | GPIO_28 | - | spare | - | - | |
| 32 | GPIO_30 | - | spare | - | - | |
| 33 | GPIO_56 | - | spare | - | - | Stock device tree assigns this to the PoE HAT fan. Remove that node. |
| 35 | GPIO_100 | - | spare | - | - | I2S word select. |
| 36 | GPIO_59 | - | spare | - | - | |
| 37 | GPIO_58 | - | spare | - | - | |
| 38 | GPIO_98 | - | spare | - | - | I2S data. |
| 40 | GPIO_99 | - | spare | - | - | I2S data. |
| 6, 9, 14, 20, 25, 30, 34, 39 | - | GND | GND | - | - | |
| 17 | - | 3V3 | 3V3_Q6A | out | - | |

Signal pins: 28. Used: 17. Reserved: 2. Spare: 9. No expander is forced by pin count.

**Serial-engine conflicts.** Pins 3/5 as I2C6 rule out UART6 on pins 16/18. Pins 23/24 as UART12 rule out I2C12 on pins 19/21. Pins 16, 18, 19 and 21 are therefore plain GPIO.

### Signals on the Q6A display connector (J10, 39-pin, 0.3 mm)

These use no header pins. SoC GPIO numbers and voltage levels are **TBC** (Radxa questions R3, R4).

| Net on the Q6A | Goes to | Dir | Active | Notes |
|---|---|---|---|---|
| DSI0 clock and lanes 0 to 3 | Panel pins 22 to 35 | out | - | Four lanes. Lane order on J10 TBC. |
| DISP0_RESET_N | Panel pin 14, RESET | out | low | Pulse at least 10 microseconds; wait 5 ms after release, 120 ms after Sleep Out. |
| LCD_VCC_EN | Switches VCC_3V3_LCD | out | high (TBC) | Panel VCI, 3.0 to 3.6 V, 45 mA typical. |
| VCC_1V8 | Panel pins 19, 20, IOVCC | - | - | 20 mA typical. |
| EDP_BLPWM | Backlight driver dim input | out | high = on | Frequency to be set once the driver chip is chosen. |
| Touch I2C clock and data | Touch tail pins 3, 5 | bidir | - | Level TBC; translator footprint on the adapter. |
| TS_INT_N | Touch tail pin 9 | in | low | |
| TS_RESET_N | Touch tail pin 7 | out | low | |

### Signals handled on the Q6A itself

| Signal | Notes |
|---|---|
| WIFI_PWR_EN | Switches power to the Wi-Fi/Bluetooth module through MOSFET Q20. GPIO number TBC (R2). Wi-Fi and Bluetooth share the module, so cutting power turns both off. Turning off only one of them is a software (rfkill) action. |
| Power key | On the PMIC key input. The deck's sealed button is wired across the board's button. |
| EDL button | Reached by a plunger through the case. Hold while applying 12 V. |
| Headphone jack | Four-segment with microphone. Plug detection is handled by the audio codec. |

---

## 2. I2C map

### Bus A: I2C6, header pins 3 and 5, 3.3 V, 100 kHz

| Address | Device | Interrupt | Notes |
|---|---|---|---|
| 0x73 | TCA9548A mux | - | Strapped A0 and A1 high. Moved from 0x70 because the PCA9633 answers on 0x70 at power-up (its all-call address; NXP datasheet 7.1.2). Address range 0x70 to 0x77 confirmed. Reset on pin 15. Set idle-disconnect so no channel stays selected. |
| 0x20 | TCA9535 16-bit I/O expander | pin 13 | Address from memory. Pin list below. |
| 0x62 | PCA9633 four-channel LED dimmer | - | Own address from memory. Also answers on 0x70 until the driver turns all-call off; nothing else may sit at 0x70. Ch 0: red status light A. Ch 1: red status light B. Ch 2: keyboard backlight (through a transistor). Ch 3: backlight analog-dim trim. |
| 0x68 | DS3231 clock (fitted on the prototype; review item C11) | - | Address from memory. |

**Mux channels**

| Channel | Address | Device | Notes |
|---|---|---|---|
| 0 | 0x6B | BQ25798 charger, internal pack | Address confirmed in the TI datasheet earlier in the project. INT on pin 11 (shared). |
| 0 | 0x0B | BQ40Z50-R2 gauge, internal pack | SMBus. Address from memory (Smart Battery standard). Linux `sbs-battery`. |
| 1 | 0x6B | BQ25798 charger, swap tray | Lives on the power board, so it stays when the tray is pulled. INT on pin 11 (shared). |
| 2 | 0x0B | BQ40Z50-R2 gauge, swap tray | On the sled. Absent when TRAY_PRESENT_N is high. Select this channel only while reading. |
| 3 to 7 | - | unused | |

**I/O expander pins (0x20)**

| Bit | Signal | Dir | Active | Meaning |
|---|---|---|---|---|
| P00 | VALID1_N | in | low | 12 V input or dock is within its window. |
| P01 | VALID2_N | in | low | Swap tray voltage is valid. |
| P02 | VALID3_N | in | low | Internal pack voltage is valid. |
| P03 | GAUGE_INT_ALERT | in | TBC | Internal pack trip-point interrupt. Polarity set in gauge configuration. |
| P04 | GAUGE_TRAY_ALERT | in | TBC | Swap tray trip-point interrupt. |
| P05 | SRC_LOW_N | in | low | 12 V source is below 11.8 V; charging is held off by hardware. |
| P06 | DOCK_ID0 | in | low | See dock table. |
| P07 | DOCK_ID1 | in | low | |
| P10 | CHG_INT_STAT | in | low | Internal pack charger STAT: low while charging, 1 Hz blink on fault. |
| P11 | CHG_TRAY_STAT | in | low | Swap tray charger STAT. |
| P12 to P17 | spare | - | - | |

**Dock ID**

| ID1 | ID0 | Meaning |
|---|---|---|
| high | high | No dock |
| high | low | Vehicle dock |
| low | high | Desk dock |
| low | low | Reserved |

### Bus B: touch, on the display connector

| Address | Device | Interrupt | Reset | Notes |
|---|---|---|---|---|
| TBC | ILI2130 "or equivalent" touch controller | TS_INT_N | TS_RESET_N | Address not in Winstar's datasheet (question W2). 3.3 V supply. Which SoC I2C bus this is: TBC. |

### Bus C: on the Q6A

| Address | Device | Notes |
|---|---|---|
| 0x68 | RTC, U27 (RS4C411ZAE) | Bus i2c10 and address reported by a third-party port, untested there. Backup cell on the 2-pin connector. |

---

## 3. USB map

The Q6A has two USB controllers behind its sockets. The schematic text shows the USB 3.1 socket on the SoC's first controller and an on-board FE1.1s four-port hub on the second; the hub's exact port order is **TBC**.

| Q6A port | Attached | Power control | Notes |
|---|---|---|---|
| USB 3.1 Type-A (lower, host/OTG) | Deck's external USB-A socket, by a shielded extension | Q6A's own port switch | Also the EDL recovery port. Radios such as the QMX plug in here when not docked. |
| USB 2.0 Type-A (upper, stacked) | Keyboard, CNKHTECH KH-SK59-197 | Always on | USB IDs TBC (CNKHTECH question C5). |
| USB 2.0 Type-A (pair, port 1) | LoRa radio, RAK4631 | LORA_PWR_EN, pin 18 | USB serial device. In bootloader mode it appears as a UF2 mass-storage drive. |
| USB 2.0 Type-A (pair, port 2) | Deck hub (Adafruit CH334F four-port breakout) | Fed from the 5 V peripheral rail | |
| Internal, on the Q6A's hub | Wi-Fi/Bluetooth module, FCU760K | WIFI_PWR_EN | Not a socket. |

**Deck hub ports**

| Hub port | Attached | Power control | Notes |
|---|---|---|---|
| 1 | SDR, RTL-SDR Blog V4 (RTL2832U); V3 accepted | SDR_PWR_EN, pin 19 | 250 to 280 mA when on. |
| 2 | Dock contacts (data only) | None: the dock powers its own devices | A radio left on the dock enumerates here. Its sound card must never become the default device. |
| 3 | Spare, internal | - | |
| 4 | Unused | - | |

The dock and the external socket are on different ports and never share.

---

## 4. Power map

| Rail | Voltage | Fed by | Feeds | Switched off by |
|---|---|---|---|---|
| DC_IN | 10 to 16 V | Deck's 12 V connector or the dock contacts, through fuse, reverse-polarity MOSFET, surge clamp and common-mode choke | LTC4417 input 1; both chargers' inputs | Unplugging. Input 1 is ignored below about 11.8 V. |
| BAT_TRAY | 9.3 to 12.6 V | Swap tray (3S3P), through its BQ40Z50 protection | LTC4417 input 2; charged by tray charger | Removing the tray; gauge protection; path cutoff at 9.3 V. |
| BAT_INT | 9.3 to 12.6 V | Internal pack (3S1P), through its BQ40Z50 protection | LTC4417 input 3; charged by internal charger; GPS backup regulator | Gauge protection; path cutoff at 9.3 V. |
| VSYS | 9.3 to 16 V | LTC4417 output (highest-priority valid input, break-before-make) | 12 V regulator | LTC4417 shutdown pin (only if review item C8 is built). |
| 12V_SYS | 12 V | Pololu S13V25F12 buck-boost | Q6A 12 V header; backlight driver; 5 V peripheral buck | Regulator enable pin (C8). Otherwise always present while any source is valid. |
| 5V_PERI | 5 V | Buck from 12V_SYS | Deck hub; LoRa switch; SDR switch; speaker amplifier; keyboard backlight | Buck enable follows 3V3_Q6A, so it is off whenever the computer is off. |
| 5V_LORA | 5 V | Load switch from 5V_PERI | RAK4631 base board | LORA_PWR_EN low, or computer off. |
| 5V_SDR | 5 V | Load switch from 5V_PERI | SDR | SDR_PWR_EN low, or computer off. |
| 3V3_Q6A | 3.3 V | Q6A header pins 1 and 17 | Mux, expander, dimmer, Hall switch, pull-ups, GPS switch | Q6A shutdown. |
| 3V3_GPS | 3.3 V | Load switch from 3V3_Q6A | GPS breakout, 6 to 25 mA | GPS_PWR_EN low, or computer off. |
| V_GPS_BCKP | About 3 V | Micro-power regulator from BAT_INT | GPS backup pin | Never, while the internal pack has charge. Depends on the breakout exposing the pin (TBC). |
| VCC_3V3_LCD | 3.3 V | Q6A display connector | Panel VCI; touch controller | LCD_VCC_EN. |
| VCC_1V8 | 1.8 V | Q6A display connector | Panel IOVCC | Q6A shutdown. |
| V_LED | 2 x 9 V at up to 240 mA | Backlight driver on the display adapter, from 12V_SYS | Panel LED strings | EDP_BLPWM at zero; driver enable from VCC_3V3_LCD. |
| WIFI_VDD | TBC | Q6A, through MOSFET Q20 | Wi-Fi/Bluetooth module | WIFI_PWR_EN. |
| RTC backup | 3 V | Coin cell on the Q6A's 2-pin connector | On-board RTC | Never. |

**Charging**

- Each charger takes DC_IN and charges its own pack. Power-on defaults, set by a 10.5 kilohm PROG resistor: 3 cells, 1.5 MHz, 12.6 V, 1 A, 9 V minimum system voltage. Input current limit powers up at 3 A and is capped by the ILIM_HIZ resistor.
- Charging runs with the computer off, at the defaults or at whatever the OS last wrote if it disabled the watchdog.
- Hardware inhibit: a supervisor holds both chargers' CE pins high (charging off) while DC_IN is below about 11.8 V and releases near 12.4 V. Readable as SRC_LOW_N.
- Each pack has a thermistor on its charger's TS pin. The charger suspends charging outside its temperature window without help from the OS.
- The watchdog expires after about 160 s without a host write and returns charge current, charge voltage and minimum system voltage to the defaults. The power-on watchdog period and the full list of registers it resets were not confirmed.

**Cutoffs, in the order they act as a pack empties**

1. Gauge trip-point interrupts at the OS's chosen warning levels.
2. Gauge reports 0 percent at 9.6 V (3.2 V per cell). Value to be set in gauge configuration.
3. LTC4417 drops the pack at 9.3 V and moves to the next valid source.
4. Gauge cell-undervoltage protection, set below that, opens the pack's own switch.
