# USB-C PD/PPS 60 W Trial Rev B: engineering status

**Review date:** 2026-12-08  
**Status:** Isolated trial only. Not approved for promotion to the authority schematic or PCB, and not a manufacturing release.

## Scope and integrity

The USB-C PD/PPS 60 W work was carried out in a separate local trial snapshot. The FlexPassport authority schematic and PCB were not modified by this trial. The local review snapshot, pin-map CSV, ERC report, netlist XML and exported sheet SVG remain in the engineering workspace; detailed electrical design artifacts are not published in this public repository.

## U54 TPS55288-Q1 checks

- Device: TPS55288QWRPMRQ1, TI RPM0026A VQFN-HR, 26 terminals.
- Footprint comparison: 26 of 26 pad centers match the TI drawing 4224618/A example land pattern at the stated 0.002 mm comparison tolerance.
- Exposed pads 24, 25 and 26 are separate pads and map to PGND, SW2 and VOUT respectively.
- The 3D model file exists, but visual alignment in KiCad 3D Viewer is still unverified.
- Solder-mask opening and stencil aperture review remain open; the footprint is not released for manufacturing.

## Schematic and netlist

U54 is present in the exported hierarchical trial netlist with all 26 pins. Verified control/input assignments include:

| U54 pin | Signal | Trial net |
|---:|---|---|
| 3 | VIN | SHARED_20V_PROTECTED |
| 4 | EN/UVLO | RK_USB_PD_GPIO3_PA_PWM |
| 5 | SCL | RK_USB_PD_GPIO7_I2C2_SCL |
| 6 | SDA | RK_USB_PD_GPIO8_I2C2_SDA |
| 7 | DITH/SYNC | RK_USB_PD_GPIO6_PA_SYNC |

The remaining pins have explicit trial net names for the switching nodes, grounds, bootstrap connections, current-sense pins and configuration/control network. Those names do not mean the external components have been implemented.

## ERC result

**0 errors, 21 warnings.**

- 20 isolated-pin-label warnings: 15 relate to U54 nets awaiting their external power-stage components; 5 are existing isolated labels on debug/USB signals.
- 1 off-grid endpoint warning identifies U54 pin 1 (DR1L) at the symbol connection endpoint. This must be corrected and ERC rerun; do not dismiss it as an intentional no-connect.
- The warnings have not been suppressed.

## Remaining engineering work

1. Correct the U54 pin 1 off-grid endpoint and rerun ERC.
2. Add and verify the external buck-side high-/low-side MOSFETs, SW1-to-SW2 inductor, input/output capacitors, BOOT1/BOOT2 capacitors, ISP/ISN current-sense resistor, and FSW/ILIM/COMP/CDC/MODE/VCC networks.
3. Calculate switching losses, current ripple, saturation margin, current-limit behavior, transient response and thermal performance for the actual 20 V input and up-to-20 V/3 A output envelope.
4. Integrate and validate U55 output eFuse, including package pin map, OVLO, current limit, timer and slew-rate settings.
5. Recheck the upstream USB-C sink contract and input eFuse. The current input path is not yet demonstrated to support simultaneous 60 W output plus board load.
6. Review J5 connector thickness compatibility, 20 V VBUS capacitor voltage ratings, VBUS sensing divider, CC/data ESD and 5 A cable/connector requirements.
7. Run ERC, DRC, electrical/thermal checks and board-level placement/routing review after integration.

## Power and release constraints

The intended source output ceiling is 20 V / 3 A (60 W); do not advertise 5 A output. A 60 W output requires more than 60 W at the input after converter losses, leaving limited power for the RK3588 system. Firmware power budgeting and PDO/APDO derating are required.

**Decision:** Keep Rev B as a review-only trial. Do not copy it into the authority design until the open checks above are resolved and independently verified.
