import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak)
from reportlab.graphics.shapes import Drawing, Rect, String, Polygon, Line, Circle, PolyLine

out = sys.argv[1]
REV = "Revision 8, 24 December 2026"

OLIVE = colors.HexColor("#5B6236")
OLIVE_D = colors.HexColor("#3A4022")
INK = colors.HexColor("#1F1F1D")
GREY = colors.HexColor("#5E5E5E")
LIGHT = colors.HexColor("#F4F4F1")
TEAL = colors.HexColor("#CFE9DF")
TEAL_D = colors.HexColor("#0F6E56")
PURP = colors.HexColor("#E3E1FA")
PURP_D = colors.HexColor("#534AB7")

ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Title"], fontName="Helvetica-Bold", fontSize=20,
                    leading=24, textColor=INK, alignment=0, spaceAfter=2)
SUB = ParagraphStyle("SUB", parent=ss["Normal"], fontSize=10, leading=13, textColor=GREY,
                     spaceAfter=10)
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=13,
                    leading=16, textColor=OLIVE_D, spaceBefore=12, spaceAfter=5)
P = ParagraphStyle("P", parent=ss["Normal"], fontSize=9.5, leading=13, textColor=INK)
SM = ParagraphStyle("SM", parent=P, fontSize=8.5, leading=11.5)
SMG = ParagraphStyle("SMG", parent=SM, textColor=GREY)
TH = ParagraphStyle("TH", parent=SM, fontName="Helvetica-Bold", textColor=colors.white)
B = ParagraphStyle("B", parent=P, leftIndent=12, bulletIndent=0, spaceAfter=2.5)


def link(url, text):
    return '<link href="%s" color="#185FA5"><u>%s</u></link>' % (url, text)


def table(rows, widths):
    data = []
    for i, r in enumerate(rows):
        st = TH if i == 0 else SM
        data.append([Paragraph(str(c), st) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#D1D1D1")),
        ("BACKGROUND", (0, 0), (-1, 0), OLIVE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ]))
    return t


def bullets(items):
    return [Paragraph(x, B, bulletText="\u2022") for x in items]


def todo(items):
    rows = [[Paragraph("[&nbsp;&nbsp;]", SM), Paragraph(x, SM)] for x in items]
    t = Table(rows, colWidths=[22, 490])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
                           ("LEFTPADDING", (0, 0), (-1, -1), 2)]))
    return t


story = []
story.append(Paragraph("TALARIA-8 MK I build sheet", H1))
story.append(Paragraph("Running parts list and to-dos. %s. Figures marked (est.) are estimates "
                       "until parts are measured." % REV, SUB))

story.append(Paragraph("Changes in this revision", H2))
story += bullets([
    "Parts are now pinned to part numbers and sources. The full list, with what is locked and what is still waiting, is in docs/hardware/BOM.md.",
    "Prototyping is split into three phases. Phase A (board, bench screen, GPS, LoRa, SDR and breakout boards) can be ordered now, for roughly $480. Phase B is the power bench, roughly $810. Phase C is the custom boards and final parts, which wait on vendor answers.",
    "The I2C multiplexer moves to address 0x73. The LED dimmer chip answers on 0x70 at power-up, which was the multiplexer's address. Found by the OS review and confirmed in the maker's datasheet.",
    "SDR fixed as the RTL-SDR Blog V4, with the V3 as a substitute. Storage fixed as an NVMe drive for the prototype. A second clock chip (DS3231) is fitted on the prototype.",
    "Revision 7 changes (load switches, 1.5 MHz chargers, 11.8 V supervisor, backlight driver, lid sensor, heat path, antenna plan) are carried forward.",
])

story.append(Paragraph("Locked-in decisions", H2))
story.append(table([
    ["Area", "Decision"],
    ["Purpose", "Replace the Panasonic FZ-M1. Touch-screen clamshell. The QMX radio stays outside the case and connects by USB or through the dock."],
    ["Board", "Radxa Dragon Q6A (Qualcomm QCS6490, ARM64), 8 GB RAM, with a low-profile heatsink."],
    ["Screen", "Winstar WF80GSYAUMNG0: 8 inch, 800x1280, 900 cd/m2, capacitive touch over I2C, 4-lane MIPI DSI, bare panel with no control board, 123.74 x 192.08 x 7.95 mm. Used rotated to landscape. The Radxa Display 8 HD (same size, resolution and interface) is the bench screen."],
    ["Input", "CNKHTECH KH-SK59-197 sealed silicone keyboard: 59 backlit keys, USB, 197 x 137 mm, IP67 on the front. No touchpad. No knobs."],
    ["Audio", "The board's own combined microphone and headphone jack, brought to the case wall. One small internal speaker on a mono amplifier that the OS switches on and off."],
    ["GPS", "u-blox MAX-M10S on the board's second serial port (header pins 23 and 24), with its time pulse on pin 7. Power through a load switch; its backup supply stays fed so it restarts quickly."],
    ["LoRa mesh radio", "Built-in RAK4631-class module (nRF52840 with SX1262, 915 MHz) on an internal USB port with an external antenna connector. It runs Meshtastic or MeshCore and is re-flashed from the computer, which can pulse its reset line to enter the bootloader. Power through a load switch on a supply that is off whenever the computer is off. Must be the RAK4631, not the RAK4631-R."],
    ["SDR", "Built-in receive-only RTL-SDR Blog V4 (RTL2832U chip; the V3 is an accepted substitute) on the internal hub with an external antenna connector. Power through a load switch; off when not in use."],
    ["Radio toggles", "Switched from the OS, and off means unpowered. GPS, LoRa and SDR each have a load switch. Wi-Fi and Bluetooth share one module with a power switch already on the board. No hardware kill switches."],
    ["Batteries", "Internal pack: 3 cells in series (3S1P, about 54 Wh). Hot-swap tray: 9 cells (3S3P, about 162 Wh). All 21700 lithium-ion. The bay also accepts 3-cell and 6-cell sleds."],
    ["Tray access", "Tray drops out of the bottom on a latch. Each pack has its own pack manager and charger."],
    ["Fuel gauge", "TI BQ40Z50-R2 pack manager on each pack: fuel gauge, protection and cell balancing in one chip, read by the OS over SMBus. It stays with the pack, so a swapped-in sled reports its own charge."],
    ["Pack data bus", "Header pins 3 and 5 at 100 kHz. A TCA9548A multiplexer at address 0x73 gives the internal pack, the tray charger and the tray gauge their own branches, so pulling the tray cannot lock the bus. A 16-bit I/O expander on the same bus reads the status lines."],
    ["Charging input", "One 12 V DC input on a locking connector (Anderson Powerpole class). Works from 10 to 16 V. Fuse, reverse-polarity protection, surge clamp and a common-mode choke on the input."],
    ["Charge sources", "Wall: 12 V power brick. Vehicle: fused outlet cable. Solar: through a 12 V charge controller."],
    ["Chargers", "TI BQ25798 buck-boost charger for each pack (3.6 to 24 V input, up to 5 A). Switching at 1.5 MHz. With no OS running they charge at a safe default of 12.6 V and 1 A per pack. The OS raises the rate over I2C: full rate for wall and vehicle, low rate for solar."],
    ["Source protection", "A voltage supervisor stops both chargers when the 12 V source falls to about 11.8 V and lets them restart near 12.4 V, so a vehicle or station battery is not flattened. This works with the computer off."],
    ["Power path", "LTC4417 priority controller. Priority 1: 12 V DC input or dock. Priority 2: swap tray. Priority 3: internal pack."],
    ["12 V rail", "Pololu S13V25F12 buck-boost regulator after the controller feeds the board, the backlight driver and the peripheral supply."],
    ["Peripheral supply", "A separate 5 V supply for the hub, LoRa, SDR, speaker amplifier and keyboard backlight. It follows the board's 3.3 V rail, so it is off whenever the computer is off."],
    ["Storage", "256 GB M.2 2230 NVMe drive for the prototype. A Radxa UFS module remains an option for the final unit."],
    ["USB", "USB 3.1 port: the external USB-A socket, also used for recovery. USB 2.0 ports: keyboard, LoRa, and a small internal hub for the SDR and the dock contacts. The dock and the external socket never share a port."],
    ["Recovery and debug", "The recovery (EDL) button is reachable from outside through a plunger under the audio-jack cover. The serial console is on an internal 3-pin header (pins 8, 10 and ground)."],
    ["Lid sensor", "Hall-effect switch in the base and a magnet in the lid."],
    ["Lighting control", "Screen brightness from the board's backlight signal. Red status lights and keyboard backlight from an I2C dimmer chip."],
    ["Dock connector", "Spring-pin contacts on the underside of the deck carrying 12 V, ground, USB data and two identification contacts that tell the OS which dock it is on."],
    ["Size", "About 212 x 165 mm before bumpers and about 45 mm thick closed. The base is 15 mm deeper than the FZ-M1 with its iKey keyboard so the 9-cell tray and the radios both fit."],
    ["Shell material", "PA12-CF (carbon-fibre nylon) for the base and lid, finished in matte olive drab paint. Battery sleds in a flame-retardant filament."],
    ["Reinforcement", "No stiffening plates. The lid keeps a 1 mm pocket so a plate can be added if a flex test calls for it."],
    ["Heat path", "A 1.5 to 2 mm aluminium plate set into the base floor, joined to the processor by a thermal pad. The estimate for direct sun puts the shell at 60 to 70 C, so heat needs a way out. A thermistor on each pack stops charging when the cells are too hot or cold."],
    ["Antennas", "Wi-Fi and Bluetooth: two flexible antennas under the lid's TPU bumpers with the shell cut away behind them. GPS: patch antenna under a plain-plastic window. LoRa and SDR: external SMA connectors, kept away from the USB 3.1 port."],
    ["Exterior", "Military-radio look: olive drab, 45-degree chamfers, raised ribs, visible black screws in brass inserts, engraved data plate."],
    ["Protection", "TPU corner bumpers on base and lid. TPU port covers moulded into the bumpers or side rails."],
    ["Weather", "Light rain and dust: gasketed seams, gasketed tray door, covered ports and a vent membrane."],
    ["Carry", "Sling points on the hinge end. Threaded inserts on the underside for the dock."],
    ["Night use", "Backlit keyboard, dim red status lighting and a night mode in the OS."],
    ["Software", "HELIOS OS: a custom low-RAM Linux-based OS, developed with Claude Code in its own GitHub repository."],
], [88, 424]))

story.append(Paragraph("Planned accessory: vehicle dock", H2))
story += bullets([
    "Our own design, with attachment points for RAM and AMPS mounts.",
    "The deck drops in and latches. Spring pins connect power and USB with no cables to plug in.",
    "The dock takes fused 12 V from the vehicle, then powers and charges the deck.",
    "A vehicle-mounted radio plugs into the dock's USB port and stays connected when the deck is lifted out.",
    "The dock is a separate build. The deck only needs the connector and mounting inserts reserved now.",
])

story.append(Paragraph("Targets and estimates", H2))
story.append(table([
    ["Measure", "Value"],
    ["Runtime target", "12 hours on one charge"],
    ["Power draw, indoors (est.)", "About 6.5 to 7 W with the LoRa radio on and the SDR off"],
    ["Power draw, direct sun (est.)", "About 10 W with a 1,000-nit screen at full brightness"],
    ["Runtime, both packs (est.)", "About 28 hours indoors; about 19 hours in direct sun"],
    ["Runtime, swap tray alone (est.)", "About 21 hours indoors; about 14 hours in direct sun"],
    ["Full-rate charge (est.)", "About 65 to 70 W from 12 V (about 6 A); roughly 5 hours for both packs"],
    ["Weight (est.)", "About 1.75 kg with the 9-cell tray"],
], [170, 342]))

story.append(Paragraph("Parts list", H2))
story.append(Paragraph("Stage 1 is prototype phase A and can be ordered now. Stage 2 is the power bench and the final screen. Stage 3 is the case and keyboard. "
                       "Prices are as listed on 24 December 2026 and will change.", SMG))
story.append(Spacer(1, 5))
A = "https://"
story.append(table([
    ["Stage", "Part", "Qty", "Source", "Price"],
    ["1", "Radxa Dragon Q6A, 8 GB", "1",
     link(A + "radxa.com/products/dragon/q6a/", "Radxa product page") + " (sold through partners such as Arace)", "$95 to $169"],
    ["1", "Radxa Display 8 HD (bench and development screen)", "1",
     link(A + "shop.allnetchina.cn/products/radxa-display-8-hd", "AllNetChina") + "; " +
     link(A + "arace.tech/products/display-8-hd", "Arace") + " (out of stock when checked)", "$46.99"],
    ["1", "SparkFun MAX-M10S GPS breakout", "1",
     link(A + "www.sparkfun.com/sparkfun-gnss-receiver-breakout-max-m10s-qwiic.html", "SparkFun"), "$45.95"],
    ["1", "Active GPS antenna", "1", "Any", "To price"],
    ["1", "256 GB M.2 2230 NVMe drive", "1", "Any", "About $35 (est.)"],
    ["1", "USB-A to USB-A cable (for recovery) and a 3.3 V USB serial adapter (for the console)", "1 each", "Any", "To price"],
    ["1", "Coin cell with a 2-pin 1.25 mm lead for the board's clock", "1", "Radxa partners or any", "To price"],
    ["1", "Radxa Power PD 30W (USB-C, 12 V) for the bench", "1", "Radxa partners", "To price"],
    ["2", "12 V DC power brick, 6 to 8 A", "1", "Any", "To price"],
    ["1", "Low-profile heatsink for a Pi-size board", "1", "Any", "To price"],
    ["2", "Winstar WF80GSYAUMNG0 8 inch DSI touch panel (First Components part WF80-8001280GM#0SP3-FC)", "1 + 1 spare",
     link("https://first-components.com/it/wf80-8001280gm0sp3-fc", "First Components") + " (not orderable online when checked; ask about stock)", "EUR 85.10"],
    ["2", "ZIF connectors for the panel: 40-pin and 10-pin, 0.5 mm pitch", "2 each", "First Components or any", "About EUR 2 each"],
    ["2", "Display adapter board (our design): 39-pin 0.3 mm cable in, panel and touch connectors out, two-channel LED backlight driver (240 mA per channel)", "1", "Custom PCB", "About $15 in parts (est.)"],
    ["2", "Anti-glare film for an 8 inch screen", "1", "Any", "To price"],
    ["1", "Pololu S13V25F12 12 V regulator", "1",
     link(A + "www.pololu.com/product/4984", "Pololu"), "$18.95"],
    ["2", "LTC4417 controller chip (for our own board)", "2",
     link(A + "www.digikey.com/en/products/detail/analog-devices-inc/LTC4417IUF-PBF/3838535", "DigiKey"), "$12.19 each"],
    ["2", "DC1717B demo board (optional, for bench testing)", "1",
     link(A + "digikey.com/product-detail/en/linear-technology-analog-devices/DC1717A/DC1717A-ND/3973498", "DigiKey"), "$118.28"],
    ["2", "TI BQ25798EVM charger evaluation board (bench); BQ25798 chips for our board, one per pack",
     "1 board", link(A + "www.ti.com/tool/BQ25798EVM", "TI; sold by DigiKey"), "$186.25"],
    ["2", "21700 cells, 5,000 mAh class (Molicel P50B or higher capacity)", "12 + spares",
     link(A + "www.18650batterystore.com/products/molicel-21700-p50b-5000mah-50a-battery", "18650BatteryStore"), "$9.99 to $11.99 each"],
    ["2", "TI BQ40Z50EVM-561 pack manager evaluation board (bench); BQ40Z50-R2 chips for our pack boards", "1 board",
     link("https://www.digikey.com/en/products/detail/texas-instruments/BQ40Z50EVM-561/4996086", "DigiKey"), "$87.50"],
    ["2", "TI EV2400 interface adapter, to configure the pack managers", "1", "TI or a distributor", "About $250 (est.)"],
    ["1", "I2C multiplexer, TI TCA9548A (SparkFun BOB-16784 for the bench), set to 0x73", "1", link("https://www.sparkfun.com/products/14685","SparkFun"), "$6.95"],
    ["1", "DS3231 clock breakout", "1", "Any", "About $14 (est.)"],
    ["2", "16-bit I2C I/O expander, TI TCA9535", "1", "Any", "About $2 (est.)"],
    ["2", "Four-channel I2C LED dimmer, NXP PCA9633, with a transistor for the keyboard backlight", "1", "Any", "About $3 (est.)"],
    ["1", "Load switches, TI TPS22918, with SOT-23-6 adapter boards: LoRa, SDR, GPS and a spare", "4", "Any", "About $1 each (est.)"],
    ["1", "SparkFun BabyBuck 5 V regulator, COM-21256 (peripheral supply)", "1", link("https://www.sparkfun.com/sparkfun-babybuck-regulator-breakout-5v-ap63357.html","SparkFun"), "$5.95"],
    ["1", "Pololu Mini Pushbutton Power Switch LV, item 2808 (power-off test)", "1", link("https://www.pololu.com/product/2808","Pololu"), "$4.95"],
    ["2", "Voltage supervisor with hysteresis for the 11.8 V rule", "1", "Any", "About $2 (est.)"],
    ["2", "Micro-power 3 V regulator for the GPS backup supply", "1", "Any", "About $1 (est.)"],
    ["1", "Hall-effect switch, TI DRV5032, and a small magnet", "1", "Any", "About $3 (est.)"],
    ["2", "10 kilohm thermistors (103AT type) for the packs", "2 + 1 per spare sled", "Any", "To price"],
    ["2", "Powerpole connectors, fused vehicle outlet cable, inline fuses", "Set", "Any", "To price"],
    ["2", "Input protection: surge clamp diode, reverse-polarity MOSFET, common-mode choke", "Set", "Any", "To price"],
    ["1", "RAKwireless Mini Meshtastic Starter Kit US915: RAK19003 base, RAK4631 core, antennas", "1", link("https://store.rokland.com/products/rakwireless-mini-meshtastic-starter-kit-us915-rak19003-4631-sku-115093","Rokland"), "$31.97"],
    ["1", "PAM8302 mono amplifier breakout with shutdown pin, and a small 8 ohm speaker", "Set", "Any", "About $6 (est.)"],
    ["1", "RTL-SDR Blog V4 receiver (V3 accepted)", "1", "RTL-SDR Blog store or a reseller", "About $35 (est.)"],
    ["1", "Adafruit CH334F Mini 4-Port USB Hub Breakout, part 5997", "1", link("https://www.adafruit.com/product/5997","Adafruit"), "About $5 to $6.50"],
    ["2", "Flexible Wi-Fi antennas, two, with leads to suit the board's connectors", "2", "Any, once the connector type is known", "To price"],
    ["2", "Pure nickel strip, fish paper, ferrites, P-channel MOSFETs", "Set", "Any", "To price"],
    ["3", "CNKHTECH KH-SK59-197 sealed silicone keyboard", "1 + 1 spare", link("https://www.metal-keyboard.com/ProductDetail/131.html", "CNKHTECH") + " (price by quote)", "To quote"],
    ["3", "Hinges, tray contacts (about 6 per sled), tray latch, spring-pin dock connector", "Set", "Choose after measuring", "To price"],
    ["3", "Panel connectors: shielded USB-A extension, SMA for LoRa and SDR, Powerpole", "Set", "Any", "To price"],
    ["3", "Aluminium sheet, 1.5 to 2 mm, for the heat plate, and thermal pad", "1", "Any", "About $10 (est.)"],
    ["3", "Gasket cord, vent membrane, sling loops", "Set", "Any", "To price"],
    ["3", "PA12-CF filament, TPU 95A filament, flame-retardant filament", "As needed", "Any", "To price"],
    ["3", "Brass heat-set inserts, black socket-head screws, matte olive drab paint", "Set", "Any", "To price"],
], [34, 178, 50, 180, 70]))
story.append(Spacer(1, 4))
story.append(Paragraph("Removed since revision 1: IP2368 USB-C charger boards, USB-C PD trigger board, USB-C PD wall charger.", SMG))

story.append(Paragraph("To-dos", H2))
story.append(todo([
    "Done: the project repository is github.com/wyattrossell/TALARIA. Open items are tracked there as issues.",
    "Order the phase A parts (stage 1 in the list above).",
    "Bench test: boot the Q6A on Radxa OS and confirm the Display 8 HD shows an image, touch works and rotation to landscape works.",
    "Bench test: confirm GPS fix and time over the serial pins.",
    "Ask First Components (or Winstar) about stock and shipping to the United States for the WF80GSYAUMNG0. Download the datasheet for the pinout, backlight ratings and panel start-up code.",
    "Configure each BQ40Z50 with TI's software: cell chemistry, capacity and protection limits, then run a learning cycle.",
    "Design the display adapter board: panel connector to the Q6A's DSI connector, touch I2C lines, and an LED backlight driver with PWM dimming.",
    "Bring the panel up on the Q6A: device tree entry for the ILI9881C panel with Winstar's start-up code, the ILI2130 touch controller and the PWM backlight.",
    "Request a quote and drawing for the KH-SK59-197 keyboard: thickness, mounting method, key layout, backlight colour (red wanted), cable or internal connector.",
    "Recheck the closed thickness once the keyboard's depth is known. The stack allowed 6 to 7 mm; a deeper keyboard adds to the 45 mm target.",
    "Send the vendor questions in HARDWARE_REVIEW.md to Winstar, CNKHTECH and Radxa.",
    "Read page 31 of the Q6A schematic for the display connector pin order, and check the connector's touch and reset voltage levels.",
    "Bench test: does the Q6A start by itself when 12 V is applied, and what does it draw when shut down? The answer decides whether a full power-off circuit is added.",
    "Bench test: I2C on header pins 3 and 5 at 100 kHz through the board's level shifters, with the multiplexer and one gauge.",
    "Bench test: find the GPS breakout's time-pulse and backup-supply pads.",
    "Measure the Pololu regulator's switching frequency and check its harmonics against the QMX bands.",
    "Choose the backlight driver chip and confirm it dims smoothly to a very low level.",
    "Build a pogo-pin programming jig for the sleds so every pack, spares included, gets the same gauge image and its own calibration.",
    "Thermal test in sun with a printed test box before the case design is fixed.",
    "Measure and send (mm): screen outline, thickness, active-area offsets, cable exit and length; board height with heatsink and drive; actual cell diameter and length; each power board; GPS, LoRa and SDR boards and antennas.",
    "Send printer usable bed size and a test print of a 20 mm cube and a 22 mm hole for tolerances.",
    "Send the fiber laser working field size.",
    "Choose cells: Molicel P50B, or a higher-capacity cell if in stock.",
    "Decide: buy the DC1717B demo board or go straight to our own power board.",
    "Design the power board to HARDWARE_MAP.md: input protection and filter, LTC4417 with an 11.8 V input cutoff and 9.3 V pack thresholds, two BQ25798 chargers (10.5 kilohm PROG resistors), 11.8 V supervisor, regulator, 5 V peripheral supply, load switches, multiplexer, I/O expander, LED dimmer, fusing.",
    "Bench test: charge from the wall brick, a vehicle outlet and a solar charge controller, and check for noise on the QMX receiver.",
    "Order the phase B power bench parts once phase A boots.",
    "Choose hinges, then order stage 3 parts.",
    "Design the case: base, lid, tray bay, sleds, bumpers with port covers, gasket grooves, antenna connectors, sling points, dock connector and inserts.",
    "Design the vehicle dock after the deck's underside is fixed.",
    "Check airline limits before flying with any pack over 100 Wh.",
    "Run the Claude Code interview for the custom OS and approve the spec.",
    "Check the TALARIA name for trademark conflicts before selling or publishing under it.",
]))

story.append(Paragraph("Open decisions", H2))
story += bullets([
    "How the DSI signals cross the hinge: cable type and length, and whether the adapter board sits in the lid or the base.",
    "Fallback if the DSI panel cannot be brought up: Winstar WF80GSYFUMHGV, the HDMI version of the same glass, at 28 mm thick.",
    "Whether the 59-key layout has the arrow and function keys needed. If not, the OS supplies them through key layers and on-screen keys.",
    "Antennas: GPS behind a plain-plastic window or on its own external connector. Carbon-fibre nylon can weaken radio signals.",
    "Whether to add a fused 12 V output on the deck itself, or leave radio power to the dock.",
    "Full power-off circuit (a push-button controller that cuts the 12 V regulator): add it if the bench test shows a meaningful standby drain. Two header pins are held for it.",
    "A more accurate clock chip (DS3231 class) on the power board, if the OS needs the time held to one second for more than about a day offline.",
    "Display orientation (rotated 90 or 270 degrees) waits for Winstar's drawing showing which edge the cable leaves from.",
    "Hinge type and paint system.",
])

story.append(PageBreak())
story.append(Paragraph("Concept sketch", H2))
story.append(Paragraph("Not to scale and not yet updated: the base is now about 15 mm deeper, and the LoRa radio, SDR, hub, "
                       "speaker and dock connector are not placed. It will be redrawn once the parts are measured.", SMG))
story.append(Spacer(1, 8))


def label(d, x, y, text, size=8, color=INK, anchor="middle", bold=False):
    d.add(String(x, y, text, fontName="Helvetica-Bold" if bold else "Helvetica",
                 fontSize=size, fillColor=color, textAnchor=anchor))


W, Hh = 250, 200
d1 = Drawing(W, Hh)
label(d1, W / 2, Hh - 10, "Base interior, top view", 9, OLIVE_D, bold=True)
ox, oy, bw, bh = 8, 10, 234, 166
d1.add(Rect(ox, oy, bw, bh, rx=6, ry=6, fillColor=LIGHT, strokeColor=GREY, strokeWidth=0.8))
d1.add(Rect(ox + 5, oy + 84, bw - 10, 77, rx=3, ry=3, fillColor=TEAL, strokeColor=TEAL_D, strokeWidth=0.6))
cw = (bw - 22) / 9.0
for i in range(9):
    d1.add(Rect(ox + 11 + i * cw, oy + 90, cw - 2, 52, rx=2, ry=2, fillColor=colors.white,
                strokeColor=TEAL_D, strokeWidth=0.4))
label(d1, W / 2, oy + 148, "Swap tray: 9 cells, about 162 Wh", 8, TEAL_D, bold=True)
d1.add(Rect(ox + 5, oy + 5, 92, 74, rx=3, ry=3, fillColor=PURP, strokeColor=PURP_D, strokeWidth=0.6))
label(d1, ox + 51, oy + 44, "Dragon Q6A", 8, PURP_D, bold=True)
label(d1, ox + 51, oy + 33, "ports face left", 7, PURP_D)
d1.add(Rect(ox + 101, oy + 5, 80, 74, rx=3, ry=3, fillColor=TEAL, strokeColor=TEAL_D, strokeWidth=0.6))
for i in range(3):
    d1.add(Rect(ox + 106, oy + 10 + i * 15, 70, 13, rx=2, ry=2, fillColor=colors.white,
                strokeColor=TEAL_D, strokeWidth=0.4))
label(d1, ox + 141, oy + 62, "Internal pack", 8, TEAL_D, bold=True)
d1.add(Rect(ox + 185, oy + 5, 44, 74, rx=3, ry=3, fillColor=PURP, strokeColor=PURP_D, strokeWidth=0.6))
label(d1, ox + 207, oy + 46, "Power", 8, PURP_D, bold=True)
label(d1, ox + 207, oy + 36, "board", 8, PURP_D, bold=True)
label(d1, ox + 207, oy + 24, "+ GPS", 7, PURP_D)

d2 = Drawing(W, Hh)
label(d2, W / 2, Hh - 10, "Lid exterior, top view", 9, OLIVE_D, bold=True)
x0, y0, x1, y1, c = 12, 12, 238, 174, 16
d2.add(Polygon([x0 + c, y0, x1 - c, y0, x1, y0 + c, x1, y1 - c, x1 - c, y1, x0 + c, y1,
                x0, y1 - c, x0, y0 + c], fillColor=OLIVE, strokeColor=OLIVE_D, strokeWidth=1))
d2.add(Rect(x0 + 24, y0 + 62, x1 - x0 - 48, 76, rx=2, ry=2,
            fillColor=colors.HexColor("#4F562E"), strokeColor=OLIVE_D, strokeWidth=0.5))
for i in range(4):
    d2.add(Rect(x0 + 34, y0 + 72 + i * 16, x1 - x0 - 68, 7,
                fillColor=colors.HexColor("#6B7340"), strokeColor=OLIVE_D, strokeWidth=0.4))
d2.add(Rect(x1 - 92, y0 + 20, 62, 28, rx=1, ry=1, fillColor=colors.HexColor("#A9ABA4"),
            strokeColor=GREY, strokeWidth=0.5))
label(d2, x1 - 61, y0 + 31, "data plate", 7, INK)
for (sx, sy) in [(x0 + 28, y0 + 12), ((x0 + x1) / 2, y0 + 10), (x1 - 28, y0 + 12),
                 (x0 + 28, y1 - 12), ((x0 + x1) / 2, y1 - 10), (x1 - 28, y1 - 12)]:
    d2.add(Circle(sx, sy, 3, fillColor=INK, strokeColor=INK))
bump = colors.HexColor("#2B2B29")
for pts in ([x0, y0 + c + 12, x0, y0 + c, x0 + c, y0, x0 + c + 12, y0],
            [x1 - c - 12, y0, x1 - c, y0, x1, y0 + c, x1, y0 + c + 12],
            [x0, y1 - c - 12, x0, y1 - c, x0 + c, y1, x0 + c + 12, y1],
            [x1 - c - 12, y1, x1 - c, y1, x1, y1 - c, x1, y1 - c - 12]):
    d2.add(PolyLine(pts, strokeColor=bump, strokeWidth=9, strokeLineCap=1, strokeLineJoin=1))
label(d2, x0 + 30, y0 + 30, "raised ribs above", 7, colors.white, anchor="start")

pair = Table([[d1, d2]], colWidths=[256, 256])
pair.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                          ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
story.append(pair)
story.append(Spacer(1, 14))

d3 = Drawing(512, 150)
label(d3, 256, 138, "Closed thickness, about 45 mm (est.)", 9, OLIVE_D, bold=True)
layers = [("Lid with screen", 11, OLIVE), ("Keyboard", 6, colors.HexColor("#B3B3B3")),
          ("Deck plate and clearance", 2.5, LIGHT), ("Cell layer", 22, TEAL),
          ("Tray floor and bottom shell", 3.5, OLIVE)]
y = 128
for name, t, col in layers:
    h = t * 2.6
    y -= h
    d3.add(Rect(120, y, 200, h, fillColor=col, strokeColor=GREY, strokeWidth=0.5))
    d3.add(Line(322, y + h / 2, 340, y + h / 2, strokeColor=GREY, strokeWidth=0.4))
    label(d3, 344, y + h / 2 - 3, "%s: %s mm" % (name, ("%g" % t)), 8, INK, anchor="start")
story.append(d3)
story.append(Spacer(1, 6))
story += bullets([
    "Teal: batteries. Purple: electronics. Olive: printed shell. Dark corners: TPU bumpers.",
    "Port covers are TPU flaps moulded into the bumpers or side rails.",
    "The tray drops out of the bottom of the base on a latch. The dock connector also sits on the underside.",
])


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(GREY)
    canvas.drawString(50, 28, "TALARIA-8 MK I build sheet, rev 8")
    canvas.drawRightString(letter[0] - 50, 28, "Page %d" % doc.page)
    canvas.restoreState()


doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=50, rightMargin=50,
                        topMargin=46, bottomMargin=46,
                        title="TALARIA-8 MK I build sheet", author="Wyatt")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("ok")
