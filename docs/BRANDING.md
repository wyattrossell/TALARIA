# HELIOS OS: visual identity brief

Condensed from the owner's brief of 2026-12-24. This is the reference for all theme, icon and artwork work. Decisions that follow from it are numbered in `DECISIONS.md`.

## Identity

| Item | Value |
|---|---|
| Operating system | HELIOS OS |
| Designation | Field Operating System |
| Tagline | Intelligence Beyond the Horizon. |
| Hardware platform | TALARIA-8 MK1 |
| Main application | HERTZMES (keeps its own identity; Hermes mythology, winged helmet) |

HELIOS takes its imagery from the Greek sun god: the sun and its rays, celestial navigation, light, Greek geometric patterns. The character is Greek mythology combined with military-industrial equipment, aerospace instruments and modern communications. It must be understated: no cartoon mythology, heavy ornament or fantasy-game styling.

## Colours

| Name | Hex | Use |
|---|---|---|
| Midnight Charcoal | `#17212B` | Primary backgrounds |
| Tactical Olive | `#283A37` | Secondary panels, navigation, selected surfaces |
| HELIOS Gold | `#C5A15A` | Primary accent, used sparingly: important controls, active selections, branding |
| Warm Stone | `#D5D0C2` | Text and labels |
| Signal Blue | `#65AFC1` | Radio activity, communications status, technical indicators |

Warnings and errors use muted amber or red. No heavy gradients, bright backgrounds or decoration. The interface must be readable outdoors and comfortable at night.

## Default artwork (D64)

`assets/backgrounds/helios-os-default.png`, supplied by the owner on 2026-12-27: a rising sun with rays over a horizon, above the HELIOS OS wordmark, "Field Operating System" and the tagline, white on black, 1066x724 pixels.

- Default desktop background on a fresh install.
- Idle-screen ("screen saver") artwork.
- Standard artwork wherever the full emblem is needed.

Rules: centred on a black background and scaled to fit, never stretched or cropped. The file is about 3:2 and the screen is 16:10, so narrow black bands remain at the left and right; they merge with the black of the artwork. The file is slightly smaller than the 1280x800 screen, so it is enlarged about 10 % until a larger or vector master exists. In the Night theme the white is drawn in red.

Open: whether this emblem replaces the SOLAR SIGNAL logo below or is used beside it. A vector (SVG) master is wanted so the artwork stays sharp at any size and can be recoloured per theme.

## Logo: SOLAR SIGNAL (concept 04)

A stylised geometric sun combined with radio waves, antenna geometry and subtle Greek design. It must read as both solar energy and wireless communication, use HELIOS Gold and Signal Blue, work on dark and light backgrounds, and stay recognisable at small sizes. It must not reuse the HERTZMES winged helmet; the two should look like one product family with separate artwork.

Artwork set required:

1. Primary logo
2. Standalone system icon
3. Boot splash
4. Desktop branding
5. Login screen branding
6. System settings branding
7. Small monochrome version for menus and status bars

## Touch rules

There is no mouse. Nothing may depend on hover, right-click, tiny controls, precise pointing, or drag-and-drop as the only method.

- Minimum touch target 44 x 44 pixels; 48 to 56 for frequent controls.
- Generous spacing; obvious back and home navigation; shallow menus; touch scrolling.
- Full-screen application layouts where they fit.
- Usability before information density.
- The physical keyboard stays fully usable: shortcuts, Tab navigation, Enter and Escape.
- The on-screen keyboard appears only when text input is needed.

## Terminology

| Usual term | HELIOS term |
|---|---|
| Desktop | Horizon |
| Start menu | Helios Core |
| Applications | Instruments |
| Settings | Configuration |
| Notifications | Signals |
| System monitor | Telemetry |
| Power management | Energy |
| Network manager | Connections |
| File manager | Archive |
| Terminal | Command |

The brief allows standard terms to remain where they prevent confusion.

## Design priorities, in order

1. Functionality
2. Touch usability
3. Readability
4. Low resource use
5. Battery efficiency
6. Consistent identity

No unnecessary animation, transparency or large graphical effects.

## Where the identity must appear

Boot sequence, login screen, Horizon, Helios Core, Configuration, Signals, Telemetry, Energy, application icons, and the HERTZMES launcher. HERTZMES code and behaviour are not changed for branding.

## Asset layout

```text
assets/
    branding/       logo, icon, boot artwork (SVG)
    backgrounds/    wallpaper, login background
    icons/system/   icons/applications/
    themes/         one central colour definition used by every theme
```
