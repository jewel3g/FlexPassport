# FlexPassport USB-C PD/PPS 60 W Trial Rev B
Date: 2026-12-08
Status: Trial snapshot created; U54 package geometry verified against TI RPM0026A land-pattern coordinates. Power-stage and protection integration remain engineering-review items. Authority schematic and PCB were not modified.

## 1. Trial integrity
- Created this separate trial folder from the authority project.
- Copied the hierarchical schematic root and 52 child schematic sheets, project configuration and local TPS55288 symbol/footprint library.
- Baseline trial schematic netlist export with KiCad CLI 10.0.8 completed successfully (exit code 0; 2,335,697-byte netlist).
- Authority PCB remains 17,152,583 bytes, last modified 2026-12-05 02:36:10.
- Authority schematic remains 36,481 bytes, last modified 2026-12-07 20:17:29.
- No authority PCB or schematic changes were made.

## 2. U54 package and footprint validation

Device: TPS55288QWRPMRQ1, TI package RPM0026A / VQFN-HR, 26 terminals.

Verified:
- 26 SMD pads found; 26 unique pad numbers; continuous pad numbering 1–26.
- All 26 pad centers compared against the TI example land-pattern coordinates from drawing 4224618/A. Result: 0 coordinate mismatches at 0.002 mm comparison tolerance.
- Exposed pads 24, 25 and 26 are present and separately numbered.
- Each exposed pad is 0.375 x 1.425 mm, matching the TI land-pattern dimensions.
- Their left-to-right mapping is pad 24 = PGND, pad 25 = SW2, pad 26 = VOUT.
- Perimeter pad orientation and pin-1 corner agree with the TI top-view package drawing.
- Package body drawing is 4.1/3.9 x 3.6/3.4 mm; current footprint fabrication outline is nominal 4.0 x 3.5 mm.
- STEP model file exists at 3dmodels/TPS55288QWRPMRQ1/TPS55288QWRPMRQ1.stp (413,372 bytes), and the footprint references it using ${KIPRJMOD}.

Still open:
- Visual 3D model alignment has not yet been confirmed in KiCad 3D Viewer.
- Footprint currently uses default mask/paste behavior. Set/verify the NSMD solder-mask opening to TI's 0.05 mm maximum all-around guidance in the actual board fabrication setup.
- Confirm stencil apertures against TI's RPM0026A stencil example (0.1 mm stencil). Pads 24–26 are already three separate paste apertures because they are separate footprint pads; paste reduction and corner treatment remain to be reviewed.
- The footprint is geometry-verified against the example land pattern, but not yet released for manufacturing.

TI package references:
- TPS55288-Q1 datasheet SLVSFQ7A, package drawing 4224618/A, RPM0026A.
- TI datasheet board-layout and stencil-design examples.

## 3. U54 electrical pin map and corrected interface

| Pin | Name | Trial net / treatment |
|---:|---|---|
| 1 | DR1L | External buck-side low-side MOSFET gate |
| 2 | DR1H | External buck-side high-side MOSFET gate |
| 3 | VIN | SHARED_20V_PROTECTED |
| 4 | EN/UVLO | Controlled enable from U51-configured GPIO, with UVLO divider / fail-safe default |
| 5 | SCL | U51 I2C2_SCL |
| 6 | SDA | U51 I2C2_SDA |
| 7 | DITH/SYNC | U51 PA_SYNC through series damping option; verify clock level and timing |
| 8 | FSW | Frequency-setting resistor to AGND |
| 9 | PGND | Power ground |
| 10 | AGND | Quiet analogue ground; join PGND at TI-recommended point |
| 11, 26 | VOUT | Converter output before U55 |
| 12 | ISP | Positive side of output current-sense resistor |
| 13 | ISN | Negative side of output current-sense resistor |
| 14 | FB/INT | Internal-feedback fault indication, or external feedback input. It is not a dedicated power-good pin. |
| 15 | MODE | Mode / I2C address strap per TI table |
| 16 | CDC | Current-sense-derived cable-droop compensation output. Do not label it IOUT or use it as an arbitrary monitor without validating the CDC function. |
| 17 | ILIM | Average inductor-current limit programming resistor |
| 18 | COMP | Loop-compensation network |
| 19 | VCC | Local ceramic capacitor to AGND per datasheet |
| 20 | BOOT2 | Bootstrap capacitor to SW2 |
| 21, 25 | SW2 | Integrated boost-leg switching node |
| 22 | BOOT1 | Bootstrap capacitor to SW1 |
| 23 | SW1 | External buck-leg switching node |
| 24 | PGND | Power ground exposed pad |

Corrections to the previous Rev A concept:
- TPS55288-Q1 integrates the two boost-leg MOSFETs only. Two external N-channel MOSFETs are required for the buck leg, driven by DR1H and DR1L.
- The inductor connects SW1 to SW2.
- U54 does not expose a dedicated PG pin. In internal feedback mode, FB/INT can indicate faults. Use U51 VBUS sensing / controlled sequencing to establish output readiness.
- Output-current telemetry is available through the TPS55288 I2C interface. The CDC pin is used for cable-droop compensation and is not a generic IOUT output.
- PA_SYNC maps to U54 DITH/SYNC pin 7, not a separate SYNC pin.
- U51 I2C2 SCL/SDA map to U54 pins 5/6. Verify bus pull-up rail, I2C address selected by MODE, and bus loading before connection.
- U51 PA_PWM may control EN/UVLO only after confirming the chosen GPIO configuration, polarity, default state and startup sequence.

## 4. 60 W power-stage design requirements

Output target:
- Fixed PDOs: 5 V / 3 A, 9 V / 3 A, 15 V / 3 A, 20 V / 3 A.
- PPS: 3.3–20 V, maximum 3 A, with hard 60 W cap.
- Never advertise 5 A at J5.

Power-stage blocks required:
1. U54 TPS55288-Q1.
2. Two external buck-side N-MOSFETs. Select voltage rating, RDS(on), gate charge, thermal resistance and package after switching-node overshoot and loss calculations.
3. L1 between SW1 and SW2. TI's application example uses 4.7 uH and lists high-current candidates such as Coilcraft XAL1010-472ME, Vishay IHLP5050EZER4R7 and Sumida 125CDMCCDS-4R7MC. These are candidates, not final BOM approvals.
4. Input ceramic capacitance close to VIN and the buck-leg switching FET/PGND return. TI's example uses 4 x 10 uF at VIN.
5. Output ceramic capacitance close to VOUT and PGND. TI's example uses 4 x 22 uF.
6. BOOT1-to-SW1 and BOOT2-to-SW2 bootstrap capacitors.
7. ISP/ISN output current-sense resistor. TI's typical application uses 10 mOhm; verify the programmed current-limit register and resistor dissipation for 3 A.
8. FSW resistor, ILIM resistor, COMP network, CDC network, MODE strap and VCC capacitor using the exact TI design equations / selected switching frequency.
9. Output eFuse U55 after U54, then J5 VBUS.

The TI datasheet's 4.7 uH / 10 mOhm inductor examples and 4 x 10 uF / 4 x 22 uF capacitor examples are reference starting points. They are not yet confirmed for this board's 20 V input, 20 V / 3 A output, thermal environment or available area. Final component values require loss, ripple, transient, saturation and thermal calculations.

Layout constraints:
- Minimize SW1 and SW2 copper area and trace length.
- Place VIN input capacitors immediately adjacent to the switching FET and PGND return.
- Keep output capacitors close to VOUT and PGND.
- Route ISP/ISN as a tight Kelvin pair.
- Separate AGND and PGND routing and join at the TI-recommended VCC capacitor terminal.
- Use thermal vias beneath PGND and separate VOUT copper/via area as recommended by TI.
- Do not route high-current switch-node copper through the RK3588 / LPDDR reference core region.

## 5. U55 output protection review

Candidate remains TPS259470ARPWR. TI orderable data confirms this exact part is VQFN-HR package RPW, 10 pins, not a generic TSSOP package.
- Operating input range: 2.7–23 V; absolute maximum 28 V.
- 20 V operation leaves only 3 V of operating headroom.
- U55 is downstream of U54 and upstream of J5 VBUS.
- Verify pin map, OVLO threshold, current-limit resistor, ITIMER and DVDT using the TPS25947 Rev C datasheet before placing the device.
- Candidate 22 V OVLO must be tolerance-analysed and coordinated with converter OVP, USB-C VBUS sense and transients. Do not assume it is safe merely because nominal output is 20 V.
- Candidate 910 ohm ILM resistor is provisional only. Confirm current-limit min/max over temperature and tolerances.
- U52 TPS2553-Q1 is not suitable in the 20 V output path; keep it out of the programmable VBUS power path.
- Add appropriately rated VBUS capacitors and low-capacitance ESD devices on CC and data lines.

## 6. Upstream 100 W input audit

Current authority design is not 100 W capable as presently configured:
- TPS25730A sink configuration is effectively 20 V / 3 A (60 W).
- Existing U2 TPS25947 input eFuse ILM setting is approximately 3.27 A using the earlier calculated value.
- Therefore the current input path cannot guarantee a 60 W USB-C output while the RK3588 board is powered.

Required rework before advertising 60 W:
- Validate TPS25730A ADCIN3/ADCIN4 codes against the current datasheet for 4.5 A operating / 5 A maximum.
- Validate a 20 V / 5 A PD source and 5 A e-marked input cable.
- Recalculate U2 current-limit resistor and thermal dissipation. Earlier 620 ohm value is only a candidate, not approved.
- Review UL recognition constraints for the selected U2 resistor/current-limit setting.
- J1 is reported as a 5 A-rated connector; verify the exact manufacturer drawing and assembly conditions.
- Firmware must enforce a shared input power budget. At 60 W output and 90–95% converter efficiency, the converter draws approximately 63.2–66.7 W, leaving only about 33.3–36.8 W for the RK3588 system and other loads from a 100 W source.
- Reduce USB-C PDO/APDO availability when input contract or measured system load cannot support it.

## 7. Existing USB-C source-side blockers

- J5 connector currently uses a 1.0 mm board-thickness variant while the PCB is 1.6 mm. Do not approve the current footprint until the exact 1.6 mm part/drawing is verified.
- Existing C747 is 4.7 uF / 10 V on the source VBUS path; it is not suitable for 20 V VBUS. Review every capacitor on the programmable VBUS net and use adequately derated voltage ratings.
- U51 PA_VBUS is currently direct-connected to J5 VBUS. TI PMP23501 reference firmware expects VBUS divided by two; add/verify the 100 kOhm / 100 kOhm divider and filter against the controller datasheet/configuration.
- Populate appropriate ESD protection for CC, USB2 and SuperSpeed signals.
- Keep USB-A on the separate 5 V SHARED_5V_PERIPH path.

## 8. Stage status

| Stage | Status |
|---|---|
| U54 pad numbering and coordinate comparison | PASS: 26/26, no coordinate mismatch |
| U54 exposed pads 24/25/26 | PASS: separate PGND/SW2/VOUT pads |
| U54 3D model file path | PASS: file exists; visual alignment not yet checked |
| U54 solder mask and stencil | OPEN: explicitly verify NSMD 0.05 mm and stencil apertures |
| U54 placement/wiring in trial schematic | NOT YET DONE |
| Full 60 W power-stage calculations and BOM | OPEN |
| U55 eFuse package family | PASS: exact orderable is 10-pin RPW |
| U55 thresholds and resistor values | OPEN |
| Upstream 100 W sink and eFuse | BLOCKED pending ADCIN / ILM / thermal validation |
| ERC / DRC after integration | NOT RUN; no integration edits made |

## 9. TI references
- TPS55288-Q1 datasheet SLVSFQ7A: https://www.ti.com/lit/ds/symlink/tps55288-q1.pdf
- TPS25947 datasheet: https://www.ti.com/lit/ds/symlink/tps25947.pdf
- TPS26744E-Q1 product and datasheet: https://www.ti.com/product/TPS26744E-Q1
- TI PMP23501 reference design: https://www.ti.com/tool/PMP23501
- TPS259470ARPWR orderable package information: https://www.ti.com/product/TPS25947/part-details/TPS259470ARPWR

This trial is an engineering review artifact, not a production release. Do not promote it to the authority schematic or PCB until all OPEN and BLOCKED items are resolved and validated.

## 10. U54 trial schematic integration update (2026-12-08 15:02)

Completed in the separate trial copy:
- Added U54 TPS55288QWRPMRQ1 symbol to child sheet 056_09_RK_USB_C_DP_devices_1.kicad_sch.
- Assigned the project-local TPS55288QWRPMRQ1 footprint.
- Connected U54 pins 3, 4, 5, 6 and 7 to the intended shared input, U51 enable GPIO, U51 I2C2 SCL/SDA and U51 PA_SYNC nets.
- Assigned explicit named trial nets to all remaining pins, including the duplicate power pads and switching nodes.
- KiCad CLI exported the full hierarchical trial netlist successfully. U54 appears as one component with all 26 pins.
- Netlist verification confirms:
  - Pin 3 VIN -> SHARED_20V_PROTECTED
  - Pin 4 EN/UVLO -> RK_USB_PD_GPIO3_PA_PWM
  - Pin 5 SCL -> RK_USB_PD_GPIO7_I2C2_SCL
  - Pin 6 SDA -> RK_USB_PD_GPIO8_I2C2_SDA
  - Pin 7 DITH/SYNC -> RK_USB_PD_GPIO6_PA_SYNC
  - Pins 9 and 24 -> U54_PGND
  - Pins 11 and 26 -> U54_VOUT_RAW
  - Pins 21 and 25 -> U54_SW2
  - Pin 23 -> U54_SW1
- KiCad CLI exported the modified 056 sheet to SVG successfully.

Trial ERC:
- 0 errors, 21 warnings.
- The baseline trial snapshot had 0 errors and 9 warnings.
- 15 new isolated-label warnings correspond to U54 power-stage pins that are intentionally awaiting the external MOSFETs, inductor, input/output capacitors, bootstrap capacitors, current-sense resistor and control passives.
- Three pre-existing single-ended warnings were resolved by connecting the U51 PA_SYNC and I2C2 signals to U54.
- Do not suppress these warnings. They should disappear as the power-stage components are connected or remain as justified intentional no-connects.

Not yet completed:
- External buck MOSFETs, L1, capacitors, current-sense resistor and compensation/configuration network are not yet placed.
- U55 has not yet been placed. Its symbol/footprint must be imported and verified before integration.
- U51 IN/PP5V separation, PA_VBUS divider and 20 V capacitor rating corrections remain pending in the trial.
- Upstream TPS25730A 5 A configuration and U2 eFuse ILM changes remain unapproved.
- No PCB placement, routing, DRC or thermal analysis has been run for the new power stage.

Updated stage status:
| Stage | Status |
|---|---|
| U54 pad numbering and coordinate comparison | PASS: 26/26, no coordinate mismatch |
| U54 exposed pads 24/25/26 | PASS |
| U54 3D model path | File present; visual alignment not checked |
| U54 solder mask and stencil | OPEN |
| U54 trial schematic symbol and net mapping | PASS: 26 pins in exported netlist |
| U54 external power stage | OPEN: components and calculations not yet complete |
| U55 eFuse | OPEN: not yet placed |
| Upstream 100 W input | BLOCKED pending ADCIN / ILM / thermal validation |
| Trial ERC | 0 errors, 21 warnings; 15 relate to incomplete U54 passive power stage |
| PCB placement / routing / DRC | NOT RUN for this integration |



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
