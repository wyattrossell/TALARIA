# TALARIA-8 MK I: build list with purchase links

Date: 28 December 2026. This is the complete purchase list for the laptop and the vehicle cradle. It follows the case model as saved on 27 December and **supersedes `BOM.md` where they differ**. `BOM.md`, `HARDWARE_MAP.md` and the build sheet have not been revised yet.

Nothing here has been ordered. The design is cleared only for an unpowered fit, latch, hinge and drop trial; it is not cleared for battery packs, power or vehicle use.

**Print materials.** PLA for fit checks only; ASA and TPU for the next iteration (unpowered trials only, ASA is not flame retardant); PC-FR and TPU for the final.

**Buy now or wait.** Rows marked WAIT depend on a test print, a measurement or a vendor answer; everything else can be bought now.

**About the Amazon links.** Amazon blocks automated reading, so no Amazon listing below has been opened or checked. Each Amazon link is a **search link** for the part; pick a listing, then confirm the part number, size and seller on the page before paying. Links to other sellers were read on 27 December unless marked.

## Decisions this list is built on

- Processor board: Radxa Dragon Q6A, 8 GB.
- Cooling: Radxa Armor Case 7056A (passive) with a small 5 V blower; the copper fan case is out of stock.
- Lid opens a full 180 degrees; no lid stop.
- Screen: HOTHMI TFT-H080A11HDIFT4C30 (ordered 29 Dec); was Winstar WF80GSYAUMNG0, 8 inch, 800 x 1280, capacitive touch, 900 nits (per Winstar).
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
| 1 | Radxa Armor Case 7056A (passive; top and bottom covers, both used) | [Radxa page](https://radxa.com/products/accessories/armor-case-7056a) · [Amazon search](https://www.amazon.com/s?k=Radxa+Armor+Case+7056A) | Not priced. Measure both covers on arrival; sellers disagree on the bottom cover's thickness |
| 1 | 5 V blower, 30 x 30 x 10 mm (3010), low-noise type | [Amazon search](https://www.amazon.com/s?k=3010+blower+fan+5V+30x30x10+quiet) | About $6 est. Runs only when hot |
| 1 | 256 GB (or larger) M.2 2230 NVMe drive | [Amazon search](https://www.amazon.com/s?k=M.2+2230+NVMe+SSD+256GB) | About $35 est. |
| 1 | Radxa Display 8 HD (bench bring-up only) | [Amazon search](https://www.amazon.com/s?k=Radxa+Display+8+HD) | About $45 est. |
| 1 | Coin cell with 2-pin 1.25 mm lead (Q6A clock) | [Amazon search](https://www.amazon.com/s?k=CR2032+battery+with+1.25mm+2+pin+connector+RTC) | About $6 est. |
| 1 | USB-A to USB-A cable (recovery mode) | [Amazon search](https://www.amazon.com/s?k=USB+3.0+A+to+A+cable) | About $7 est. |
| 1 | 3.3 V USB serial adapter | [Amazon search](https://www.amazon.com/s?k=USB+to+TTL+serial+adapter+3.3V+FT232) | About $8 est. |

## 2. Screen, keyboard, stylus

| Qty | Part | Where | Price |
|---|---|---|---|
| 1 | Screen: HOTHMI TFT-H080A11HDIFT4C30, 8 in, 800 x 1280, 4-lane MIPI DSI, aTouch capacitive, optical bonding, 450 cd/m2, 124.6 x 194.1 x 4.7 mm | [HOTHMI](https://www.hothmi.com/product/8-mipi-dsi-display-capacitive-touch-screen/) | $55 to $78. ORDERED 29 Dec. Replaces the Winstar WF80GSYAUMNG0, which could not be bought. Driver IC JD9365; needs an adapter board with a 22.5 to 27.2 V, 75 mA backlight driver |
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
| 40 | M2.5 heat-set inserts (30 case, 8 lid pads and bumpers, 2 port cover pivots) | [Amazon search](https://www.amazon.com/s?k=M2.5+heat+set+inserts+brass) |
| 14 | M2.5 frame screws, stainless | [Amazon search](https://www.amazon.com/s?k=M2.5+stainless+screw+assortment) |
| 12 | M2.5 x 6 screws | Same assortment |
| 11 | M2 heat-set inserts and M2 x 5 flat-head screws (screen bezel) | [Amazon search](https://www.amazon.com/s?k=M2+heat+set+inserts+brass) · [screws](https://www.amazon.com/s?k=M2+x+5mm+flat+head+stainless+screws) |
| 2 | M12 x 1.5 screw-in pressure vent, opening at or below 5 kPa. WAIT | Not chosen yet; a specific rated part is needed before packs go in |
| 1 | Compression spring, about 5.5 mm OD, 0.8 mm wire, 34 mm free length | [Amazon search](https://www.amazon.com/s?k=compression+spring+assortment+stainless); size is a guess |
| 2 | 1.6 mm stainless pins (latch hooks) | [Amazon search](https://www.amazon.com/s?k=1.6mm+stainless+dowel+pin) |
| - | Neutral-cure silicone sealant; structural adhesive for the wall strips | [Amazon search](https://www.amazon.com/s?k=neutral+cure+silicone+sealant+electronics) |
| - | Closed-cell foam sheet, 2 to 3 mm (pack pads) | [Amazon search](https://www.amazon.com/s?k=closed+cell+foam+sheet+adhesive+3mm) |
| - | Fine stainless mesh (vent screens); rubber grommets, 7 and 8 mm | [Amazon search](https://www.amazon.com/s?k=stainless+steel+mesh+sheet+fine) · [grommets](https://www.amazon.com/s?k=rubber+grommet+assortment) |
| - | Anti-shatter screen film, 8 inch | [Amazon search](https://www.amazon.com/s?k=anti+shatter+screen+protector+film+8+inch+tablet+universal) |
| 11 | Dock contact studs: M2 x 8 pan-head screws, nickel-plated brass, with M2 brass nuts | [Amazon search](https://www.amazon.com/s?k=M2+x+8mm+brass+pan+head+screw+nickel+plated) · [Amazon search](https://www.amazon.com/s?k=M2+brass+hex+nut) |
| 11 | M2 sealing washers (fibre or silicone, about 0.5 mm) | [Amazon search](https://www.amazon.com/s?k=M2+silicone+sealing+washer) |
| - | Electronics potting compound (pad boards, stud heads inside) | [Amazon search](https://www.amazon.com/s?k=electronics+potting+compound+silicone+two+part) |
| - | 0.5 mm FR4 sheet (pack connector shims) | [Amazon search](https://www.amazon.com/s?k=FR4+sheet+0.5mm) |
| - | Silicone foam sheet, 3 mm (connector keepers); foam edge tape (screen) | [Amazon search](https://www.amazon.com/s?k=silicone+foam+sheet+3mm+adhesive) |
| 2 | Hinge torque insert, Reell TI-320-0.50-02 (0.50 N-m, knurled adapter for plastics), one per side. WAIT for the hinge test slice before buying more than two | [Reell TI-320](https://reell.com/products/friction-hinges/ti-320-torque-insert); ask Reell for a sample or distributor, single-unit seller not confirmed |
| 2 + 6 | M2.5 x 12 (2) and M2.5 x 8 (6) screws, with 8 M2.5 washers (lid rear pads and front bumpers) | Same assortment as the frame screws |
| - | Braided cable sleeve, 4 to 6 mm, and flame-retardant silicone sealant (hinge cable runs and exits) | [Amazon search](https://www.amazon.com/s?k=braided+cable+sleeving+4mm) · [Amazon search](https://www.amazon.com/s?k=flame+retardant+silicone+sealant+UL94) |
| 2 | M2 x 8 thread-forming pan-head screws (hinge end caps) | [Amazon search](https://www.amazon.com/s?k=M2+x+8mm+thread+forming+screw+pan+head+plastic) |
| - | Slow-cure epoxy (hinge inserts) and flexible adhesive (TPU corner pads) | [Amazon search](https://www.amazon.com/s?k=JB+Weld+plastic+bonder+epoxy) |
| 2 | Dowel pin, 4 x 20 mm, stainless (hinge pins) | [Amazon search](https://www.amazon.com/s?k=4mm+x+20mm+stainless+dowel+pin) |
| 1 each | Port sockets on short leads: USB-C panel socket, USB-A panel socket, 3.5 mm 4-pole (TRRS) panel jack. WAIT: measure against the port gallery | [Amazon search](https://www.amazon.com/s?k=USB-C+panel+mount+socket+short+cable) · [Amazon search](https://www.amazon.com/s?k=USB+A+panel+mount+socket+short+cable) · [Amazon search](https://www.amazon.com/s?k=3.5mm+TRRS+panel+mount+jack) |
| 2 | Port cover pivots: M2.5 low-head shoulder screws, 4 mm shoulder 3 mm long, into 2 more M2.5 heat-set inserts | [Amazon search](https://www.amazon.com/s?k=M2.5+shoulder+screw+4mm+shoulder+3mm) |
| 1 | Flame-rated silicone foam strip, adhesive-backed, about 29 x 4 x 10 mm (air dam in front of the Armor Case) | Cut from the silicone foam sheet above |
| 4 | M2.5 x 12 button-head screws with a nylon locking patch, each on an M2.5 stainless flat washer: Armor Case bolted up through the tub floor. Tighten to about 0.1 N-m, then fill each counterbore over the head with neutral-cure silicone. No liquid thread-locker: it cracks polycarbonate and ASA. MEASURE the board's hole pattern and the top cover's thread depth first (keep 1 mm of thread spare) | [Amazon search](https://www.amazon.com/s?k=M2.5+x+12mm+button+head+screw+nylon+patch) · [Amazon search](https://www.amazon.com/s?k=M2.5+stainless+flat+washer) |
| 1 | M2 x 14 countersunk screw and M2 nut (blower) | [Amazon search](https://www.amazon.com/s?k=M2+x+14mm+countersunk+screw) |
| 2 | 10k NTC bead thermistors (pack bay wall sensors), thermal epoxy, polyimide tape | [Amazon search](https://www.amazon.com/s?k=10k+NTC+thermistor+bead+3mm) · [Amazon search](https://www.amazon.com/s?k=thermal+epoxy+adhesive) · [Amazon search](https://www.amazon.com/s?k=polyimide+tape+10mm) |
| - | Aluminium foil tape (pack bay walls beside the Armor Case); lap polyimide tape over both ends of each foil strip | [Amazon search](https://www.amazon.com/s?k=aluminum+foil+tape) |
| 1 | Conformal coating for the Q6A: MG Chemicals 419D acrylic (55 mL bottle or aerosol), peelable mask or polyimide tape, 365 nm UV torch, 99% isopropyl alcohol | [Amazon search](https://www.amazon.com/s?k=MG+Chemicals+419D+conformal+coating) · [Amazon search](https://www.amazon.com/s?k=365nm+UV+flashlight) |
| 2 | HOTHMI 30-pin FPC connector for the screen (adapter board) | [HOTHMI add-on](https://www.hothmi.com/product/8-mipi-dsi-display-capacitive-touch-screen/) |
| - | Screen mounting: 0.4 mm double-sided VHB-type foam tape, 4 mm wide, about 0.5 m (lens to ledge; none on the ribbon end); 1.0 mm soft compressible foam gasket tape (bezel to lens, squeezed about 0.25 mm); 1.0 mm soft foam sheet, 156 x 111 mm with one corner cut away over the ribbon route (behind the screen). Nine TPU coax keepers are printed. | [Amazon search](https://www.amazon.com/s?k=3M+VHB+tape+4mm+wide+0.4mm) · [Amazon search](https://www.amazon.com/s?k=soft+foam+gasket+tape+1mm+adhesive) |
| - | Paracord for the handle | [Amazon search](https://www.amazon.com/s?k=550+paracord+olive+drab) |

## 7. Printing and metal

| Qty | Part | Where | Price |
|---|---|---|---|
| 3 spools | Polymaker PolyMax PC-FR, 1.75 mm, black | [Polymaker shop](https://shop.polymaker.com/products/polymax-pc-fr) · [Amazon search](https://www.amazon.com/s?k=Polymaker+PolyMax+PC-FR+1.75mm) | $54.99 each. Being discontinued |
| 1 spool | TPU 95A, black | [Amazon search](https://www.amazon.com/s?k=Polymaker+PolyFlex+TPU95+1.75mm+black) | About $30 est. |
| 1 set | Laser-cut 304 stainless for the laptop and the cradle | See section 8 | Quote |

## 8. Vehicle cradle

Draft, not cleared for power or vehicle use. Counts follow the model as saved on 27 Dec and may change with the last drawing pass.

### 8a. Metal to have cut (304 stainless)

Upload the DXF files in `TALARIA-8 steel cutting files.zip` to [SendCutSend](https://sendcutsend.com/materials/stainless-steel-304/) (or [OSH Cut](https://www.oshcut.com/)). All parts are 304 stainless, drawn in millimetres, one part per file, with thickness and quantity in each file name. The zip's order sheet lists every file. This table covers the laptop's steel as well as the cradle's.

| Qty | Part | Stock thickness | Outline, about | Notes |
|---|---|---|---|---|
| 1 | Mounting plate | 6.35 mm | 170 x 216 mm | Four holes tapped M5 (AMPS), four tapped M4 (VESA 75), four M5 and four M4 clearance holes countersunk from the underside. Add tapping and countersinking in the service's app, or do them by hand |
| 2 | Latch plate | 6.35 mm | 21 x 40 mm | Deburr all edges |
| 2 | Latch bracket plate | 3.18 mm | 22 x 50 mm | Welded to the mounting plate by a qualified welder |
| 2 | Upper tongue | 3.18 mm | 30 x 22 mm | Middle hole tapped M3 |
| 2 | Lower tongue | 2.54 mm | 30 x 20 mm | |
| 2 each | Front shim pad | 0.76, 1.22, 1.52 mm | 17 x 15 mm | Pick one pair at assembly |
| 2 | Laptop pack floor sheet (left, right) | 0.76 mm | 89 x 149 mm | |
| 2 | Laptop inner pack wall strip with tabs | 0.76 mm | 148 x 22 mm | |
| 2 | Laptop outer pack wall strip | 0.76 mm | 116 x 21 mm | |
| 2 | Laptop lanyard backing strap (left, right) | 0.76 mm | 24 x 23 mm | |
| 1 | Laptop frame front stiffener | 0.76 mm | 124 x 10.5 mm | |
| 4 | Laptop rear socket liner blank | 0.76 mm | 19.6 x 6.5 mm | Trim to 4.0 mm deep |
| 2 | Laptop front socket liner blank | 0.76 mm | 23.6 x 6.5 mm | Trim to 6.0 mm deep |
| 1 | Laptop lid latch bolt | 3.18 mm | 66 x 10 mm | |
| 2 | Laptop lid latch hook | 3.18 mm | 8 x 18 mm | 1.6 mm cross-pin hole; drill by hand if the service rejects it |

Welding: the two bracket plates are welded to the mounting plate. Use a local welding shop if you do not TIG weld stainless.

### 8b. Bought metal parts

| Qty | Part | Where |
|---|---|---|
| 1 | Dowel pin, 5 x 28 mm, stainless (latch pivot) | [Amazon search](https://www.amazon.com/s?k=5mm+x+28mm+stainless+dowel+pin) |
| 1 | Dowel pin, 4 x 28 mm, stainless (latch stop) | [Amazon search](https://www.amazon.com/s?k=4mm+x+28mm+stainless+dowel+pin) |
| 4 | Stainless sleeve, 7 mm OD, 4.3 mm bore, cut to about 38 mm | [Amazon search](https://www.amazon.com/s?k=stainless+steel+tube+7mm+OD+4.5mm+ID); file to length |
| 4 | M4 x 60 flat-head screws, stainless, with M4 nyloc nuts | [Amazon search](https://www.amazon.com/s?k=M4+x+60mm+flat+head+stainless+screw) · [Amazon search](https://www.amazon.com/s?k=M4+nyloc+nut+stainless) |
| 4 | M5 x 30 flat-head screws, stainless, with M5 nyloc nuts | [Amazon search](https://www.amazon.com/s?k=M5+x+30mm+flat+head+stainless+screw) · [Amazon search](https://www.amazon.com/s?k=M5+nyloc+nut+stainless) |
| 2 | M3 x 16 screws (tongue caps) | [Amazon search](https://www.amazon.com/s?k=M3+x+16mm+stainless+screw) |
| 2 | Compression springs for the latch. WAIT | [Amazon search](https://www.amazon.com/s?k=compression+spring+assortment+stainless); size and force are not settled |
| 12 | M3 heat-set inserts and M3 x 8 screws (cover; buy a pack, count is a guess) | [Amazon search](https://www.amazon.com/s?k=M3+heat+set+inserts+brass) |
| 1 | Mount: VESA 75 pedestal or arm rated for at least 6 kg, or an AMPS base | [Amazon search](https://www.amazon.com/s?k=RAM+mount+VESA+75+plate); VESA is the stronger pattern |

### 8c. Electronics inside the cradle

| Qty | Part | Where | Notes |
|---|---|---|---|
| 1 | Cigarette-lighter plug lead, fused, 16 AWG, about 2 m | [Amazon search](https://www.amazon.com/s?k=fused+cigarette+lighter+plug+16+AWG+pigtail) | Fit a 5 A fuse in the plug as well |
| 1 | ATO/ATC blade fuse holder, sealed, panel or inline type. WAIT: measure | [Amazon search](https://www.amazon.com/s?k=ATO+ATC+blade+fuse+holder+waterproof) | Must fit a 24 x 9 x 20 mm space; measure before buying |
| 1 pack | ATO/ATC blade fuses, 5 A | [Amazon search](https://www.amazon.com/s?k=ATC+blade+fuse+5+amp) | One fitted, one spare |
| 1 | Small blade fuse puller | [Amazon search](https://www.amazon.com/s?k=blade+fuse+puller) | A printed one is drawn too |
| 1 | 12 V automotive surge protector or TVS diode (SMBJ18A class) | [Amazon search](https://www.amazon.com/s?k=SMBJ18A+TVS+diode) | Not designed yet |
| 1 | 12 V to 5 V buck converter, 3 A or more | [Amazon search](https://www.amazon.com/s?k=12V+to+5V+3A+buck+converter+module) | Powers the hub and its four sockets |
| 1 | USB 2.0 four-port hub board. WAIT: measure | [Amazon search](https://www.amazon.com/s?k=USB+2.0+hub+board+4+port+module) | Board must fit the rear pocket; measure before buying |
| 4 | USB-A panel socket, rear face | [Amazon search](https://www.amazon.com/s?k=USB+A+female+panel+mount+socket+solder) | |
| 11 | Spring (pogo) pins, about 1.5 mm, rated 3 A or more each, sealed type. WAIT | [Amazon search](https://www.amazon.com/s?k=pogo+pin+3A+spring+loaded+contact) | Rating matters more than size; the block is redrawn to the pin you buy |
| 1 | Protoboard or small custom board for the pin block | [Amazon search](https://www.amazon.com/s?k=double+sided+prototype+board+FR4) | |
| - | 16 AWG and 22 AWG silicone wire, heat-shrink, braided sleeve | [Amazon search](https://www.amazon.com/s?k=16+AWG+silicone+wire+red+black) | |

### 8d. For the laptop's side of the dock

| Qty | Part | Notes |
|---|---|---|
| 1 | Schottky or ideal-diode on the 12 V studs | Blocks the packs from feeding the studs |
| 1 | Small fuse or resettable fuse on the 12 V studs | |
| 3 | ESD protection on D+, D- and ID | |

These belong on the power board, which is not designed yet.

## 9. Not chosen yet

| Item | What decides it |
|---|---|
| A single-unit source for the Reell TI-320 | Reell's reply |
| Display adapter board, backlight driver, power board | Winstar's answers and the bench work |
| Latch springs, pogo pin part, fuse holder part | Bench trial of the printed cradle |
| Real pressure vents | A rated part that opens at or below 5 kPa |

## 10. Sources read

- Winstar WF80GSYAUMNG0 product page; Unisystem listing (which shows 300 cd/m², in conflict with Winstar's 900).
- DSI IKB89 page on dsi-keyboards.com: $72.50, in stock, 220 x 110 x 9 mm, IP68.
- Seeed data sheet for kit 102010710: $13.49, 8 x 22 x 23 mm.
- SparkFun GPS-18037 page: $45.95, in stock.
- Polymaker PolyMax PC-FR shop page and wiki (discontinuation notice).
- Galaxus and CompSource listings for the FZ-VNPM11AU stylus: 140 x 9 mm, 20 g.
- RTL-SDR Blog store page; Avnet and data sheet pages for the RRC2020; RRC MC20 data sheet.
