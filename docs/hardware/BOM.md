# TALARIA-8 MK I: locked parts and prototype plan

Date: 24 December 2026. Goes with build sheet revision 8 and `HARDWARE_MAP.md`.

**Status words**

- **Locked**: order it. Changing it now means changing the hardware map.
- **Locked for prototype**: right for the bench. The final unit may use a different form of the same part (a bare chip on our board instead of a breakout).
- **Waiting**: cannot be locked until the named answer or test comes back.

Prices marked "checked" were read from the seller's page on 24 December 2026. Prices marked "est." are from memory and must be checked at checkout. Nothing here has been ordered.

---

## 1. Locked selections

| Function | Part | Status | Source and price |
|---|---|---|---|
| Processor board | Radxa Dragon Q6A, 8 GB | Locked | Radxa partners (Arace). $95 to $169, checked earlier |
| Bench screen | Radxa Display 8 HD | Locked for prototype | AllNetChina, $46.99, checked earlier. Users have reported a black image on the Q6A, so keep an HDMI monitor to hand |
| Final screen | Winstar WF80GSYAUMNG0 | Locked, order waits | First Components, EUR 85.10. Order after Winstar answers issues 2 to 5 |
| Keyboard | CNKHTECH KH-SK59-197 | Locked, order waits | By quote. Order after issue 6 is answered |
| Storage | 256 GB M.2 2230 NVMe drive | Locked for prototype | Any brand, about $35 est. A Radxa UFS module stays an option for the final unit (issue 25) |
| Bench power for the Q6A | Radxa Power PD 30W (USB-C, 12 V) | Locked for prototype | Radxa partners, price not found. Many USB-C chargers do not offer 12 V; this one is Radxa's listed accessory |
| Clock backup | Coin cell with 2-pin 1.25 mm lead | Locked | About $4 est. |
| Second clock | DS3231 breakout, on the power bus at 0x68 | Locked for prototype | About $14 est. Bought now because no Linux driver has been confirmed for the on-board clock chip |
| GPS | SparkFun MAX-M10S breakout, with an active SMA antenna | Locked | SparkFun, $45.95, checked earlier. Antenna about $12 est. |
| LoRa | RAKwireless Mini Meshtastic Starter Kit US915: RAK19003 base, RAK4631 core, antennas | Locked | Rokland, $31.97, checked |
| SDR | RTL-SDR Blog V4 (RTL2832U and R828D); the V3 is an accepted substitute | Locked | RTL-SDR Blog store, about $35 est. Debian 13 carries `rtl-sdr` 2.0.2, which postdates V4 support; confirm with `rtl_test` on the bench |
| Deck USB hub | Adafruit CH334F Mini 4-Port USB Hub Breakout, part 5997 (31.6 x 20.4 mm) | Locked | Adafruit or DigiKey, about $5 to $6.50, checked |
| I2C multiplexer | TI TCA9548A. Bench: SparkFun BOB-16784. **Strapped to address 0x73** | Locked | SparkFun, $6.95, checked |
| I/O expander | TI TCA9535, address 0x20 | Locked | Chip only, about $2 est. Not needed until the power board exists |
| LED dimmer | NXP PCA9633, address 0x62 | Locked | Chip only, about $2 est. Its all-call address 0x70 is why the multiplexer moved |
| Load switches | TI TPS22918 (1 to 5.5 V, 2 A, SOT-23-6), one each for GPS, LoRa, SDR and a spare | Locked | About $1 each est. Bench: solder to SOT-23-6 adapter boards |
| Peripheral 5 V supply | SparkFun BabyBuck 5 V, COM-21256 (AP63357, 3.5 A, enable pin) | Locked for prototype | SparkFun, $5.95, checked. Switching frequency to be measured |
| 12 V rail | Pololu S13V25F12 | Locked | Pololu, $18.95, checked earlier |
| Power path | Analog Devices LTC4417. Bench: DC1717B demo board | Locked | DigiKey: chip $12.19, demo board $118.28, checked earlier |
| Chargers | TI BQ25798, one per pack, 10.5 kilohm PROG resistor (3 cells, 1.5 MHz). Bench: one BQ25798EVM | Locked | DigiKey, EVM $186.25, checked. No low-cost breakout was found |
| Pack managers | TI BQ40Z50-R2, one per pack. Bench: BQ40Z50EVM-561 | Locked | DigiKey, EVM $87.50, checked |
| Gauge programmer | TI EV2400 | Locked | About $250 est. |
| Cells | Molicel INR-21700-P50B, 12 plus spares (maximum 21.55 x 70.15 mm) | Locked | 18650BatteryStore, $9.99 to $11.99 each, checked. Stock varies |
| Pack thermistors | 10 kilohm, 103AT type | Locked | About $2 each est. |
| Power-off test part | Pololu Mini Pushbutton Power Switch LV, item 2808 | Locked for prototype | Pololu, $4.95, checked. Used to try the full power-off circuit (issue 23) |
| Speaker amplifier | PAM8302 mono amplifier breakout with shutdown pin, and a small 8 ohm speaker | Locked for prototype | About $6 est. for both |
| Lid sensor | TI DRV5032 Hall switch and a small magnet | Locked | About $3 est. |
| Recovery and debug | USB-A to USB-A cable; 3.3 V USB serial adapter | Locked | About $15 est. |

## 2. Not locked yet, and why

| Item | Waiting on |
|---|---|
| Backlight driver chip for the display adapter | Winstar's string ratings (issue 5) and a dimming test (issue 19). Candidate: Diodes AL8860 buck LED driver, one per string; not yet checked against its datasheet |
| Display adapter board layout | Q6A display connector pin order and levels (issues 9, 22); Winstar pinout (issue 4) |
| Wi-Fi antennas | Connector series on the Q6A (issue 7) |
| 11.8 V supervisor chip | Not needed on the bench; the OS can enforce the limit during prototyping. Choose when the power board is drawn |
| Full power-off circuit | Bench test of Q6A start-up and standby draw (issues 11, 15, 23) |
| Hinges, tray contacts, dock connector, panel connectors | Case design, after the keyboard and screen drawings arrive |
| UFS instead of NVMe | Your decision (issue 25). NVMe is used for the prototype either way |

## 3. Prototype plan

Three phases, so work starts with what can be ordered today.

### Phase A: compute and radios bench (order now)

Everything the OS team needs for roadmap milestones 1 and 5 to 9, and it closes seven hardware issues. No custom boards.

| Qty | Part |
|---|---|
| 1 | Radxa Dragon Q6A 8 GB, heatsink, Power PD 30W |
| 1 | Radxa Display 8 HD with its cable |
| 1 | 256 GB M.2 2230 NVMe drive |
| 1 | Coin cell with 1.25 mm lead |
| 1 | USB-A to USB-A cable; 3.3 V USB serial adapter |
| 1 | SparkFun MAX-M10S breakout and active antenna |
| 1 | RAK Mini Meshtastic Starter Kit US915 |
| 1 | RTL-SDR Blog V4 |
| 1 | Adafruit CH334F 4-port hub breakout |
| 1 | SparkFun TCA9548A breakout |
| 1 | DS3231 breakout |
| 4 | TPS22918 with SOT-23-6 adapter boards |
| 1 | SparkFun BabyBuck 5 V |
| 1 | Pololu S13V25F12 |
| 1 | Pololu pushbutton power switch, item 2808 |
| 1 | PAM8302 amplifier and speaker |
| 1 | DRV5032 and magnet |
| - | Breadboard, jumper wires, 40-pin header breakout |

Cost: about $300 in checked prices plus about $180 in estimated ones, roughly $480.

What phase A settles:

- Does the Q6A start when 12 V is applied, and what does it draw when shut down (issues 11, 15).
- I2C at 100 kHz through the header's level shifters (issues 10, 16).
- GPS time pulse, backup pad and baud rate (issue 17).
- Regulator switching frequencies against the QMX bands (issue 18).
- Whether the on-board clock has a working driver (issue 14).
- Load-switch toggles and the LoRa double-reset into its bootloader.

### Phase B: power bench (order once phase A boots)

| Qty | Part |
|---|---|
| 1 | TI BQ25798EVM |
| 1 | TI BQ40Z50EVM-561 |
| 1 | TI EV2400 |
| 1 | LTC4417 demo board DC1717B (its thresholds need new resistors for 12 V, 9.3 V and 11.8 V) |
| 12 | Molicel P50B cells, with nickel strip, fish paper and holders or a spot welder |
| 3 | 103AT thermistors |
| - | Powerpole connectors, inline fuses, a 12 V 6 to 8 A supply |

Cost: about $810 (EVMs and demo board $392 checked; the rest estimated).

What phase B settles: charger defaults and watchdog behaviour (issue 1), gauge learning cycle and golden image, source switching with no dropout, charging from wall, vehicle and solar, and charger noise on the QMX.

With one charger and one gauge board, phase B proves one pack at a time. The second pack is proven on our own power board.

### Phase C: custom boards and final parts (after vendor answers)

Display adapter board, power board, pack boards, Winstar panel, keyboard, case. Blocked by issues 2 to 9.

## 4. Changes this made to the hardware map

- Multiplexer address moved from 0x70 to **0x73**. The PCA9633 answers on 0x70 at power-up (its all-call address), confirmed in NXP's datasheet. Raised by the OS review.
- SDR fixed as the RTL-SDR Blog V4, with the V3 as substitute.
- Storage fixed as NVMe for the prototype.

## 5. Sources checked for this file

- NXP PCA9633 datasheet, section 7.1.2: all-call address E0h, enabled at power-up.
- SparkFun BOB-16784 page: TCA9548A, address 0x70 to 0x77 by solder jumpers.
- TI TPS22918 product page: 1 to 5.5 V input, 2 A, control input works from 1 V logic.
- SparkFun COM-21256 page: AP63357, 6 to 32 V in, 5 V out, enable pin pulled high to turn on.
- Pololu item 2808 page: push-on, push-off latching switch with control inputs that let the load turn itself off.
- Rokland listing, SKU 115093: RAK19003 with RAK4631, US915.
- DigiKey listings: BQ25798EVM, BQ40Z50EVM-561.
- 18650BatteryStore listing: Molicel P50B dimensions and price.
- Adafruit 5997 guide: CH334F hub, USB-C or header upstream, four downstream pad sets.
- Debian package tracker: `rtl-sdr` 2.0.2-2 in trixie.
