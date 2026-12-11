# MikroTik vector library for draw.io

A collection of MikroTik hardware illustrations for [draw.io / diagrams.net](https://www.drawio.com/). Create physical network diagrams, rack elevations and equipment documentation with recognizable devices and interface-level connection points.

The library uses scalable vector artwork rather than raster product photographs, so devices remain sharp when resized or printed.

<img width="1432" height="737" alt="Example of the original MikroTik device library in draw.io" src="https://github.com/user-attachments/assets/d65daaa8-cb1c-4672-a019-65bc52a37529" />

## Quick start

1. Download the [combined vector library](vector-hq/Mikrotik.Lib.drawio_vector-hq_v1.4.1.xml) (open the file on GitHub and select **Download raw file**).
2. Open [diagrams.net](https://app.diagrams.net/) or the draw.io desktop application.
3. Select **File → Open Library from → Device** and choose the downloaded XML file.
4. Drag a device from the library onto your diagram. Use its available connection points to attach cables or links.

The [releases page](https://github.com/HugoFiermein/drawio-mikrotik/releases) contains the maintainer's published releases. The library in the repository may include newer contributions.

## Repository layout

| Location | Contents |
| --- | --- |
| [`vector-hq/`](vector-hq/) | Combined draw.io vector library containing 58 devices. |
| [`vector-sources/`](vector-sources/) | Individual SVG drawings and single-device XML libraries for the 52 contributed devices. |
| [Photo references](vector-sources/PHOTO-REFERENCES.md) | Manufacturer image links, connection-point counts and review notes. |

The [device catalogue and review queue](catalogue/mikrotik-network-devices.csv) records known devices, drawing status and scheduled review batches. See [catalogue notes](catalogue/README.md).

The existing library filename is retained for compatibility. Release numbering remains at the maintainer's discretion.

## Available models

The six original library entries are preserved:

- RB2011UiAS-2HnD-IN
- RB951Ui-2HnD
- CSS326-24G-2S+RM
- CCR1009-8G-1S
- CCR1009-8G-1S-PC
- CCR1009-8G-1S-1S+

### Additional vector models

The following 23 devices are included in the combined library and available individually. Open an individual XML as a library using the same import steps above, or insert its SVG into a diagram or edit it with a vector graphics editor.

| Model | Vector artwork | Individual library |
| --- | --- | --- |
| `CCR1009-7G-1C-1S+PC` | [SVG](vector-sources/CCR1009-7G-1C-1S%2BPC.svg) | [XML](vector-sources/CCR1009-7G-1C-1S%2BPC.xml) |
| `CCR1009-8G-1S-1S+PC` | [SVG](vector-sources/CCR1009-8G-1S-1S%2BPC.svg) | [XML](vector-sources/CCR1009-8G-1S-1S%2BPC.xml) |
| `CCR1016-12G` | [SVG](vector-sources/CCR1016-12G.svg) | [XML](vector-sources/CCR1016-12G.xml) |
| `CCR1016-12S-1S+` | [SVG](vector-sources/CCR1016-12S-1S%2B.svg) | [XML](vector-sources/CCR1016-12S-1S%2B.xml) |
| `CCR1036-12G-4S` | [SVG](vector-sources/CCR1036-12G-4S.svg) | [XML](vector-sources/CCR1036-12G-4S.xml) |
| `CCR1036-12G-4S-EM` | [SVG](vector-sources/CCR1036-12G-4S-EM.svg) | [XML](vector-sources/CCR1036-12G-4S-EM.xml) |
| `CCR1036-8G-2S+` | [SVG](vector-sources/CCR1036-8G-2S%2B.svg) | [XML](vector-sources/CCR1036-8G-2S%2B.xml) |
| `CCR1036-8G-2S+EM` | [SVG](vector-sources/CCR1036-8G-2S%2BEM.svg) | [XML](vector-sources/CCR1036-8G-2S%2BEM.xml) |
| `CCR1072-1G-8S+` | [SVG](vector-sources/CCR1072-1G-8S%2B.svg) | [XML](vector-sources/CCR1072-1G-8S%2B.xml) |
| `CRS109-8G-1S-2HnD-IN` | [SVG](vector-sources/CRS109-8G-1S-2HnD-IN.svg) | [XML](vector-sources/CRS109-8G-1S-2HnD-IN.xml) |
| `CRS112-8G-4S-IN` | [SVG](vector-sources/CRS112-8G-4S-IN.svg) | [XML](vector-sources/CRS112-8G-4S-IN.xml) |
| `CRS125-24G-1S-2HnD-IN` | [SVG](vector-sources/CRS125-24G-1S-2HnD-IN.svg) | [XML](vector-sources/CRS125-24G-1S-2HnD-IN.xml) |
| `CRS125-24G-1S-IN` | [SVG](vector-sources/CRS125-24G-1S-IN.svg) | [XML](vector-sources/CRS125-24G-1S-IN.xml) |
| `CRS125-24G-1S-RM` | [SVG](vector-sources/CRS125-24G-1S-RM.svg) | [XML](vector-sources/CRS125-24G-1S-RM.xml) |
| `CRS210-8G-2S+IN` | [SVG](vector-sources/CRS210-8G-2S%2BIN.svg) | [XML](vector-sources/CRS210-8G-2S%2BIN.xml) |
| `CRS212-1G-10S-1S+IN` | [SVG](vector-sources/CRS212-1G-10S-1S%2BIN.svg) | [XML](vector-sources/CRS212-1G-10S-1S%2BIN.xml) |
| `CRS226-24G-2S+IN` | [SVG](vector-sources/CRS226-24G-2S%2BIN.svg) | [XML](vector-sources/CRS226-24G-2S%2BIN.xml) |
| `CRS226-24G-2S+RM` | [SVG](vector-sources/CRS226-24G-2S%2BRM.svg) | [XML](vector-sources/CRS226-24G-2S%2BRM.xml) |
| `RB1000` | [SVG](vector-sources/RB1000.svg) | [XML](vector-sources/RB1000.xml) |
| `RB1000U` | [SVG](vector-sources/RB1000U.svg) | [XML](vector-sources/RB1000U.xml) |
| `RB1100Hx2` | [SVG](vector-sources/RB1100Hx2.svg) | [XML](vector-sources/RB1100Hx2.xml) |
| `RB250GS` | [SVG](vector-sources/RB250GS.svg) | [XML](vector-sources/RB250GS.xml) |
| `RB4011iGS+RM` | [SVG](vector-sources/RB4011iGS%2BRM.svg) | [XML](vector-sources/RB4011iGS%2BRM.xml) |

Rackmount drawings use a consistent 1U scale where applicable. Connection points are provided for the depicted network interfaces and console ports where applicable. The RB1000 is depicted as a bare-board view.

### Catalogue expansion — batch 01 (awaiting review)

| Model | Vector artwork | Individual library |
| --- | --- | --- |
| `CCR2004-16G-2S+` | [SVG](vector-sources/CCR2004-16G-2S%2B.svg) | [XML](vector-sources/CCR2004-16G-2S%2B.xml) |
| `CRS305-1G-4S+IN` | [SVG](vector-sources/CRS305-1G-4S%2BIN.svg) | [XML](vector-sources/CRS305-1G-4S%2BIN.xml) |
| `CRS309-1G-8S+IN` | [SVG](vector-sources/CRS309-1G-8S%2BIN.svg) | [XML](vector-sources/CRS309-1G-8S%2BIN.xml) |
| `CRS310-8G+2S+IN` | [SVG](vector-sources/CRS310-8G%2B2S%2BIN.svg) | [XML](vector-sources/CRS310-8G%2B2S%2BIN.xml) |
| `CSS106-5G-1S` | [SVG](vector-sources/CSS106-5G-1S.svg) | [XML](vector-sources/CSS106-5G-1S.xml) |
| `CSS610-8G-2S+IN` | [SVG](vector-sources/CSS610-8G-2S%2BIN.svg) | [XML](vector-sources/CSS610-8G-2S%2BIN.xml) |
| `E50UG` | [SVG](vector-sources/E50UG.svg) | [XML](vector-sources/E50UG.xml) |
| `L009UiGS-RM` | [SVG](vector-sources/L009UiGS-RM.svg) | [XML](vector-sources/L009UiGS-RM.xml) |
| `RB5009UG+S+IN` | [SVG](vector-sources/RB5009UG%2BS%2BIN.svg) | [XML](vector-sources/RB5009UG%2BS%2BIN.xml) |
| `RB5009UPr+S+IN` | [SVG](vector-sources/RB5009UPr%2BS%2BIN.svg) | [XML](vector-sources/RB5009UPr%2BS%2BIN.xml) |

### Catalogue expansion — batch 02

| Model | Vector artwork | Individual library |
| --- | --- | --- |
| `RB4011iGS+5HacQ2HnD-IN` | [SVG](vector-sources/RB4011iGS%2B5HacQ2HnD-IN.svg) | [XML](vector-sources/RB4011iGS%2B5HacQ2HnD-IN.xml) |
| `RBwAPG-5HacD2HnD-BE` | [SVG](vector-sources/RBwAPG-5HacD2HnD-BE.svg) | [XML](vector-sources/RBwAPG-5HacD2HnD-BE.xml) |
| `S53UG+5HaxD2HaxD-TC&R11e-LTE7` | [SVG](vector-sources/S53UG%2B5HaxD2HaxD-TC%26R11e-LTE7.svg) | [XML](vector-sources/S53UG%2B5HaxD2HaxD-TC%26R11e-LTE7.xml) |
| `RBLtAP-2HnD&R11e-LTE&LR8` | [SVG](vector-sources/RBLtAP-2HnD%26R11e-LTE%26LR8.svg) | [XML](vector-sources/RBLtAP-2HnD%26R11e-LTE%26LR8.xml) |
| `LtAP-5HaxT2HaxD&EG120K-EA` | [SVG](vector-sources/LtAP-5HaxT2HaxD%26EG120K-EA.svg) | [XML](vector-sources/LtAP-5HaxT2HaxD%26EG120K-EA.xml) |
| `RB411AR` | [SVG](vector-sources/RB411AR.svg) | [XML](vector-sources/RB411AR.xml) |
| `RB922UAGS-5HPacD` | [SVG](vector-sources/RB922UAGS-5HPacD.svg) | [XML](vector-sources/RB922UAGS-5HPacD.xml) |
| `RBSXTG-5HPacD-HG` | [SVG](vector-sources/RBSXTG-5HPacD-HG.svg) | [XML](vector-sources/RBSXTG-5HPacD-HG.xml) |

### Catalogue expansion — batch 03

| Model | Vector artwork | Individual library |
| --- | --- | --- |
| `FTC11XG` | [SVG](vector-sources/FTC11XG.svg) | [XML](vector-sources/FTC11XG.xml) |
| `FTC21-ups` | [SVG](vector-sources/FTC21-ups.svg) | [XML](vector-sources/FTC21-ups.xml) |
| `PL7510Gi` | [SVG](vector-sources/PL7510Gi.svg) | [XML](vector-sources/PL7510Gi.xml) |
| `RB750GL` | [SVG](vector-sources/RB750GL.svg) | [XML](vector-sources/RB750GL.xml) |
| `RB751U-2HnD` | [SVG](vector-sources/RB751U-2HnD.svg) | [XML](vector-sources/RB751U-2HnD.xml) |
| `RB911-5HnD` | [SVG](vector-sources/RB911-5HnD.svg) | [XML](vector-sources/RB911-5HnD.xml) |
| `RB711-2Hn` | [SVG](vector-sources/RB711-2Hn.svg) | [XML](vector-sources/RB711-2Hn.xml) |
| `L22UGS-5HaxD2HaxD-15S` | [SVG](vector-sources/L22UGS-5HaxD2HaxD-15S.svg) | [XML](vector-sources/L22UGS-5HaxD2HaxD-15S.xml) |
| `RBSXTR` | [SVG](vector-sources/RBSXTR.svg) | [XML](vector-sources/RBSXTR.xml) |
| `RB911G-5HPnD-QRT` | [SVG](vector-sources/RB911G-5HPnD-QRT.svg) | [XML](vector-sources/RB911G-5HPnD-QRT.xml) |
| `RBSXT2nDr2` | [SVG](vector-sources/RBSXT2nDr2.svg) | [XML](vector-sources/RBSXT2nDr2.xml) |

## Roadmap

The project is transitioning to a vector-only library; raster models are no longer the focus.

The following models were previously marked as completed for the planned v1.5 release in the original roadmap but are not included in the current combined XML. This preserves the maintainer's original roadmap without implying these models have been newly released.

<details>
<summary>Planned v1.5 models awaiting publication (22)</summary>

- RB3011UiAS-RM
- RB952Ui-5ac2nD (hAP ac lite)
- RBcAPGi-5acD2nD (cAP ac)
- RB962UiGS-5HacT2HnT (hAP ac)
- RBD52G-5HacD2HnD-TC (hAP ac²)
- RB2011iL-IN
- RB1100
- RB1100AH
- CRS326-24G-2S+RM
- RB750Gr3 (hEX)
- RB941-2nD (hAP lite)
- RB760iGS (hEX S)
- CCR1009-7G-1C-1S+
- FiberBox
- RB2011iL-RM
- RB2011iLS-IN
- CCR1009-7G-1C-PC
- RB2011UiAS-IN
- RB2011UiAS-RM
- RB1100AHx2-LM
- RB1200
- RB1100AHx2

</details>

All 22 named devices previously unchecked in the roadmap are included in the new contribution, along with the RB4011iGS+RM. Suggestions for additional models are welcome.

## Contributing

- Use SVG vector artwork rather than embedding a raster photograph.
- Match the actual interface layout, chassis proportions and hardware revision using official product photographs where possible.
- Prefer full-resolution manufacturer reference images (`_xl.webp` where available), and record the reference in the photo-reference list.
- Include a standalone SVG, a single-device XML library and the corresponding entry in the combined library.
- Check for overlapping labels, clipped elements and correctly positioned connection points; test the library in draw.io before release.
- Open an issue or pull request with the model name and details of any hardware revision or corrections.

## Accuracy and attribution

The illustrations are intended for network documentation, not as engineering or mechanical drawings. Hardware revisions, lettering and small physical details may differ. The contributed assets have undergone reference-based review, but comprehensive visual QA and live draw.io import testing remain outstanding; see the [photo-reference review](vector-sources/PHOTO-REFERENCES.md) for details.

Original project by [HugoFiermein](https://github.com/HugoFiermein), with community contributions. MikroTik product names and branding identify the illustrated equipment; manufacturer photographs are linked as references, not embedded in the contributed vector drawings.

## Catalogue automation: Checkpoint and resume

The existing queue is preserved. See [batch summary](catalogue/BATCHES.md), [device-level production state](catalogue/production-state.json) and [checkpoint workflow](catalogue/WORKFLOW.md). Batches 01 and 02 are committed and available for optional review. Batch 03 is in progress. [Research handoff](catalogue/research/batch-02.md) supplies official product-page starting points. Fully verified individual devices may be committed as atomic checkpoints within an incomplete batch; no partial batch is treated as complete. Existing artwork and upstream roadmap are unchanged.
