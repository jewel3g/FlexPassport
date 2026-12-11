# RK806-1 datasheet V1.4 reconciliation

**Date:** 2026-12-11  
**Project:** FlexPassport_RK3588_6L_From_Schematic_20261207  
**Device reference in this project:** U27 (not U2200)  
**Status:** RK806 identity/symbol/footprint updates applied; electrical and fabrication release remains on HOLD.

## Source files

- `Downloads\RK806 datasheet V1.4.pdf` — Rockchip RK806 datasheet, Rev 1.4.
- `Downloads\RK806-1.zip` — supplied RK806-1 symbol and QFN68 footprint library.
- The ZIP footprint is a third-party CAD land-pattern source, not a Rockchip-issued recommended PCB land-pattern drawing. The Rockchip datasheet specifies package dimensions and pin assignment, but does not define the complete copper/mask/stencil land pattern.

## Changes applied to the active project

### 1. U27 footprint

- Added project-local `RK806-1.pretty` library and registered it in `fp-lib-table`.
- Active board footprint ID is now:
  `RK806-1:ArtInChip_QFN-68-1EP_7x7mm_P0.35mm_EP5.49x5.49mm`.
- U27 remains on **B.Cu at 90 degrees**. The supplied front-side footprint was transformed for this placement and the pad numbering was checked.
- Updated 68 perimeter lands from the old 0.55 x 0.25 mm geometry to the supplied library's 0.84 x 0.17 mm geometry (34 pads each orientation, 0.35 mm pitch).
- Exposed pad 69 remains 5.49 x 5.49 mm.
- Preserved the existing nine 1.48 x 1.48 mm exposed-pad paste apertures.
- Preserved tracks, vias, zones, board origin and DDR routing. No copper routing was manually changed.
- The supplied footprint's 0.102 mm local solder-mask expansion created 56 new solder-mask bridge DRC errors at this pitch. That expansion was not adopted; the project-local variant uses 0 mm local mask margin pending confirmation of the fabricator's mask rules.

### 2. U27 symbol and pin definitions

- Added project-local `RK806-1.kicad_sym` and registered it in `sym-lib-table`.
- Updated the active multi-unit symbol in `Cluster_Rev05.kicad_sym` and the embedded schematic symbol to match RK806 V1.4 pin names and electrical types.
- Corrected the control-pin names to MOSI/SDA, MISO/PWRCRTL3, CLK/SCL, CS, EXT_EN, PWRCRTL2 and PWRCRTL1.
- Set input, output, bidirectional and power pin types from the datasheet.
- Pins 36 and 51 are represented as passive in the symbol because they are duplicate SW2/SW1 terminals on the same electrical net as pins 35/50; this avoids false output-to-output ERC errors while retaining the pin mapping.
- Pins 2 SYNC and 3 SYNC_CLK remain no-connects. This matches the single-PMIC typical application diagram; do not connect them speculatively.

### 3. VCC13/VCC14 supply rail — deliberately not changed

The active design still has:

- U12 = RT8097CHGB, input from RK_VCC4V0_SYS.
- R60 = 100 kΩ from output to FB.
- R55 = 120 kΩ from FB to GND.
- Nominal U12 output = 0.6 x (1 + 100/120) = **1.1 V**.
- That rail feeds U27 pins 9 VCC14 and 13 VCC13.

A trial change to R55 = 39 kΩ (about 2.14 V output) was rejected and is **not active**. RK806 V1.4 provides programmable VCC13/VCC14 undervoltage thresholds of 0.6, 0.8, 1.0 or 1.2 V, with a 0.6 V reset default. Therefore the existing 1.1 V feed may be intentional, but it is not signed off until the actual OTP threshold selection, NLDO dropout at load, total current and U12 start timing via EXT_EN are verified. The datasheet's typical application diagram shows VCC13/VCC14 on Vsys, so the project's lower-voltage implementation needs explicit validation.

The rejected 2.14 V candidate and its change log are retained separately for traceability; they must not be used as the active design.

## Validation

| Check | Result |
|---|---:|
| Schematic ERC | 0 violations |
| PCB DRC after zone refill and schematic parity | 540 violations |
| Unconnected items | 499 |
| Schematic-parity issues | 109 |
| Clearance violations | 499 |
| Copper-edge-clearance violations | 25 |
| Drill-out-of-range violations | 16 |
| U27 unconnected items | 0 |
| U27 schematic-parity issues | 0 |

The active DRC count matches the pre-change baseline; no new DRC count regression was introduced. Zone refill was tested without saving a refill-modified board and produced the same totals.

The new U27 perimeter pad gap is **0.18 mm**, while the active project rule is **0.20 mm**. The DRC still reports 36 U27-related clearance violations at 0.18 mm actual versus 0.20 mm required. Do not relax the rule until the PCB fabricator confirms its minimum copper spacing.

## Release blockers

1. Obtain fabricator approval for 0.18 mm pad-to-pad copper spacing and the 0 mm local solder-mask expansion.
2. Confirm the exact RK806-1 OTP settings, especially VCC13_UVSEL/VCC14_UVSEL and the power-up sequence.
3. Validate U12's 1.1 V output against NLDO dropout, load current, thermal limits and EXT_EN timing.
4. Resolve the remaining 499 clearance, 25 copper-edge-clearance, 16 drill-range and 109 schematic-parity findings.
5. Complete the planned U1000 and LPDDR identity/pin/power checks before release.

## Backups and reports

- Modified schematic/library/board files have `.pre_RK806_DS14_20261211.bak` backups.
- Final reports: `RK806_DS14_FINAL_ERC.json`, `RK806_DS14_FINAL_DRC.json`, `RK806_DS14_FINAL.net.xml`.
- The active board has not been fabrication-signed-off or released.
