# TALARIA-8 MK I: build list with purchase links

Date: 27 December 2026 (second revision of the day). This list follows the case model as saved on 27 December and **supersedes `BOM.md` where they differ**. `BOM.md`, `HARDWARE_MAP.md` and the build sheet have not been revised yet.

Nothing here has been ordered.

**About the Amazon links.** Amazon blocks automated reading, so no Amazon listing below has been opened or checked. Each Amazon link is a **search link** for the part; pick a listing, then confirm the part number, size and seller on the page before paying. Links to other sellers were read on 27 December unless marked.

## Decisions this list is built on

- Processor board: Radxa Dragon Q6A, 8 GB.
- Screen: Winstar WF80GSYAUMNG0, 8 inch, 800 x 1280, capacitive touch, 900 nits (per Winstar).
- Keyboard: DSI IKB89 (220 x 110 x 9 mm, silicone, touchpad).
- Battery: two RRC2020 smart packs, fixed inside.
- Radios: Wi-Fi/Bluetooth (on the Q6A), GPS, RTL-SDR, small LoRa kit in the lid.
- Charging: USB-C only, plus the vehicle mount's contacts. No Powerpole.
- Stylus: Panasonic FZ-VNPM11AU.
- Case: Polymaker PolyMax PC-FR, TPU 95A, laser-cut 304 stainless from a cutting service.

## 1. Core electronics

| Qty | Part | Where | Price |
|---|---|---|---|
| 1 | Radxa Dragon Q6A, 8 GB | [Amazon search](https://www.amazon.com/s?k=Radxa+Dragon+Q6A+8GB) · [Newegg](https://www.newegg.com/p/3C6-012R-02481) | $183.99 at Newegg |
| 1 | Q6A copper case with fan, 5.7 mm | [Amazon listing you sent](https://a.co/d/07lPua5T) | Not read |
| 1 | 256 GB (or larger) M.2 2230 NVMe drive | [Amazon search](https://www.amazon.com/s?k=M.2+2230+NVMe+SSD+256GB) | About $35 est. |
| 1 | Radxa Display 8 HD (bench bring-up only) | [Amazon search](https://www.amazon.com/s?k=Radxa+Display+8+HD) | About $45 est. |
| 1 | Coin cell with 2-pin 1.25 mm lead (Q6A clock) | [Amazon search](https://www.amazon.com/s?k=CR2032+battery+with+1.25mm+2+pin+connector+RTC) | About $6 est. |
| 1 | USB-A to USB-A cable (recovery mode) | [Amazon search](https://www.amazon.com/s?k=USB+3.0+A+to+A+cable) | About $7 est. |
| 1 | 3.3 V USB serial adapter | [Amazon search](https://www.amazon.com/s?k=USB+to+TTL+serial+adapter+3.3V+FT232) | About $8 est. |

## 2. Screen, keyboard, stylus

| Qty | Part | Where | Price |
|---|---|---|---|
| 1 | Winstar WF80GSYAUMNG0 (the version ending MNG0) | Not on Amazon. [Winstar page](https://www.winstar.com.tw/products/tft-lcd/ips-tft/8-inch-touchscreen-display.html); First Components (link given earlier in the project); search DigiKey for the part number | EUR 85.10 at First Components when last seen. Get 900 cd/m² confirmed in writing |
| 1 | DSI IKB89 keyboard | [DSI shop](https://dsi-keyboards.com/?p=70367) · [Amazon search](https://www.amazon.com/s?k=DSI+IKB89+waterproof+keyboard+touchpad) | $72.50 at DSI, in stock |
| 1 | Panasonic FZ-VNPM11AU stylus | [Amazon search](https://www.amazon.com/s?k=Panasonic+FZ-VNPM11AU+stylus) · eBay | About $20 to $25 |

## 3. Battery and power

| Qty | Part | Where | Price |
|---|---|---|---|
| 2 | RRC2020 smart pack (genuine) | **No authorised single-unit seller found.** Ask RRC power solutions Inc. (usa@rrc-ps.com, +1 714 777 3604) for a distributor. Do not buy "replacement for RRC2020" copies on Amazon or Newegg | Unknown; one unverified eBay listing at $199 |
| 2 | RRC-MC20 battery connector | Newark/Farnell order code 3551372 | Quote |
| 1 | TI BQ25798EVM charger board (bench) | DigiKey | $186.25 |
| 1 | LTC4417 demo board DC1717B (bench) | DigiKey | $118.28 |
| 1 | Pololu 12 V buck-boost S13V25F12 | pololu.com, search "S13V25F12" | $18.95 |
| 1 | SparkFun BabyBuck 5 V, COM-21256 | [SparkFun](https://www.sparkfun.com/products/21256), not re-checked | $5.95 |
| 1 | Pololu Mini Pushbutton Power Switch LV, item 2808 | [Pololu](https://www.pololu.com/product/2808), not re-checked | $4.95 |
| 1 | USB-C PD trigger/sink board, 12 V or 15 V | [Amazon search](https://www.amazon.com/s?k=USB-C+PD+trigger+board+12V+15V) | About $8 est. |
| 1 | USB-C PD charger, 45 W or more, and a 12 V USB-C PD car charger | [Amazon search](https://www.amazon.com/s?k=USB-C+PD+car+charger+65W) | About $20 each est. |
| - | 20 AWG silicone wire, red and black; inline blade fuse holders and fuses | [Amazon search](https://www.amazon.com/s?k=20+AWG+silicone+wire+red+black) | About $15 est. |

## 4. Radios and antennas

| Qty | Part | Where | Price |
|---|---|---|---|
| 1 | SparkFun GNSS breakout MAX-M10S, GPS-18037 | [SparkFun](https://www.sparkfun.com/sparkfun-gnss-receiver-breakout-max-m10s-qwiic.html) · [Amazon search](https://www.amazon.com/s?k=SparkFun+MAX-M10S+GNSS+breakout) | $45.95 at SparkFun |
| 1 | GPS antenna, Taoglas AGGP.25F.07.0060A | [DigiKey](https://www.digikey.com/en/products/detail/taoglas-limited/AGGP-25F-07-0060A/3083243) | About $18 |
| 1 | U.FL to SMA male lead, 100 to 150 mm | [Amazon search](https://www.amazon.com/s?k=U.FL+IPEX+to+SMA+male+pigtail+15cm) | About $7 est. |
| 1 | RTL-SDR Blog V4, dongle only | [Amazon search](https://www.amazon.com/s?k=RTL-SDR+Blog+V4+dongle) · [RTL-SDR Blog store](https://www.rtl-sdr.com/buy-rtl-sdr-dvb-t-dongles/) | $29.95 list. Buy only from the RTL-SDR Blog store on Amazon; copies are common |
| 1 | SMA bulkhead to MCX or SMA lead for the SDR port | [Amazon search](https://www.amazon.com/s?k=SMA+female+bulkhead+pigtail+15cm) | About $7 est. |
| 2 | Wi-Fi antenna, Taoglas FXP830.07.0100C (or the MHF4 version) | [DigiKey](https://www.digikey.com/en/products/detail/taoglas-limited/FXP830-07-0100C/2690267) | About $3.60 each. Wait for the Q6A connector type |
| 1 | Seeed XIAO nRF52840 & Wio-SX1262 kit (LoRa) | [Amazon search](https://www.amazon.com/s?k=Seeed+XIAO+nRF52840+Wio-SX1262+kit+Meshtastic) · Seeed store | $13.49 list |
| 1 | LoRa antenna, Taoglas FXP890.07.0100C | DigiKey, search the part number | About $8 est. |

## 5. Small boards

| Qty | Part | Where | Price |
|---|---|---|---|
| 1 | Adafruit CH334F USB hub breakout, 5997 | [Adafruit](https://www.adafruit.com/product/5997), not re-checked | About $6 |
| 1 | SparkFun Qwiic Mux TCA9548A, BOB-16784 | [SparkFun](https://www.sparkfun.com/products/16784), not re-checked | $6.95 |
| 1 | DS3231 clock breakout | [Amazon search](https://www.amazon.com/s?k=DS3231+RTC+module) | About $8 est. |
| 4 | TPS22918 load switch on SOT-23-6 adapter (GPS, SDR, LoRa, spare) | DigiKey | About $1 each est. |
| 1 | PAM8302 amplifier and small 8 ohm speaker | [Amazon search](https://www.amazon.com/s?k=PAM8302+amplifier+8+ohm+speaker) | About $9 est. |
| 1 | DRV5032 Hall switch and small magnet (lid sensor) | DigiKey | About $3 est. |

## 6. Case hardware

Counts are from the model as saved and may change by one or two when the print files are exported.

| Qty | Part | Where |
|---|---|---|
| 30 | M2.5 heat-set inserts | [Amazon search](https://www.amazon.com/s?k=M2.5+heat+set+inserts+brass) |
| 14 | M2.5 frame screws, stainless | [Amazon search](https://www.amazon.com/s?k=M2.5+stainless+screw+assortment) |
| 12 | M2.5 x 6 screws | Same assortment |
| 8 | M2 heat-set inserts and M2 x 5 flat-head screws (screen bezel) | [Amazon search](https://www.amazon.com/s?k=M2+heat+set+inserts+brass) · [screws](https://www.amazon.com/s?k=M2+x+5mm+flat+head+stainless+screws) |
| 2 | M12 x 1.5 screw-in pressure vent, opening at or below 5 kPa | Not chosen yet; a specific part is needed |
| 1 | Compression spring, about 5.5 mm OD, 0.8 mm wire, 34 mm free length | [Amazon search](https://www.amazon.com/s?k=compression+spring+assortment+stainless); size is a guess |
| 2 | 1.6 mm stainless pins (latch hooks) | [Amazon search](https://www.amazon.com/s?k=1.6mm+stainless+dowel+pin) |
| - | Neutral-cure silicone sealant; structural adhesive for the wall strips | [Amazon search](https://www.amazon.com/s?k=neutral+cure+silicone+sealant+electronics) |
| - | Closed-cell foam sheet, 2 to 3 mm (pack pads) | [Amazon search](https://www.amazon.com/s?k=closed+cell+foam+sheet+adhesive+3mm) |
| - | Fine stainless mesh (vent screens); rubber grommets, 7 and 8 mm | [Amazon search](https://www.amazon.com/s?k=stainless+steel+mesh+sheet+fine) · [grommets](https://www.amazon.com/s?k=rubber+grommet+assortment) |
| - | Anti-shatter screen film, 8 inch | [Amazon search](https://www.amazon.com/s?k=anti+shatter+screen+protector+film+8+inch+tablet+universal) |
| - | Paracord for the handle | [Amazon search](https://www.amazon.com/s?k=550+paracord+olive+drab) |

## 7. Printing and metal

| Qty | Part | Where | Price |
|---|---|---|---|
| 3 spools | Polymaker PolyMax PC-FR, 1.75 mm, black | [Polymaker shop](https://shop.polymaker.com/products/polymax-pc-fr) · [Amazon search](https://www.amazon.com/s?k=Polymaker+PolyMax+PC-FR+1.75mm) | $54.99 each. Being discontinued |
| 1 spool | TPU 95A, black | [Amazon search](https://www.amazon.com/s?k=Polymaker+PolyFlex+TPU95+1.75mm+black) | About $30 est. |
| 1 set | Laser-cut 304 stainless: one sheet about 310 x 180 mm in 1 mm, one about 72 x 31 mm in 3 mm | Online cutting service; cutting files to be exported from the model | Quote |

## 8. Not chosen yet

| Item | What decides it |
|---|---|
| Friction hinges | Lid weight and hinge position; not drawn |
| Port sockets: USB-C, USB-A, 3.5 mm 4-pole jack | Gallery depth in the final model |
| Display adapter board, backlight driver, power board | Winstar's answers and the bench work |
| Dock contact board and the vehicle mount | Next piece of work |
| Real pressure vents | A rated part that opens at or below 5 kPa |

## 9. Sources read

- Winstar WF80GSYAUMNG0 product page; Unisystem listing (which shows 300 cd/m², in conflict with Winstar's 900).
- DSI IKB89 page on dsi-keyboards.com: $72.50, in stock, 220 x 110 x 9 mm, IP68.
- Seeed data sheet for kit 102010710: $13.49, 8 x 22 x 23 mm.
- SparkFun GPS-18037 page: $45.95, in stock.
- Polymaker PolyMax PC-FR shop page and wiki (discontinuation notice).
- Galaxus and CompSource listings for the FZ-VNPM11AU stylus: 140 x 9 mm, 20 g.
- RTL-SDR Blog store page; Avnet and data sheet pages for the RRC2020; RRC MC20 data sheet.
