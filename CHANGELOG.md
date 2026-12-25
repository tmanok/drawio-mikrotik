# Changelog

Versions follow `MAJOR.MINOR.PATCH`: see *Versions* in [README](README.md).

## [1.5.0] (unreleased)

### Library
- Licence: CC BY-SA 4.0 (see README for what it means for diagrams); trademark notice for the MikroTik names and logo.
- One SVG per model in `svg/<category>/`.
- Categories: **Cloud Core Routers**, **Routers**, **Indoor Wireless**, **Switches**, **LTE/5G**, **IoT**, **60 GHz**, **RouterBOARD**, **Wireless Systems**.
- Built files in `library/`: one `.xml` per category.
- Library labels: commercial name first, service name in brackets, e.g. `hEX (RB750Gr3)`; models without a commercial name keep the service name. SVG file names stay by service name. Superscripts are written as plain digits (`hAP ac2`), years without brackets (`hEX S 2025`).
- One scale for every model: 1200 px = 210 mm (real proportions between devices).
- `vector-hq/` removed: previous library files stay available in releases v1.2–v1.4.1.

### New models
- **Chateau 5G ax (S53UG+M-5HaxD2HaxD-TC&RG502Q-EA, rear):** rear elevation with four fitted antennas, four Gigabit jacks, 2.5GbE, USB-A and DC input.
- **Chateau LTE12 (RBD53G-5HacD2HnD-TC&EG12-EA, rear):** rear elevation of the original LTE12 with five Gigabit Ethernet ports, twin SMA sockets, USB-A and DC input.
- **LHG 2 (RBLHG-2nD):** front elevation of the 391 mm 2.4 GHz dish with hexagonal ribs and a three-arm feed.
- **mANTBox 19s (RB921GS-5HPacD-19S, inner panel):** open connector bay with DC, SFP, Ethernet PoE input and reset.
- **OmniTIK 5 PoE ac (RBOmniTikPG-5HacD, inner panel):** open connector bay with five Gigabit Ethernet jacks, PoE markings, USB-A and reset.
- **RB433GL:** component-side view with three Gigabit Ethernet jacks, USB-A, DC input and three MiniPCI sockets.
- **RB433UAH:** component-side view with three Fast Ethernet jacks, DB9 console, two USB-A ports, microSD and three MiniPCI sockets.
- **RB600A:** component-side view with three Gigabit Ethernet jacks, DB9 console, four MiniPCI slots and the daughterboard header.
- **RB711-5Hn-U:** component-side view of the U.FL variant with a Fast Ethernet jack and perforated RF shield.
- **RB711-5Hn-M:** component-side view with Fast Ethernet, a populated MMCX socket, a perforated RF shield and four mounting holes.
- **wAP 4G kit (RBwAPR-2nD&R11e-4G, inner panel):** inner connector bay with Fast Ethernet PoE input, four-pin automotive DC, barrel DC, reset and a SIM slot.
- **NetMetal 5SHP (RB921UAGS-5SHPacD-NM, inner panel):** open connector bay of the dual-chain 5SHP with SFP, Gigabit Ethernet PoE input, USB-A and reset.
- **Audience (RBD25G-5HPacQD2HPnD, rear):** rear elevation of the non-LTE mesh access point with two Gigabit Ethernet jacks and recessed DC input.
- **SXT 5HnD (RBSXT):** open bay of the original Fast Ethernet SXT, with one PoE Ethernet port and adjacent USB-A.
- **911 Lite5 (RB911-5Hn):** component-side RouterBOARD view with single Fast Ethernet and RF connectors, the RF shield and mounting holes.
- **wsAP ac lite (RBwsAP-5Hac2nD, rear):** rear wall-plate view with Fast Ethernet PoE input, telephone pass-through and seven status indicators.
- **RB750UP:** orthographic port side with five shielded Fast Ethernet ports, DC input, reset and the original blue and yellow PoE legend.
- **NetMetal ax (L23UGSR-5HaxD2HaxD-NM):** open lower connector bay with DC input, SFP, Gigabit PoE Ethernet, SIM, USB and reset.
- **wAP 60G (RBwAPG-60ad):** orthographic open connector bay with Gigabit Ethernet PoE input, barrel DC input, reset and status indicators.
- **RB433AH:** Component-side RouterBOARD view with three Fast Ethernet jacks, DB9 console, DC input, microSD and three MiniPCI sockets.
- **hAP ax lite LTE6 (L41G-2axD&FG621-EA):** Orthographic port-side view with four Gigabit Ethernet jacks, Micro SIM, reset and USB-C power.
- **RB411GL:** component-side RouterBOARD view with Gigabit Ethernet, USB Type A, DC input and MiniPCI.
- **RB493AH:** component-side RouterBOARD view with nine Fast Ethernet jacks, DB9 console, DC input and three MiniPCI sockets.
- **RB800:** component-side RouterBOARD view with the factory fan, three Gigabit Ethernet jacks, DB9 console, DC input, four MiniPCI sockets, Mini PCI Express and daughterboard headers.
- **PWR-LINE AP US (PL6411-2nD):** orthographic Ethernet side with recessed Fast Ethernet jack, adjacent reset and Type A plug blades.
- **hAP mini (RB931-2nD):** orthographic port-side view with three vertically stacked Fast Ethernet ports, micro-USB power and orange stand.
- **RB411:** component-side RouterBOARD view with Fast Ethernet, barrel DC input, DB9 serial and MiniPCI.
- **Chateau 5G (D53G-5HacD2HnD-TC&RG502Q-EA):** rear view with external LTE/5G antennas, five Gigabit Ethernet ports, USB and DC input.
- **hAP ac3 LTE6 kit (RBD53GR-5HacD2HnD&R11e-LTE6):** horizontal port-side view with five Gigabit Ethernet ports, USB, micro SIM and DC input.
- **RB411L:** component-side RouterBOARD view with one Fast Ethernet PoE input and an internal MiniPCI socket.
- **NetBox 5 ax (L11UG-5HaxD-NB):** lower inner panel with PoE Ethernet, USB, reset and status indicators.
- **FTC21:** orthographic inner panel with DC input, two shielded Gigabit Ethernet jacks, one SFP cage, status LEDs and reset.
- **QRT 2 (RBQRTG-2SHPnD):** open-bay rear view with the shielded Gigabit PoE input, reset, signal indicators and mounting features.
- **RB850Gx2:** component-side RouterBOARD view with five Gigabit Ethernet jacks, two DC inputs and DB9 console.
- **RB411R:** component-side board view with one Fast Ethernet PoE input and two U.FL connectors.
- **RB493:** component-side board view with nine Fast Ethernet jacks, DB9 console, DC input and three MiniPCI slots.
- **Chateau LTE6 ax (S53UG+5HaxD2HaxD-TC&FG621-EA):** rear with the antenna cover removed, two SMA connectors, five Ethernet ports, DC and USB.
- **NetMetal 5 (RB922UAGS-5HPacD-NM):** open lower connector panel with SFP, Ethernet, USB and reset.
- **LtAP 4G kit (RBLtAP-2HnD&R11e-4G):** open-bay port-side elevation with DC, automotive power, USB, Ethernet, DB9 serial console, three SIM slots and GPS.
- **Crossroads (RBCRD):** orthographic component-side view of the 95 × 105 mm PCB with Fast Ethernet, DC input, DB9 serial console and main and auxiliary antenna connectors.
- **RB411AH:** orthographic component-side board view with one Ethernet port, DC input, DB9 console and MiniPCI.
- **RB951G-2HnD:** orthographic port-side view with five shielded Gigabit Ethernet jacks and PoE input on Ether1.
- **RB750G:** orthographic port-side view with five Gigabit Ethernet jacks, DC input and the blue front legend.
- **RB911G-5HPacD:** orthographic component-side board view with Gigabit Ethernet, DC input, dual MMCX connectors and shared PCB markings.
- **RB435G:** orthographic component-side board view with three Gigabit Ethernet jacks, DB9 serial, DC input, dual USB, microSD and three visible MiniPCI slots.
- **RB433:** orthographic component-side board view with three Fast Ethernet jacks, DB9 serial, DC input, three MiniPCI slots and six PCB mounting holes.
- **RB951-2n:** orthographic port-side view with five 10/100 Ethernet jacks, the PoE input legend and a DC jack.
- **wAP (RBwAP2nD):** open connector-bay elevation with the 10/100 Ethernet PoE input, DC jack and status legends.
- **CCR1072-1G-8S+:** orthographic front panel with eight neutral-metal SFP+ cages, centred ACT/10G LED pairs, Ethernet and console ports, two USB ports, microSD, a blank LCD, Smart Card slot and a black RESET opening.
- **CCR2004-1G-2XS-PCIe:** horizontal front bracket with two vertically centred SFP28 ports, management Ethernet, circular mounting holes and a continuous upper folded edge.
- **CCR2004-1G-12S+2XS:** orthographic front panel with 12 SFP+ ports, two SFP28 ports, management Ethernet and console; centred SFP28 reliefs, balanced RJ45 frame clearances and vertically aligned status LEDs.
- **CCR2004-16G-2S+:** orthographic front panel with 16 Ethernet ports, two SFP+ cages, console and USB; continuous Ethernet block shields and an aligned console baseline.
- **CCR2004-16G-2S+PC:** orthographic front panel with 16 Ethernet ports, two SFP+ cages, console and USB; unified metal surrounds and aligned Ethernet LEDs.
- **CCR2116-12G-4S+:** strict front panel with 12 Ethernet ports, four SFP+ cages, a console port and USB.
- **RB4011iGS+5HacQ2HnD-IN:** strict front view with four upright antennas, 10 Ethernet ports and SFP+.
- **L009UiGS-2HaxD-IN:** orthographic front view with both antennas shown edge-on, eight Ethernet ports, SFP and USB.
- **L009UiGS-RM:** strict front view with eight Ethernet ports, PoE in/out, SFP, USB and a DC input.
- **RB5009UPr+S+OUT:** closed front view and inner port panel with cropped housing, eight PoE IN/OUT Ethernet ports, SFP+, USB and a two-pole DC terminal.
- **RB5009UPr+S+IN:** strict front view with the PoE IN/OUT legend and bracket across all eight Ethernet ports.
- **RB4011iGS+RM:** strict front view without rack ears or feet, 10 Ethernet ports and SFP+.
- **Cloud Core Routers:** CCR1009-7G-1C-1S+, CCR1009-7G-1C-1S+PC, CCR1009-7G-1C-PC, CCR1009-8G-1S-1S+PC, CCR1016-12G, CCR1016-12G_old, CCR1016-12S-1S+, CCR1036-12G-4S, CCR1036-12G-4S_old, CCR2216-1G-12XS-2XQ
- **Routers:** RB1100, RB1100AH, RB1100AHx2, RB1100AHx2-LM, RB1100Hx2, RB1200, RB2011iL-IN, RB2011iL-RM, RB2011iLS-IN, RB2011UiAS-IN, RB2011UiAS-RM, RB3011UiAS-RM, hEX (RB750Gr3), hEX S (RB760iGS), hEX S 2025 (E60iUGS), ROSE Data server (RDS2216-2XG-4S+4XS-2XQ, front and rear view), RB5009UG+S+IN (strict front view: the logo and the heatsink fins sit on the top cover and are not part of it)
- **Indoor Wireless:** hAP ax2 (C52iG-5HaxD2HaxD-TC), hAP ax3 (C53UiG+5HPaxD2HPaxD, orthographic port-side view with antennas), hAP lite (RB941-2nD), hAP lite (RB941-2nD, old revision with micro-USB power), hAP ac lite (RB952Ui-5ac2nD), hAP ac (RB962UiGS-5HacT2HnT), hAP ac2 (RBD52G-5HacD2HnD-TC), cAP ac (RBcAPGi-5acD2nD), wAP ac (RBwAPG-5HacD2HnD)
- **LTE/5G:** Chateau LTE12 2025 (D53G-5HacD2HnD-TC&EG120K-EA, rear view with the antenna mount plate), Chateau 5G R17 ax (S53UG+5HaxD2HaxD-TC&RG650E-EU, rear view with ports and both antennas)
- **IoT:** KNOT LR9G (RB924iR-2nD-BT5&BG770A&R11e-LR9G, port side with the RS485 terminal and the LoRa SMA connector)
- **60 GHz:** LHG 60G (RBLHGG-60ad, front view of the dish)
- **Switches:** CRS812 DDQ (CRS812-8DS-2DQ-2DDQ-RM, front panel with 400G QSFP56-DD, 200G QSFP56 and 50G SFP56 ports), CRS317-1G-16S+RM, CRS326-24G-2S+RM, FiberBox (CRS105-5S-FB, front view and inner panel)
- **RouterBOARD:** RB450Gx4 (top view of the bare board: stylised traces, main components, PoE sticker on port 5)

### Reworked models
- **CCR2116-12G-4S+**: continuous metal rims for the Ethernet blocks, wider RJ45 latch steps, extended console and ETH/BOOT openings, centred USB contacts and subdued port LED borders.
- **CRS326-24G-2S+RM**: adopted the approved reworked front panel and updated the Switches library entry; the editable SVG source is preserved unchanged.
- **CRS812-8DS-2DQ-2DDQ-RM**: refined the QSFP56 metal rims and latch colours, added notches to the SFP56 cage bridges, aligned the console with the management block and moved the CONSOLE/RESET labels.
- **Old hardware revisions:** models whose case changed between revisions now come in two files, the current one under the model name and the old one with the `_old` suffix (CCR1016-12G_old and CCR1036-12G-4S_old: DB9 console on a metal plate with hex standoffs, mono LCD, single PSU; RB941-2nD_old: micro-USB power).
- **CCR1009-7G-1C-1S+**: DB9 console redrawn in the library style (metal plate with hex standoffs, metal rim, dark D-body, 9 pins) instead of a bare trapezoid.
- **CCR1036-12G-4S**: RJ45 console in the same colour as the Ethernet ports; "Cloud Core Router" title in Rajdhani SemiBold with a slight slant, as on the case.
- **CCR1009-8G-1S-1S+, RB3011UiAS-RM**: graph removed from the screen; plain grey screen like the rest of the library.
- **RB941-2nD, RB951Ui-2HnD, RB952Ui-5ac2nD, RB962UiGS-5HacT2HnT, RBD52G-5HacD2HnD-TC, RB750Gr3, CSS326-24G-2S+RM**: embedded raster images removed; DC jack pin and reset hole redrawn as vectors; empty `<text>` removed.
- **CCR1009 PC family** (7G-1C-PC, 8G-1S-PC, 8G-1S-1S+PC, 7G-1C-1S+PC): lower vent teeth raised to the SFP cage top on both sides, as on the device; with an SFP+ cage the left slope moved so the cage no longer overlaps the vent frame.
- **CCR1009-8G-1S-PC**: short contacts in RJ45 ports; port LEDs as on the device (green left, yellow right); only PWR lit.
- **RB1100, RB1100AH**: added to the library from sources, with contacts in all 13 ports (opposite the latch; ETH11/12 latch up), port LEDs off with colour hint, only PWR lit.
- **RB2011iL-IN**: redrawn in the library's technique with the original geometry: soft gradients, port contacts, PoE-out marks, only PWR lit.

### Rules for all models
- Two case revisions are two files: current under the model name, old with `_old`.
- Screens are plain, without graphs.
- Only PWR is lit; other LEDs are off with a hint of their colour.
- RJ45: stepped latch, 8 short contacts inside.
- Labels centred on their element; pure vector: no raster, filters or `<text>`.

## [1.4.1] and earlier
See [releases](../../releases): v1.0 – v1.4.1.
