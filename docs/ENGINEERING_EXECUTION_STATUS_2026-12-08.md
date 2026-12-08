# FlexPassport RK3588 Rev B — Engineering Execution Status
Date: 2026-12-08
KiCad: 10.0
Authority project: FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING

## Executive result
The audit stages were executed against the authority schematic, netlist, PCB and the previous peripheral placement trial. The original authority PCB and schematic were not modified. The previous placement trial is not approved for promotion. Full synchronization, placement and routing are blocked by measured schematic/PCB parity conflicts and by incomplete USB-A/USB-C assembly options.

## 1. Footprint validation
- Schematic components in exported netlist: 1,082
- Components with assigned footprint: 1,082
- Unique assigned footprint IDs: 114
- Unique symbol/footprint pairs checked: 239
- Unique pairs successfully loaded from the project/global footprint libraries: 239
- Missing footprint library files: 0
- Missing symbol pad numbers in the assigned footprints: 0
- Eight missing front-courtyard cases are NT1–NT8 net-tie footprints; these are intentional special footprints and need not have a conventional courtyard.
- Repeated pad numbers exist on 21 references. These require package-specific review because split thermal pads, shell pads and multi-pad exposed-pad patterns can legitimately repeat numbers. They are not automatically errors.
- This is a local library/file/pad-coverage audit, not a blanket manufacturer-package certification. Datasheet land pattern, solder-mask/paste, ball/lead dimensions, exposed-pad thermal design and connector board-edge geometry still require package-specific verification.

High-risk spot checks:
- RK3588 footprint: 34 × 34 grid, 0.65 mm pitch, 23 mm package body; consistent with the RK3588 package family drawing. Final land diameter and BGA escape rules still require the package/PCB design guide check.
- Samsung K4UBE3D4AA LPDDR4X: footprint uses the 200-ball 10 × 15 mm arrangement and 0.8 × 0.65 mm pitch. The library description calls the land diameter preliminary; do not treat it as final until the Samsung land-pattern recommendation is confirmed.
- TPS26744E-Q1: 32-pin 5 × 5 mm VQFN with exposed pad is represented. Verify thermal-via and paste-window implementation against TI guidance before fabrication.
- GCT USB1070-30-B Type-A connector: local footprint is explicitly named Candidate and still needs final board-edge/retention-tab check.

Detailed machine-readable report:
FOOTPRINT_PACKAGE_PAD_AUDIT_2026-12-08.json

## 2. ERC warning review
Live KiCad ERC result:
- Errors: 0
- Warnings: 9

The nine warnings are isolated single-node labels:
- RK_USB2A1_D_N and RK_USB2A1_D_P: unused RK3588 USB20_HOST1 pins
- RK_USB20_HOST0_RAW_N and RK_USB20_HOST0_RAW_P: unused RK3588 USB20_HOST0 pins
- RK_USB_PD_GPIO3_PA_PWM and RK_USB_PD_GPIO6_PA_SYNC: TPS26744E-Q1 Port-A PWM/SYNC functions
- RK_USB_PD_GPIO7_I2C2_SCL and RK_USB_PD_GPIO8_I2C2_SDA: TPS26744E-Q1 I2C2 controller interface
- RK_DEBUG_VTREF: isolated debug-reference link

Do not suppress these warnings blindly. HOST0/HOST1 can be marked no-connect only if the design intentionally leaves those two extra USB2 PHYs unused. The TPS26744E pins must either connect to the external DC/DC power stage or be configured as unused for a deliberately 5-V-only source. Debug VTREF must be checked against the debug connector/test-point intent.

Live ERC report:
ERC_LIVE_RECHECK_20261208.rpt

## 3. USB-A and USB-C PD circuit review
The schematic contains 54 components across the USB-C/PD and USB-A sheets. 25 are marked DNP/HOLD. The ports are therefore not currently complete for assembly.

### USB-C input
- J1 is GCT USB4105-GF-A-120, a USB 2.0 Type-C receptacle used as a power-input connector.
- U1 is TPS25730ADREFR.
- The connector is a 5-A-rated power connector, but its data interface is USB 2.0 only. Treat it as a PD power-input port, not a USB 3.x data port.

### USB-C output / PD source
- J5 is Amphenol 12401610E4#2A, a 24-contact USB 3.2 Gen 2 connector.
- U51 is TPS26744E-Q1; U52 is TPS2553-Q1.
- R312 = 28.7 kΩ. The TI TPS2553 current-limit table gives approximately 0.9 A nominal (roughly 0.825–0.989 A across the listed limits) for this setting.
- The VBUS source is the fixed 5-V rail through R305/U52. No populated programmable DC/DC stage is connected to the controller's PA_PWM, PA_SYNC or I2C2 pins. Therefore this circuit is not presently a 9/15/20-V programmable PD output.
- R310 is a DNP 0-Ω link between TPS26744E PA_PPEXT and U52 EN. With R310 open and the EN pulldown fitted, the VBUS load switch remains disabled.
- R320/R322 are DNP USB2 data-path links. D1–D4 are DNP ESD devices. VBUS sense and HPD links are also marked HOLD/DNP.
- J5 connector mismatch: the fitted part number 12401610E4#2A is specified by Amphenol as a 1.00-mm PCB-thickness top-mount variant. This authority board is 1.60 mm thick. Do not approve the current J5 footprint for the 1.60-mm board.
- Amphenol's product-family catalogue lists 12401826E412A as the 1.6-mm-PCB variant, but its product page gives a conflicting PCB-thickness range. Resolve this manufacturer-document discrepancy and obtain/derive the exact 12401826E412A footprint before changing J5.

### USB-A host
- J1801 is GCT USB1070-30-B, but it is marked DNP/HOLD.
- U53 is TPS2553-Q1; R317 = 28.7 kΩ, approximately 0.9 A nominal current limit. This is consistent with a 900-mA USB 3 host power budget, not a 3-A charging port.
- R315 is a DNP 0-Ω enable link. With the pulldown fitted and R315 open, U53 is disabled.
- R324/R325 are DNP USB2 data-path links.
- C1801/C1802 are DNP USB3 transmitter AC-coupling capacitors.
- D5/D8 are DNP ESD devices; R687/R688 VBUS-sense components are also DNP/HOLD.
- Therefore the Type-A connector and its associated data/power path are not currently assembly-ready.

### USB power recommendation
Keep the USB-A host at 5 V / 900 mA unless the system power budget and connector path are redesigned. For USB-C, choose one target:
1. 5-V-only source with the existing approximately 0.9-A current limit and no external DC/DC; or
2. Full multi-voltage PD/PPS source (for example 5/9/15/20 V) with a properly rated programmable DC/DC, power-path switch/eFuse, current sensing, thermal design and the required TPS26744E control connections.

Do not advertise a higher PDO than the hardware can safely supply.

## 4. Schematic-to-PCB synchronization
Live KiCad PCB schematic-parity DRC:
- Total parity issues: 571
- Missing footprints/components: 199
- Extra PCB footprints: 199
- Footprint/symbol mismatches: 100
- Net conflicts: 60
- Symbol-field mismatches: 11
- Duplicate-footprint findings: 2 (blank-reference footprint cases)

The 60 net conflicts include real rail/signal differences on existing reference components, not just cosmetic net-name differences. Examples include C1003, C1070/C1071 and multiple DDR/SDMMC-related resistors/capacitors. Blindly updating the PCB from the current schematic could overwrite the existing PCB-authoritative power and signal connectivity.

Decision: do not run mass Update PCB from Schematic yet. First reconcile the protected RK3588, LPDDR4X and RK806 component/pin/net mapping, then map new peripheral components and remove/resolve obsolete schematic-only and PCB-only references.

Live parity report:
DRC_LIVE_AUTHORITY_PARITY_20261208.json

## 5. Real placement
Authority PCB:
- 516 footprints
- 21,583 routed track segments
- 2,426 vias
- 192 zones
- 8 copper layers
- 1.60-mm board thickness

The previous filtered placement trial is not suitable for promotion:
- 551 footprints
- 2,592 DRC violations versus 2,505 on the authority PCB
- 111 unconnected items versus 78 on the authority PCB

The trial adds 35 footprint records, but 27 are DNP. This does not constitute a complete visible component layout. Preserve the existing RK3588/LPDDR4X/RK806 placement and routing.

## 6. DRC and routing
Fresh board-only DRC:
- Authority PCB: 2,505 violations, 1,473 errors, 1,032 warnings; 78 unconnected items.
- Previous filtered trial: 2,592 violations; 111 unconnected items.

The authority PCB already has a large baseline DRC backlog. Do not claim fabrication readiness or route new peripheral signals until the baseline violations are classified and the new placement can be shown not to worsen the protected core.

Reports:
- DRC_LIVE_AUTHORITY_20261208.json
- DRC_LIVE_FILTERED_TRIAL_20261208.json

## Required gates before editing the authority PCB
1. Confirm the USB-C PD output target: 5 V / approximately 0.9 A only, or full multi-voltage PD/PPS.
2. Resolve J5 connector/footprint compatibility for the 1.60-mm PCB. The current 12401610E4#2A footprint is not approved for this board thickness.
3. Approve the USB-A connector J1801 and the complete DNP population list.
4. Reconcile the 60 net conflicts and 100 footprint/symbol mismatches while preserving PCB-authoritative RK3588, LPDDR4X and RK806 routing.
5. Only then transfer components, place all active parts inside the board outline, and compare DRC/unconnected counts against the authority baseline.

## File integrity
No changes were made to the original authority .kicad_pcb or .kicad_sch during this audit. Only audit scripts and reports were created.


## 2026-12-08 Rev B power-stage completion update

- U54 TPS55288QWRPMRQ1 external power stage integrated: two EVM-reference MOSFETs, 4.7 uH inductor, input/output capacitor banks, bootstrap/VCC capacitors, 10 mOhm output shunt, compensation, FSW/MODE/ILIM/CDC and control passives.
- U54 control starting values: FSW 49.9 kOhm, MODE 20 kOhm, ILIM 20 kOhm, CDC 150 kOhm, COMP 56.2 kOhm + 4.7 nF + 100 pF.
- U55 TPS259470ARPWR output eFuse integrated with 174 kOhm / 10 kOhm OVLO divider, 750 Ohm ILM, 2.2 nF dV/dt and ITIMER, AUXOFF status and FLT fault monitoring.
- Upstream TPS25730A ADCIN3 code 5 and ADCIN4 code 3 set the intended 20 V / 5 A sink profile. U2 ILM resistor R10 is 560 Ohm.
- VBUS discharge path uses U120 2N7002, U51 PB_LQD/GPO2, R879 2.2 kOhm / 1206 and R880 100 kOhm gate pulldown. U55 AUXOFF is pulled up with 100 kOhm.
- Latest ERC: 0 errors, 5 existing isolated-label warnings. No new power-stage ERC warnings remain.
- Trial schematic and evidence are in USB_C_PD_60W_TRIAL_REV_B. Authority schematic and PCB are unchanged.
- Not completed: trial PCB placement/routing, DRC, switching-loop review, thermal analysis, manufacturer package validation, transient/ESD tests and hardware power testing.
- GitHub review branch: https://github.com/jewel3g/FlexPassport/tree/usb-c-pd-60w-trial-rev-b
- Draft PR: https://github.com/jewel3g/FlexPassport/pull/13

## 2026-12-08 16:09 CET: unused-pin ERC cleanup

- Latest KiCad 10.0.8 ERC for the Rev B trial: **0 errors, 0 warnings** (`hardware/USB_C_PD_60W_TRIAL_REV_B/ERC_AFTER_UNUSED_PIN_CLEANUP.rpt`).
- The five earlier isolated-label warnings were resolved explicitly, not hidden: unused RK3588 USB Host0/Host1 pins were marked No Connect; the isolated debug VTREF label was removed and the DNP R500 pin was marked No Connect.
- Updated trial child sheets: `020_03_RK3588_Core_devices_1.kicad_sch` and `091_RK_GPIO_Debug_passives_1.kicad_sch`.
- Added `USB_UNUSED_SIGNALS_DISPOSITION.md` to document the decisions and limitations.
- This cleanup does **not** implement or expose a new USB-A host connector. No USB-A connector was added in this pass.
- Changes remain confined to the separate Rev B trial. The authority schematic and PCB remain unchanged.
- This ERC result is schematic-only. Trial PCB placement/routing, PCB DRC, switching-loop review, thermal analysis, manufacturer package qualification, transient/ESD tests and hardware power testing remain open.

## 2026-12-08 16:09 CET: unused-pin ERC cleanup

- Latest KiCad 10.0.8 ERC for the Rev B trial: **0 errors, 0 warnings** (`hardware/USB_C_PD_60W_TRIAL_REV_B/ERC_AFTER_UNUSED_PIN_CLEANUP.rpt`).
- The five earlier isolated-label warnings were resolved explicitly, not hidden: unused RK3588 USB Host0/Host1 pins were marked No Connect; the isolated debug VTREF label was removed and the DNP R500 pin was marked No Connect.
- Updated trial child sheets: `020_03_RK3588_Core_devices_1.kicad_sch` and `091_RK_GPIO_Debug_passives_1.kicad_sch`.
- Added `USB_UNUSED_SIGNALS_DISPOSITION.md` to document the decisions and limitations.
- This cleanup does **not** implement or expose a new USB-A host connector. No USB-A connector was added in this pass.
- Changes remain confined to the separate Rev B trial. The authority schematic and PCB remain unchanged.
- This ERC result is schematic-only. Trial PCB placement/routing, PCB DRC, switching-loop review, thermal analysis, manufacturer package qualification, transient/ESD tests and hardware power testing remain open.
