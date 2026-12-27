# TALARIA-8 MK I: build list with purchase links

Date: 27 December 2026. This list follows the decisions of 26 and 27 December and **supersedes `BOM.md` where they differ**. `BOM.md`, `HARDWARE_MAP.md` and the build sheet have not been revised yet.

Nothing here has been ordered. "Checked" means the page was read on 27 December 2026. "Not re-checked" means the link follows the seller's normal address for that part number but was not opened tonight, so confirm the part number on the page before paying.

## Decisions this list is built on

- Processor board: Radxa Dragon Q6A, 8 GB (the only fixed part).
- Battery: two RRC2020 smart packs, fixed inside the case. No swappable pack, no home-built pack.
- Keyboard: iKey SL-75-OEM-USB (no pointing device).
- Radios: Wi-Fi/Bluetooth (on the Q6A), GPS, RTL-SDR. **LoRa removed.**
- Cooling: copper fin cooler with fan; air in and out through the rear wall.
- Charging: 12 V Powerpole and USB-C. Vehicle mount passes 12 V and USB 2.0 through spring pins.
- Case: flame-retardant polycarbonate, TPU 95A bumpers and gaskets.

## 1. Order now (does not depend on anything still open)

| Qty | Part | Link | Price |
|---|---|---|---|
| 1 | Radxa Dragon Q6A, 8 GB | [Newegg listing](https://www.newegg.com/p/3C6-012R-02481) (third-party seller); Radxa's own partner is Arace Tech, arace.tech, cheaper when in stock | $183.99 at Newegg, checked. About $95 to $141 from Radxa partners |
| 1 | Q6A copper case with fan, 5.7 mm | [Amazon](https://a.co/d/07lPua5T) (the listing you sent) | Not read; Amazon blocks automated reading |
| 1 | SparkFun GNSS breakout MAX-M10S, GPS-18037 | [SparkFun](https://www.sparkfun.com/sparkfun-gnss-receiver-breakout-max-m10s-qwiic.html) | $45.95, in stock, checked |
| 1 | GPS antenna, Taoglas AGGP.25F.07.0060A (25 mm active patch, U.FL) | [DigiKey 931-1145-ND](https://www.digikey.com/en/products/detail/taoglas-limited/AGGP-25F-07-0060A/3083243) | About $17.83, from a price aggregator |
| 1 | U.FL to SMA male lead, 100 to 150 mm, for the GPS board's SMA jack | Any; DigiKey or Amazon | About $6 est. |
| 1 | RTL-SDR Blog V4, dongle only | [RTL-SDR Blog store](https://www.rtl-sdr.com/buy-rtl-sdr-dvb-t-dongles/); the maker tells US buyers to use its Amazon US store, linked from that page | $29.95 list. The page showed some warehouses out of stock |
| 1 | 256 GB M.2 2230 NVMe drive | Any brand | About $35 est. |
| 1 | Adafruit CH334F 4-port USB hub breakout, part 5997 | [Adafruit](https://www.adafruit.com/product/5997), not re-checked | About $5 to $6.50 |
| 1 | SparkFun Qwiic Mux TCA9548A, BOB-16784 (strap to 0x73) | [SparkFun](https://www.sparkfun.com/products/16784), not re-checked | $6.95 |
| 1 | SparkFun BabyBuck 5 V, COM-21256 | [SparkFun](https://www.sparkfun.com/products/21256), not re-checked | $5.95 |
| 1 | Pololu 12 V buck-boost S13V25F12 | pololu.com, search "S13V25F12" | $18.95 |
| 1 | Pololu Mini Pushbutton Power Switch LV, item 2808 | [Pololu](https://www.pololu.com/product/2808), not re-checked | $4.95 |
| 1 | DS3231 clock breakout | Adafruit or any | About $14 est. |
| 3 | TI TPS22918 load switch with SOT-23-6 adapter boards (GPS, SDR, spare) | DigiKey | About $1 each est. |
| 1 | PAM8302 amplifier breakout and small 8 ohm speaker | Adafruit or any | About $6 est. |
| 1 | TI DRV5032 Hall switch and magnet (lid sensor) | DigiKey | About $3 est. |
| 1 | Coin cell with 2-pin 1.25 mm lead (Q6A clock) | Any | About $4 est. |
| 1 | USB-A to USB-A cable; 3.3 V USB serial adapter | Any | About $15 est. |

**Removed from `BOM.md` phase A:** RAK Mini Meshtastic Starter Kit (LoRa is out).

## 2. Order after one answer

| Qty | Part | Link | Waiting on |
|---|---|---|---|
| 2 | Wi-Fi/Bluetooth antenna, Taoglas FXP830.07.0100C (U.FL) | [DigiKey 931-1127-ND](https://www.digikey.com/en/products/detail/taoglas-limited/FXP830-07-0100C/2690267), about $3.58 | Which connector the Q6A's antenna sockets use (issue 7). If MHF4, buy FXP830.24.0100B instead |
| 1 | iKey SL-75-OEM-USB keyboard kit (199.4 x 97.8 x 9.1 mm, red backlight) | [iKey](https://ikey.com/products/oem-compact-keyboard-sl-75-oem), quote only | iKey's price, lead time and dimensioned drawing; whether the backlight can be dimmed or switched off |
| 1 | Winstar WF80GSYAUMNG0 8 inch panel | First Components, EUR 85.10 (link given earlier in the project) | Winstar's answers to issues 2 to 5 |
| 2 | RRC2020 smart pack (3S3P, 99.6 Wh, 148.8 x 88.9 x 19.7 mm) | **No authorised single-unit seller found.** Avnet lists it with a 1,296-piece minimum. Ask RRC power solutions Inc. (usa@rrc-ps.com, +1 714 777 3604) for a distributor. One eBay listing claims new in original box at $199: [eBay 175606783117](https://www.ebay.com/itm/175606783117), authenticity unverified | A genuine source. Do not buy the $104 to $242 "replacement" packs on Newegg: they are copies, and the safety case for this design rests on certified packs |
| 2 | RRC-MC20-90-10 battery connector (5 pin, 10 A, right angle, 27 x 13.7 x 9.9 mm) | Newark/Farnell order code 3551372; [LCSC lists the straight version](https://lcsc.com/product-detail/Blade-Shrapnel-Contact-Battery-Connectors_RRC-power-solutions-RRC-MC20-180-10_C6785899.html), out of stock when checked | Straight or right-angle, set by the case redraw |

## 3. Power bench (changed by the smart-pack decision)

| Qty | Part | Source | Price |
|---|---|---|---|
| 1 | TI BQ25798EVM charger board (set charge voltage to 12.55 V or less for the RRC2020) | DigiKey | $186.25 |
| 1 | LTC4417 demo board DC1717B | DigiKey | $118.28 |
| 1 | USB-C PD sink breakout that can request 12 V or 15 V (candidate: Adafruit HUSB238 breakout) | Adafruit | About $6 est., not checked |
| - | Powerpole connectors, inline fuses, 12 V 6 to 8 A supply | Powerwerx or any | About $40 est. |

**No longer needed:** BQ40Z50EVM-561, EV2400, twelve Molicel P50B cells, nickel strip, thermistors, spot welder. The RRC2020 has its own gauge and protection. That removes about $450 from phase B.

## 4. Not chosen yet (set by the case redraw now in progress)

| Item | What decides it |
|---|---|
| Panel connectors: Powerpole, USB-C, USB-A, 3.5 mm 4-pole jack, SMA bulkhead lead | Final wall thickness and port spacing |
| Friction hinges and lid latch | Lid weight and hinge position in the redraw |
| Dock contact board (case side) and spring pins (mount side) | Pad layout in the redraw; the mount is the next piece of work |
| Fan filter mesh, grommets, per-pack fuses, heat-set inserts (M2.5, M3), screws | Final hole sizes |
| Flame-retardant polycarbonate and TPU 95A filament | Your choice of brand; check the flame rating on the data sheet (UL 94 V-0 at the wall thickness used) |
| Backlight driver, display adapter board, power board | Vendor answers (issues 2 to 9) |

## 5. Sources read for this list

- iKey product pages: SL-75-OEM, SLK-79-OEM-FSR, SLK-80-FSR-OEM, SLK-880-FSR-OEM, KYB-81-OEM, TMLT-870-OEM, OEM and attachable collections.
- SparkFun GPS-18037 page: $45.95, in stock.
- RTL-SDR Blog store page and V4 release post.
- RRC MC20 series data sheet (via Mouser); Texim Europe RRC-MC20-90-10 page; Avnet RRC2020 page; RRC2020 data sheet revision J (10.80 V, 9.22 Ah, 99.6 Wh, 6.2 A maximum charge).
- DigiKey and aggregator listings for Taoglas AGGP.25F.07.0060A and FXP830.07.0100C.
- Newegg listing for the Dragon Q6A 8 GB.
