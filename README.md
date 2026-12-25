<h1 align="center">drawio-mikrotik</h1>

<p align="center">
<b>Vector MikroTik device library for <a href="https://www.drawio.com">draw.io</a> (diagrams.net)</b><br>
Front panels drawn by hand as clean SVG, no raster images.
</p>

<!-- badges:start -->
<p align="center">
<img alt="models: 108 done, 119 planned" src="https://img.shields.io/badge/models-108%20done%20%C2%B7%20119%20planned-2b6cb0">
<a href="LICENSE"><img alt="license: CC BY-SA 4.0" src="https://img.shields.io/badge/license-CC%20BY--SA%204.0-4a5568"></a>
<a href="#support-the-project"><img alt="Support the project" src="https://img.shields.io/badge/support%20the%20project-c2185b?logo=githubsponsors&logoColor=white"></a>
</p>
<!-- badges:end -->

<!-- note:start -->
> [!NOTE]
> This branch previews the upstream development library with additional contributed models.
<!-- note:end -->

<!-- tiles:start -->
<p align="center">
<a href="https://github.com/HugoFiermein/drawio-mikrotik/blob/dev/library/MikroTik-cloud-core-routers.xml"><img src="docs/tiles/cloud-core-routers.svg" width="32%" alt="Cloud Core Routers: download MikroTik-cloud-core-routers.xml"></a>
<a href="library/MikroTik-routers.xml"><img src="docs/tiles/routers.svg" width="32%" alt="Routers: download MikroTik-routers.xml"></a>
<a href="library/MikroTik-switches.xml"><img src="docs/tiles/switches.svg" width="32%" alt="Switches: download MikroTik-switches.xml"></a>
</p>
<p align="center">
<a href="library/MikroTik-indoor-wireless.xml"><img src="docs/tiles/indoor-wireless.svg" width="32%" alt="Indoor Wireless: download MikroTik-indoor-wireless.xml"></a>
<a href="library/MikroTik-lte-5g.xml"><img src="docs/tiles/lte-5g.svg" width="32%" alt="LTE/5G: download MikroTik-lte-5g.xml"></a>
<a href="https://github.com/HugoFiermein/drawio-mikrotik/blob/dev/library/MikroTik-iot.xml"><img src="docs/tiles/iot.svg" width="32%" alt="IoT: download MikroTik-iot.xml"></a>
</p>
<p align="center">
<a href="library/MikroTik-60ghz.xml"><img src="docs/tiles/60ghz.svg" width="32%" alt="60 GHz: download MikroTik-60ghz.xml"></a>
<a href="library/MikroTik-routerboard.xml"><img src="docs/tiles/routerboard.svg" width="32%" alt="RouterBOARD: download MikroTik-routerboard.xml"></a>
<a href="library/MikroTik-wireless-systems.xml"><img src="docs/tiles/wireless-systems.svg" width="32%" alt="Wireless Systems: download MikroTik-wireless-systems.xml"></a>
</p>
<!-- tiles:end -->

<p align="center"><sub>Click a category to download its draw.io library.</sub></p>

## Why this library

- **Real vector.** Every device is drawn as shapes, not a photo wrapped in SVG: sharp at any zoom and only tens of kilobytes per model.
- **Drawn from the hardware.** Ports, LEDs, buttons and labels sit where they are on the actual panel.
- **Split by category.** Load only the palettes you need.

## Install

### draw.io in the browser

**[Open draw.io with the MikroTik libraries](https://app.diagrams.net/?clibs=Uhttps%3A%2F%2Fraw.githubusercontent.com%2Ftmanok%2Fdrawio-mikrotik%2Fstencil-production%2Flibrary%2FMikroTik-60ghz.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FHugoFiermein%2Fdrawio-mikrotik%2Fdev%2Flibrary%2FMikroTik-cloud-core-routers.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2Ftmanok%2Fdrawio-mikrotik%2Fstencil-production%2Flibrary%2FMikroTik-indoor-wireless.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2FHugoFiermein%2Fdrawio-mikrotik%2Fdev%2Flibrary%2FMikroTik-iot.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2Ftmanok%2Fdrawio-mikrotik%2Fstencil-production%2Flibrary%2FMikroTik-lte-5g.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2Ftmanok%2Fdrawio-mikrotik%2Fstencil-production%2Flibrary%2FMikroTik-routerboard.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2Ftmanok%2Fdrawio-mikrotik%2Fstencil-production%2Flibrary%2FMikroTik-routers.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2Ftmanok%2Fdrawio-mikrotik%2Fstencil-production%2Flibrary%2FMikroTik-switches.xml;Uhttps%3A%2F%2Fraw.githubusercontent.com%2Ftmanok%2Fdrawio-mikrotik%2Fstencil-production%2Flibrary%2FMikroTik-wireless-systems.xml)**: one click, all categories. draw.io keeps them in the sidebar on the next visit (until browser data is cleared).

### draw.io desktop

Click a category at the top of this page to download its library file, then:

1. Put the downloaded files in a folder you will keep, for example `Documents\draw.io\MikroTik`. draw.io opens them from that path every time, so do not leave them in *Downloads* if you clean it.
2. In draw.io choose *File → Open Library…* and select the files (several at once is fine). Each file becomes its own palette in the left sidebar.
3. That's it: draw.io remembers the palettes and shows them after a restart.

To update, download the files again, replace the old ones in the same folder and restart draw.io. To remove a palette, click the **×** in its header.

Shapes are images with `editableCssRules`; colours can be tweaked via *Edit Style*.

## Devices

<!-- devices:start -->
**108 models** in 9 categories, 119 more planned. Click a category to open its list.

<details>
<summary><b>Cloud Core Routers</b> &nbsp;·&nbsp; 17</summary>

| Model | Added |
|---|---|
| CCR1009-7G-1C-1S+ | v1.5 |
| CCR1009-7G-1C-1S+PC | v1.5 |
| CCR1009-7G-1C-PC | v1.5 |
| CCR1009-8G-1S | v1.4.1 or earlier |
| CCR1009-8G-1S-1S+ | v1.4.1 or earlier |
| CCR1009-8G-1S-1S+PC | v1.5 |
| CCR1009-8G-1S-PC | v1.4.1 or earlier |
| CCR1016-12G (plus old revision) | v1.5 |
| CCR1016-12S-1S+ | v1.5 |
| CCR1036-12G-4S (plus old revision) | v1.5 |
| CCR1072-1G-8S+ | v1.5 |
| CCR2004-16G-2S+ | v1.5 |
| CCR2004-16G-2S+PC | v1.5 |
| CCR2004-1G-12S+2XS (front) | v1.5 |
| CCR2004-1G-2XS-PCIe (front) | v1.5 |
| CCR2116-12G-4S+ | v1.5 |
| CCR2216-1G-12XS-2XQ | v1.5 |

Planned (3): CCR1036-8G-2S+, CCR1036-12G-4S-EM, CCR1036-8G-2S+EM

</details>

<details>
<summary><b>Routers</b> &nbsp;·&nbsp; 23</summary>

| Model | Added |
|---|---|
| hEX S 2025 (E60iUGS) | v1.5 |
| L009UiGS-RM | v1.5 |
| RB1100 | v1.5 |
| RB1100AH | v1.5 |
| RB1100AHx2 | v1.5 |
| RB1100AHx2-LM | v1.5 |
| RB1100Hx2 | v1.5 |
| RB1200 | v1.5 |
| RB2011iL-IN | v1.5 |
| RB2011iL-RM | v1.5 |
| RB2011iLS-IN | v1.5 |
| RB2011UiAS-IN | v1.5 |
| RB2011UiAS-RM | v1.5 |
| RB3011UiAS-RM | v1.5 |
| RB4011iGS+RM | v1.5 |
| RB5009UG+S+IN | v1.5 |
| RB5009UPr+S+IN | v1.5 |
| RB5009UPr+S+OUT (front and inner panel) | v1.5 |
| RB750G | Unreleased |
| RB750UP | Unreleased |
| hEX (RB750Gr3) | v1.5 |
| hEX S (RB760iGS) | v1.5 |
| ROSE Data server (RDS2216-2XG-4S+4XS-2XQ, front and rear) | v1.5 |

Planned (9): RB1000, RB1000U, RB1100AHx4, RB1100AHx4 Dude Edition, hEX lite, hEX PoE lite, hEX PoE, hEX refresh, PowerBox Pro

</details>

<details>
<summary><b>Indoor Wireless</b> &nbsp;·&nbsp; 19</summary>

| Model | Added |
|---|---|
| hAP ax2 (C52iG-5HaxD2HaxD-TC) | v1.5 |
| hAP ax3 (C53UiG+5HPaxD2HPaxD) | v1.5 |
| L009UiGS-2HaxD-IN | v1.5 |
| RB2011UiAS-2HnD-IN | v1.4.1 or earlier |
| RB4011iGS+5HacQ2HnD-IN | v1.5 |
| hAP lite (RB941-2nD, plus old revision) | v1.5 |
| hAP mini (RB931-2nD) | Unreleased |
| PWR-LINE AP US (PL6411-2nD) | Unreleased |
| RB951-2n | Unreleased |
| RB951G-2HnD | Unreleased |
| RB951Ui-2HnD | v1.4.1 or earlier |
| hAP ac lite (RB952Ui-5ac2nD) | v1.5 |
| hAP ac (RB962UiGS-5HacT2HnT) | v1.5 |
| cAP ac (RBcAPGi-5acD2nD) | v1.5 |
| hAP ac2 (RBD52G-5HacD2HnD-TC) | v1.5 |
| wAP (RBwAP2nD, connector bay) | Unreleased |
| wAP ac (RBwAPG-5HacD2HnD) | v1.5 |
| wsAP ac lite (RBwsAP-5Hac2nD, rear) | Unreleased |
| Audience (RBD25G-5HPacQD2HPnD, rear) | Unreleased |

Planned (15): hAP, hAP lite TC, hAP ac lite TC, hAP ac3, hAP ax lite, hAP ax S, hAP be lite, hAP be3 Media, cAP, cAP lite, cAP XL ac, cAP ax, mAP, mAP lite, wAP ax

</details>

<details>
<summary><b>Switches</b> &nbsp;·&nbsp; 6</summary>

| Model | Added |
|---|---|
| CRS317-1G-16S+RM | v1.5 |
| CRS326-24G-2S+RM | v1.5 |
| CRS812 DDQ (CRS812-8DS-2DQ-2DDQ-RM) | v1.5 |
| CSS326-24G-2S+RM | v1.4.1 or earlier |
| FiberBox (CRS105-5S-FB, front and inner panel) | v1.5 |
| FTC21 (inner panel) | Unreleased |

Planned (46): RB250GS, RB260GS, RB260GSP, CRS106-1C-5S, CRS109-8G-1S-2HnD-IN, CRS112-8G-4S-IN, CRS112-8P-4S-IN, CRS125-24G-1S-IN, CRS125-24G-1S-RM, CRS125-24G-1S-2HnD-IN, CRS210-8G-2S+IN, CRS212-1G-10S-1S+IN, CRS226-24G-2S+IN, CRS226-24G-2S+RM, CRS304-4XG-IN, CRS305-1G-4S+IN, CRS309-1G-8S+IN, CRS310-1G-5S-4S+IN, CRS310-8G+2S+IN, CRS312-4C+8XG-RM, CRS320-8P-8B-4S+RM, CRS326-24G-2S+IN, CRS326-24S+2Q+RM, CRS326-4C+20G+2Q+RM, CRS328-24P-4S+RM, CRS328-4C-20S-4S+RM, CRS354-48G-4S+2Q+RM, CRS354-48P-4S+2Q+RM, CRS418-8P-8G-2S+RM, CRS418-8P-8G-2S+5axQ2axQ-RM, CRS504-4XQ-IN, CRS504-4XQ-OUT, CRS510-8XS-2XQ-IN, CRS518-16XS-2XQ-RM, CRS520-4XS-16XQ-RM, CRS804 DDQ, CSS318-16G-2S+IN, CSS610-8G-2S+IN, CSS610-8P-2S+IN, FiberBox Plus, netFiber 9, netPower 15FR, netPower 16P, netPower Lite 7R, netPower Lite 8P, GPERx6

</details>

<details>
<summary><b>LTE/5G</b> &nbsp;·&nbsp; 10</summary>

| Model | Added |
|---|---|
| Chateau 5G (D53G-5HacD2HnD-TC&RG502Q-EA) | Unreleased |
| Chateau LTE6 ax (S53UG+5HaxD2HaxD-TC&FG621-EA) | Unreleased |
| Chateau LTE12 2025 (D53G-5HacD2HnD-TC&EG120K-EA) | v1.5 |
| Chateau 5G R17 ax (S53UG+5HaxD2HaxD-TC&RG650E-EU) | v1.5 |
| hAP ac3 LTE6 kit (RBD53GR-5HacD2HnD&R11e-LTE6) | Unreleased |
| LtAP 4G kit (RBLtAP-2HnD&R11e-4G) | Unreleased |
| hAP ax lite LTE6 (L41G-2axD&amp;FG621-EA) | Unreleased |
| wAP 4G kit (RBwAPR-2nD&R11e-4G, inner panel) | Unreleased |
| Chateau 5G ax (S53UG+M-5HaxD2HaxD-TC&amp;RG502Q-EA, rear) | Unreleased |
| Chateau LTE12 (RBD53G-5HacD2HnD-TC&amp;EG12-EA, rear) | Unreleased |

Planned (20): Chateau LTE6-US, Chateau LTE7, Chateau LTE7 ax, Chateau LTE18 ax, Chateau PRO ax, cAP LTE12 ax, wAP R, wAP LTE kit, wAP ax LTE7 kit, LtAP mini, LtAP mini LTE kit, LtAP LTE7 kit, SXT LTE7 kit, SXTsq Embedded LTE4, SXTsq Embedded LTE4 Global, LHG LTE18 kit, LHGG LTE7 kit, ATL LTE18 kit, ATL 5G R16, LAMP 5G R16

</details>

<details>
<summary><b>IoT</b> &nbsp;·&nbsp; 1</summary>

| Model | Added |
|---|---|
| KNOT LR9G (RB924iR-2nD-BT5&BG770A&R11e-LR9G) | v1.5 |

Planned (16): KNOT, KNOT Embedded LTE4, KNOT Embedded LTE4 Global, KNOT Gateway LR8, KNOT Gateway HL9, KNOT LR8G kit, CME Gateway, wAP LR2 kit, wAP LR8G kit, wAP LR9G kit, CLAIRÉ, CLAIRÉ Lite, TG-BT5-IN, TG-BT5-OUT, TG-LR82, TG-LR92

</details>

<details>
<summary><b>60 GHz</b> &nbsp;·&nbsp; 2</summary>

| Model | Added |
|---|---|
| LHG 60G (RBLHGG-60ad) | v1.5 |
| wAP 60G (RBwAPG-60ad) | Unreleased |

Planned (3): Cube 60Pro ac, CubeSA 60Pro ac, Wireless Wire Cube Pro

</details>

<details>
<summary><b>RouterBOARD</b> &nbsp;·&nbsp; 21</summary>

| Model | Added |
|---|---|
| Crossroads (RBCRD) | Unreleased |
| RB411 | Unreleased |
| RB411AH | Unreleased |
| RB411GL | Unreleased |
| RB411R | Unreleased |
| RB433 | Unreleased |
| RB433AH | Unreleased |
| RB435G | Unreleased |
| RB450Gx4 | v1.5 |
| 911 Lite5 (RB911-5Hn) | Unreleased |
| RB493 | Unreleased |
| RB493AH | Unreleased |
| RB800 | Unreleased |
| RB850Gx2 | Unreleased |
| RB411L | Unreleased |
| RB911G-5HPacD | Unreleased |
| RB711-5Hn-M | Unreleased |
| RB433GL | Unreleased |
| RB433UAH | Unreleased |
| RB600A | Unreleased |
| RB711-5Hn-U | Unreleased |

Planned (7): RBM33G, RB911G-5HPnD, RB912UAG-2HPnD, RB912UAG-5HPnD, RB922UAGS-5HPacD, L11UG-5HaxD, L23UGSR-5HaxD2HaxD

</details>

<details>
<summary><b>Wireless Systems</b> &nbsp;·&nbsp; 9</summary>

| Model | Added |
|---|---|
| NetMetal 5 (RB922UAGS-5HPacD-NM) | Unreleased |
| NetMetal ax (L23UGSR-5HaxD2HaxD-NM, inner panel) | Unreleased |
| SXT 5HnD (RBSXT, inner panel) | Unreleased |
| QRT 2 (RBQRTG-2SHPnD, rear) | Unreleased |
| NetBox 5 ax (L11UG-5HaxD-NB, inner panel) | Unreleased |
| NetMetal 5SHP (RB921UAGS-5SHPacD-NM, inner panel) | Unreleased |
| LHG 2 (RBLHG-2nD) | Unreleased |
| mANTBox 19s (RB921GS-5HPacD-19S, inner panel) | Unreleased |
| OmniTIK 5 PoE ac (RBOmniTikPG-5HacD, inner panel) | Unreleased |

</details>

<!-- devices:end -->

Missing a model you need? [Open an issue](https://github.com/HugoFiermein/drawio-mikrotik/issues).

## Smoother draw.io with large libraries

draw.io redraws every detailed SVG on each scroll and zoom frame, which gets slow with many device shapes on screen. [drawio-svg-cache](https://github.com/HugoFiermein/drawio-svg-cache) is an optional script that fixes this for the browser and the desktop app. The library works without it.

## Support the project

The library is free and stays free. If it saves you time, you can support new models with crypto:

| Coin and network | Address |
|---|---|
| USDT on TRON (TRC20) | `TUkAd4at57htHHrRmaAysJ9uPxgEUrtuT6` |
| Bitcoin | `bc1qgglpgr8ygww6vyp2wnzcxet7xmtg30xch0p5va` |
| ETH or USDT on Ethereum (ERC20) / BNB Smart Chain (BEP20) | `0x1a980eAD0584E6e8084D4B21f7d329e9C1875D46` |

Send each coin only through the network named next to its address: coins sent through another network are lost.

## Versions

`MAJOR.MINOR.PATCH`:

- **PATCH** (1.5.1): fixes and touch-ups of existing models: colours, labels, details.
- **MINOR** (1.6 … 1.9, 1.10, 1.11 …): new models or a new category.
- **MAJOR** (2.0): reserved for a complete rework of the library. Not planned.

Releases v1.0–v1.4.1 keep their original tags. Full history: [CHANGELOG.md](CHANGELOG.md).

## Repository layout

```
svg/<category>/   source SVGs, one file per model
library/          built draw.io libraries, one file per category
docs/tiles/       category tiles for this README
```

## License

Drawings and libraries: © HugoFiermein, [CC BY-SA 4.0](LICENSE). The Chateau LTE6 ax (S53UG+5HaxD2HaxD-TC&FG621-EA), NetMetal 5 (RB922UAGS-5HPacD-NM), LtAP 4G kit (RBLtAP-2HnD&R11e-4G), Crossroads (RBCRD), RB411AH, RB411R, RB493, RB433, RB435G, RB911G-5HPacD, RB750G, RB951-2n, RB951G-2HnD and wAP (RBwAP2nD) drawings were contributed by Triston Line under the same licence. FTC21, QRT 2, RB850Gx2, RB411L, NetBox 5 ax, Chateau 5G, hAP ac3 LTE6 kit, hAP mini, RB411, PWR-LINE AP US, RB411GL, RB493AH, RB800, RB433AH, hAP ax lite LTE6 wAP 60G, RB750UP, NetMetal ax, 911 Lite5, wsAP ac lite, Audience and SXT 5HnD were also contributed by Triston Line under that licence. Additional drawings by Triston Line under the same licence include RB433GL, RB433UAH, RB600A, RB711-5Hn-U. Additional drawings by Triston Line under the same licence include Chateau 5G ax (S53UG+M-5HaxD2HaxD-TC&amp;RG502Q-EA), Chateau LTE12 (RBD53G-5HacD2HnD-TC&amp;EG12-EA), LHG 2 (RBLHG-2nD), mANTBox 19s (RB921GS-5HPacD-19S), OmniTIK 5 PoE ac (RBOmniTikPG-5HacD).

- **Using the shapes in your diagrams, documentation and presentations** (commercial work included) is free: no credit is needed on the diagram, and you may recolour or resize the shapes there.
- **Redistributing the library or the shapes**, changed or not: credit the author with a link to this repository, say what you changed, and keep the same licence.

MikroTik, RouterBOARD and the MikroTik logo are trademarks of SIA Mikrotīkls. This project is not affiliated with or endorsed by MikroTik. The licence above covers the drawings only, not the trademarks shown on the devices.
