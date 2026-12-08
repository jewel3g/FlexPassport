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

## Detailed electronics specification

### Processing and memory

| Parameter | Specification / target |
|---|---|
| CPU | 4 × Arm Cortex-A76 + 4 × Cortex-A55 |
| CPU peak frequency | Up to 2.4 GHz, subject to operating conditions |
| GPU | Arm Mali-G610 MP4 |
| NPU | Up to 6 TOPS (SoC rating) |
| Processor package | FCBGA1088L, 23 × 23 mm, 0.65 mm pitch |
| Memory devices | 2 × Samsung K4UBE3D4AA-MGCL LPDDR4X |
| Memory capacity | 8 GiB design target |
| Memory organization | Four 16-bit channels, eight byte lanes |

### Power architecture

RK806-based PMIC architecture with a nominal 4 V PMIC input rail. USB-C power delivery, input protection, power sequencing, local decoupling and regulator stability are design and validation priorities.

| Nominal DDR rail | Function |
|---|---|
| 0.60 V | LPDDR4X VDDQ and processor DDR I/O / clock supply |
| 1.10 V | Memory VDD2 and processor DDR CKE supply |
| 0.85 V | Processor DDR logic / MIF and digital PLL domains |
| 1.80 V | Memory VDD1 and analog PLL domain |

Voltage-domain grouping does not imply that all domains share a regulator.

### Peripheral and expansion design targets

| Interface | Intended function |
|---|---|
| USB-C | Power input and display connectivity under development |
| USB-A | External USB peripherals |
| HDMI | External display |
| MIPI DSI / CSI | Embedded display and camera |
| PCIe / NVMe | High-speed storage |
| SATA | Storage interface under evaluation |
| eMMC / microSD | Local storage and boot media |
| Ethernet | Wired networking |
| Wi-Fi / Bluetooth | Wireless networking; antenna integration pending |
| GPIO | 40-pin expansion concept |
| Debug | Serial console and hardware debug access under development |

Final port counts, lane assignments, connector pinouts and simultaneous interface availability are subject to schematic and layout verification.

### PCB engineering

- Board outline: 98.20 × 67.85 mm; area approximately 66.63 cm².
- Nominal thickness: 1.60 mm; final stackup subject to manufacturer approval.
- Six-layer routing target, with ten-layer alternatives investigated.
- Compact double-sided component placement and BGA escape optimization.
- Controlled-impedance routing, DDR byte-lane matching, continuous reference planes, power distribution and thermal coupling to the enclosure are engineering priorities.
- Final fabrication release requires connectivity, DRC, impedance, timing, power sequencing and mechanical clearance verification.

## Hardware development status — December 2026

- Processor and memory placement, BGA escape routing and power distribution are being optimized.
- Six-layer reference-layout techniques are being evaluated alongside higher-layer-count routing trials.
- DDR signal routing, power integrity, impedance control and peripheral integration remain engineering verification priorities.
- USB-C PD/PPS 60 W Rev B is an isolated review trial. U54 footprint geometry is checked, but the power stage, U55 output protection and upstream 100 W input path remain incomplete. Trial ERC: 0 errors and 21 warnings, including an off-grid U54 DR1L endpoint that must be corrected. See [USB-C PD/PPS 60 W trial status](docs/engineering/USB_C_PD_60W_TRIAL_REV_B_STATUS.md).
- Mechanical fit, thermal management and connector access must be verified against the final PCB.
- Fabrication release, electrical bring-up and system validation are pending.

Specifications are engineering targets, not verified production capabilities.

## Mechanical CAD

[Latest enclosure models](cad/Rev_I/) · [All enclosure revisions](cad/) · [Enclosure gallery](images/)

Engineering prototype. Detailed electrical design documentation is not publicly distributed.
