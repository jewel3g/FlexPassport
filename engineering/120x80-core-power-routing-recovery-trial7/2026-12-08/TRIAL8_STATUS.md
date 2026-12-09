# Trial 8 — RK3588 core, DDR and power-only PCB extraction

**Status: WIP — NOT FOR FABRICATION.** This is a separate PCB-only trial revision. No schematic file was opened, edited, or committed.

## Source and geometry
- Reference PCB: `E:\PCB_DESIGN\RK3588_H1R0_Exact_Reference.kicad_pcb`
- Placement translation to the existing FlexPassport coordinate frame: +28.000 mm X, +63.000 mm Y.
- RK3588 physical package bounds in Trial 8: X 15.436398–40.563602 mm; Y 50.436398–75.563602 mm.
- Exact protected margin: 20.000 mm on all four sides.
- Protected region: X -4.563602–60.563602 mm; Y 30.436398–95.563602 mm.
- Protected-region size: 65.127204 × 65.127204 mm.
- Copper layers: 8.

## Preserved scope
- 326 footprints whose physical envelope intersects the protected region.
- DDR signal net set derived from U3800/U3801: 182 nets.
- PMIC net set derived from U2200 (excluding GND): 51 nets.
- Kept 455 footprints, 20,548 track/via objects, and 40 copper zones.
- Kept local GND zones only where they intersect the protected core or power-system envelope.
- Removed 61 unrelated footprints from the reference layout.
- Original relative placement and routing geometry were translated without scaling or rotation.

## Board outline
The original 120 × 80 mm envelope was extended only on sides that required more space. The right edge remains at X=120.000 mm.

- New outline centerline coordinates: X -17.355130 to 120.000000 mm; Y -2.851025 to 108.644564 mm.
- New board dimensions: **137.355130 × 111.495589 mm**.
- Extensions: left 17.355130 mm; top 2.851025 mm; right 0 mm; bottom 28.644564 mm.
- The retained track/footprint envelope has an additional 0.500 mm margin to the outline. Zone-fill edge-clearance violations remain in DRC and must be resolved before fabrication.

## Target comparison

| Target | Trial 8 | Difference |
|---|---:|---:|
| 100 × 69.85 mm | 137.355 × 111.496 mm | +37.355 × +41.646 mm |
| 120 × 80 mm | 137.355 × 111.496 mm | +17.355 × +31.496 mm |

## Connectivity and DRC
KiCad 10.0.8 DRC was run with all severities, all track errors, zone refill, and board save.

- Trial 8: **2,225 violations; 128 unconnected items**.
- Reference-board baseline with the same project-rule profile: **2,271 violations; 138 unconnected items**.
- Trial 8 is 46 violation entries and 10 unconnected items lower than the reference baseline, but it is not electrically closed.
- Trial 8 still reports 40 shorting items, 499 clearance violations, 10 copper-edge-clearance violations, 199 track-width violations, 199 hole-clearance violations, and 199 items-not-allowed errors.
- Unconnected items include DDR/power nets (notably VDDQ_DDR, VDD2_DDR_S3 and VCC4V0_SYS). These are blocking electrical issues, not accepted manufacturing waivers.
- The 0.0889 mm minimum trace / 0.3 mm via / 0.1998 mm drill / 0.2 mm hole-clearance project thresholds reflect the reference geometry profile; the remaining violations are not suppressed.

## Files
- `FlexPassport_RK3588_CORE_DDR_POWER_TRIAL8_FINAL.kicad_pcb`
- `FlexPassport_RK3588_CORE_DDR_POWER_TRIAL8_FINAL.kicad_pro`
- `TRIAL8_CORE_DDR_POWER_BUILD_REPORT_FINAL.json`
- `TRIAL8_CORE_DDR_POWER_DRC_FINAL_2026-12-09.json`
- `build_trial8_core_ddr_power.py`

**Acceptance gate:** Do not manufacture or merge this trial until the DDR and PMIC power rails are electrically closed, all shorts/clearance/edge-clearance errors are resolved, and a fresh full DRC passes.
