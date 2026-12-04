# FlexPassport

A compact embedded computing platform under development, combining a custom single-board computer with a minimalist enclosure and removable magnetic side panels.

![FlexPassport Rev I](images/FlexPassport_RevI_Studio_Actual.jpg)

## Dimensions

| Item | Length | Width | Height / thickness |
|---|---:|---:|---:|
| Enclosure Rev I | 100 mm | 69.85 mm | 13.6 mm |
| PCB | 98.20 mm | 67.85 mm | 1.60 mm nominal |

The enclosure matches the length and width of a conventional 2.5-inch SSD footprint.

## Hardware architecture

The primary hardware development path targets a Rockchip RK3588-based single-board computer for compact embedded Linux, edge computing and prototyping applications.

| Subsystem | Design target |
|---|---|
| Processor | Rockchip RK3588, heterogeneous ARM CPU architecture |
| Memory | 8 GB LPDDR4X target, two memory packages |
| Power management | RK806-based power architecture, sequencing and decoupling |
| Storage | eMMC, PCIe/NVMe and SATA integration under evaluation |
| Connectivity | USB, Ethernet and wireless connectivity |
| Multimedia | HDMI and MIPI display/camera interfaces under development |
| PCB | Compact multilayer layout; six-layer routing feasibility under investigation |
| Software | Embedded Linux target; board bring-up pending |

## Hardware development status — December 2026

- Processor and memory placement, BGA escape routing and power distribution are being optimized.
- Six-layer reference-layout techniques are being evaluated alongside higher-layer-count routing trials.
- DDR signal routing, power integrity, impedance control and peripheral integration remain engineering verification priorities.
- Mechanical fit, thermal management and connector access must be verified against the final PCB.
- Fabrication release, electrical bring-up and system validation are pending.

Specifications are engineering targets, not verified production capabilities.

## Mechanical CAD

[Latest enclosure models](cad/Rev_I/) · [All enclosure revisions](cad/) · [Enclosure gallery](images/)

Engineering prototype. Detailed electrical design documentation is not publicly distributed.
