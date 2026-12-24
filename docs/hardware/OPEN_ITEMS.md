# Open hardware items

Each item is meant to become a GitHub issue. Close it in the same commit that updates `HARDWARE_MAP.md`. IDs refer to `HARDWARE_REVIEW.md`.

## Waiting on a vendor

| # | Item | Blocks | Ask |
|---|---|---|---|
| 1 | Display driver IC, init sequence and DSI timings for current production | Panel bring-up | Winstar W1 |
| 2 | Touch controller, I2C address and logic levels | Touch driver, adapter board | Winstar W2 |
| 3 | Correct panel pinout and outline drawing; cable exit edge | Adapter board, screen rotation | Winstar W3 |
| 4 | Backlight string ratings and dimming limits | Backlight driver choice | Winstar W4 |
| 5 | Keyboard backlight control, layout, thickness, USB IDs | Case thickness, key map, lighting | CNKHTECH C1 to C5 |
| 6 | Wi-Fi antenna connector series | Antenna order | Radxa R1 |
| 7 | GPIO behind WIFI_PWR_EN | Wi-Fi/Bluetooth toggle | Radxa R2 |
| 8 | Display connector J10 pinout, signal levels, rail currents | Adapter board | Radxa R3, R4 |
| 9 | I2C pull-ups and level shifters on the 40-pin header | Power board bus | Radxa R5 |
| 10 | Does the board start when 12 V is applied; shutdown current | Power-off circuit decision (C8) | Radxa R6 |
| 11 | Hardware PWM on any header pin | Lighting design | Radxa R7 |
| 12 | Current available from header 3.3 V and 5 V pins | Power board | Radxa R8 |
| 13 | On-board RTC accuracy, bus and address | Clock requirement | Radxa R9 |

## Bench tests

| # | Test | Decides |
|---|---|---|
| 14 | Q6A auto-start on 12 V and standby draw | Whether C8 is built |
| 15 | I2C at 100 kHz on header pins 3 and 5 with the mux and one gauge | Bus A design |
| 16 | GPS breakout: locate time-pulse and backup-supply pads; default baud rate | GPS wiring |
| 17 | Pololu S13V25F12 switching frequency and harmonics on the QMX | Filtering |
| 18 | Backlight driver dims smoothly to a very low level | Driver chip choice |
| 19 | Thermal test in direct sun with a printed test box | Heat plate size |

## To check in datasheets before layout

| # | Item |
|---|---|
| 20 | I2C addresses taken from memory. TCA9548A range confirmed and set to 0x73. Still to confirm: BQ40Z50 0x0B, TCA9535 0x20, PCA9633 0x62, DS3231 0x68 |
| 21 | Which BQ25798 registers the watchdog resets, and its power-on watchdog period |
| 22 | Read page 31 of the Q6A schematic by eye for the J10 pin order |

## Decisions for Wyatt

| # | Decision |
|---|---|
| 23 | Add the full power-off circuit (C8)? Depends on item 14. |
| 24 | Add the more accurate clock chip (C11)? Depends on the OS's offline time requirement. |
| 25 | UFS module or NVMe drive for storage (C13) |

## Raised by the OS review

| # | Item |
|---|---|
| 26 | **Resolved 24 Dec 2026: multiplexer moved to 0x73; all-call confirmed in the NXP datasheet.** Address clash on bus A: the PCA9633 answers by default to its "LED all call" address, 0x70, which is also the TCA9548A's address. Confirm in the NXP datasheet; if so, strap the multiplexer to 0x73 (0x71, 0x72 and 0x74 are the dimmer's optional group addresses). |
| 27 | No Linux driver found yet for the on-board RTC (RS4C411). Keep the DS3231 option (C11) until the stock-image inventory settles it. |
| 28 | **Resolved 24 Dec 2026: Debian 13 carries `rtl-sdr` 2.0.2-2; V4 locked, V3 accepted; confirm with `rtl_test` on the bench.** RTL-SDR Blog V4 support in Debian 13's `rtl-sdr` package is unverified. Prefer the V3 or wait for the check. |

## Added by the repo review, 24 December 2026

| # | Item |
|---|---|
| 29 | OS documents out of step with the hardware map: the hardware table at the top of `DECISIONS.md` still lists a hub with switchable port power and an unconfirmed microphone input; R5 still routes LoRa and SDR power through the hub; `SPEC.md` section 16 and roadmap milestone 0 name a separate private `helios-os` repository while the work is in this one; roadmap milestone 8 still says the clock "stays within one second offline" with no time limit. |
| 30 | Choose the backlight driver chip (candidate: Diodes AL8860, one per string) and check it against its datasheet. |
| 31 | The on-board clock: a third-party port describes it to Linux as `st,m41t11` at i2c10 address 0x68 using the `rtc-ds1307` driver, untested. Try that in milestone 1 before relying on the DS3231. |
