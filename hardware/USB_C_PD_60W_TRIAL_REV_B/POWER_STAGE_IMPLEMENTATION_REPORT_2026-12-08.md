# FlexPassport USB-C PD/PPS 60W Trial: Power-Stage Implementation Report

**Date:** 2026-12-08  
**Scope:** Rev B trial schematic only  
**Authority design:** Unchanged. The authority schematic and PCB were not modified.

## Result

The U54 TPS55288-Q1 external power stage, U55 output eFuse, upstream 100W input configuration, and controlled VBUS discharge path are now integrated in the separate trial schematic.

**Latest KiCad ERC:** 0 errors, 5 warnings. The five remaining warnings are the existing single-pin global labels RK_DEBUG_VTREF, RK_USB2A1_D_N, RK_USB2A1_D_P, RK_USB20_HOST0_RAW_N, and RK_USB20_HOST0_RAW_P. No new power-stage ERC errors or warnings remain.

This is a schematic integration result, not a production qualification. PCB placement/routing, DRC, switching-loop review, thermal analysis, transient testing, and manufacturer footprint qualification are still open.

## U54: TPS55288QWRPMRQ1

### Implemented circuit

- Q5401/Q5402: external N-channel buck-side MOSFET pair, using the TPS55288 EVM reference device IPZ40N04S5L4R8ATMA1.
- L5401: 4.7 µH Coilcraft XAL1010-472MEB candidate.
- Input network: 68 µF / 50 V polymer, two 10 µF / 50 V X7R, and 1 µF / 50 V X7R.
- Output network before U55: 1 µF / 50 V X7R, four 10 µF / 50 V X7R, and 220 µF / 25 V polymer.
- Bootstrap: 100 nF / 50 V on each BOOT-to-switch node.
- VCC bypass: 4.7 µF / 16 V X7R.
- Current sensing: 10 mΩ series shunt between U54 VOUT and U55 IN.
- Compensation: 56.2 kΩ, 4.7 nF, and 100 pF.
- Control: FSW 49.9 kΩ, MODE 20 kΩ, ILIM 20 kΩ, CDC 150 kΩ, 100 kΩ EN pulldown, 33 Ω sync damping.
- Fault: U54 FB/INT is configured for internal-feedback mode and used as the fault-indicator output; it is not being used as an external feedback input. U54 fault and U55 FLT share a 10 kΩ pull-up to 3.3 V and U51 GPIO1.

### Output control target

- Fixed PDOs: 5 V, 9 V, 15 V, and 20 V, each limited to 3 A.
- PPS: 3.3 V to 20 V, limited to 3 A.
- Hardware output-current target: 3 A.
- With a 10 mΩ shunt, 30 mV corresponds to 3 A. Firmware must enable/configure the TPS55288 IOUT limit accordingly.

### Component qualification caveat

The MOSFETs and their custom footprint are trial candidates only. The EVM MOSFET is a 40 V part. Its voltage margin, switching-node overshoot, package land pattern, solder-mask/paste geometry, and availability must be reviewed before production. Do not treat the custom footprint as manufacturer-qualified.

The 4.7 µH inductor and capacitor MPNs/derating also require final datasheet and thermal checks. The values are EVM-based starting values, not a completed stability or loss calculation for this board.

## U55: TPS259470ARPWR output eFuse

- IN: USB_C_PD_OUT_20V_PRE_FUSE from U54 through the 10 mΩ current-sense path.
- OUT: RK_USB_A_VBUS, feeding J5.
- EN/UVLO: controlled by U51 PA_PPEXT, with a 100 kΩ pulldown.
- OVLO divider: 174 kΩ / 10 kΩ, both 0.1%; nominal threshold approximately 22.08 V. Using the device reference limits and resistor tolerances gives an estimated threshold window of approximately 21.72 V to 22.55 V.
- ILM: 750 Ω, approximately 4.45 A nominal current limit. U54 remains the 3 A operating-current limit.
- dV/dt: 2.2 nF.
- ITIMER: 2.2 nF.
- AUXOFF: pulled up to 3.3 V with 100 kΩ and monitored by U51 GPIO10. AUXOFF is a supply-status output, not the fault output.
- FLT: shared with U54 fault indication and monitored by U51 GPIO1.

U52 TPS2553 is DNP and its 5 V output is isolated from the 20 V J5 VBUS net. C747 is DNP because its 10 V rating is unsuitable for 20 V VBUS.

### Controlled VBUS discharge

The existing U120 2N7002 discharge FET is retained. U51 PB_LQD/GPO2 (pin 1) now controls RK_USB_A_DISCHARGE_EN. R880 provides a 100 kΩ gate pulldown. R879 is changed from 1 kΩ / 0805 to 2.2 kΩ / 1206, 0.25 W, for 20 V operation. With the 4.7 µF fitted J5-side capacitor, the estimated discharge from 20 V to 0.8 V is about 33 ms. This estimate must be rechecked against the final fitted capacitance and USB-C discharge requirements.

## Upstream 100W USB-C input

- U1 TPS25730A ADCIN3 is configured for code 5 using the 1.5 V LDO level.
- U1 ADCIN4 is configured for code 3 using the 162 kΩ / 38.3 kΩ divider.
- This is the intended 20 V / 5 A sink configuration, subject to the actual charger, 5 A e-marked cable, connector and controller configuration.
- U2 input eFuse ILM resistor R10 is 560 Ω. This is a nominal current-limit setting above the 5 A source contract; the USB-PD source contract remains the normal 5 A ceiling.
- J1 is the 5 A-rated USB-C input connector candidate.

At 20 V / 5 A, input power is 100 W. A 60 W output requires approximately 63–67 W input at 90–95% conversion efficiency. With a 20–30 W RK3588 system load, total input demand is approximately 83–97 W. Firmware must reduce the advertised/available output power when the measured system load or negotiated input contract leaves insufficient margin.

## ERC and connectivity evidence

- Latest ERC report: U54_U55_POWER_STAGE_ERC.rpt.
- Latest exported netlist: U54_U55_POWER_STAGE_NETLIST.xml (kept in the local trial folder).
- U54 pins 1–26 are represented in the netlist.
- U55 pins 1–10 are represented and connected to the intended input, output, control, status, timer and ground nets.
- U51 GPIO1 monitors the shared fault line; GPIO10 monitors U55 AUXOFF; PB_LQD/GPO2 controls the VBUS discharge FET.
- The old U52 5 V switch output is no longer connected to RK_USB_A_VBUS.

## Still open before PCB release

1. Validate Q5401/Q5402 exact package land pattern and select a production-qualified MOSFET with adequate VDS margin.
2. Validate U54 mask/paste, exposed pads, STEP alignment and orientation against the TI package drawing.
3. Validate U55 RPW0010A footprint and thermal pad against TI's drawing.
4. Confirm U54 loop stability, inductor saturation/ripple, MOSFET losses, capacitor DC-bias derating and output transients at 5/9/15/20 V, especially near VIN = VOUT.
5. Confirm U55 OVLO transient margin, current-limit tolerance, SOA, reverse-current behavior and fault timing.
6. Verify connector-side VBUS/CC/SBU/USB2/USB3 ESD and transient protection.
7. Perform PCB placement and routing around the switching loops, inductor, current shunt, input/output capacitors and ground returns.
8. Run trial PCB DRC and thermal analysis. No trial PCB has been created or routed yet, so these checks have not been run.
9. Confirm J5 exact connector variant and 1.60 mm board compatibility from the manufacturer's controlled drawing.
10. Validate the complete power budget and firmware foldback policy under worst-case RK3588 load.

## Change-control

All changes remain in USB_C_PD_60W_TRIAL_REV_B. The authority PCB and authority schematic were not edited or promoted. The five remaining ERC warnings are recorded, not suppressed.

[executed on device: DESKTOP-3RIF576 (bfbac76a-58e1-4b77-b9b1-a7b28e5214c8)]