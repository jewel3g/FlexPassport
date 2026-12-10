# Rev D source PCB selection report

**Project:** FlexPassport RK3588 Rev D 8-layer synchronization trial  
**Selection status:** Best available source selected; full synchronization gate NOT passed.

## Selected source

`E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING\FlexPassport_RK3588_120x80_TRIAL6_CLEAN_LAYOUT_RECOVERY.kicad_pcb`

SHA-256: `fc33e8a100ecf04f8eda362e7494b9465bb34a5b53d53803eb87450e5302e966`

The Rev D project PCB is a byte-identical copy of this source. No source-board copper, tracks, vias, zones, footprints or outline were changed.

## Why this candidate was selected

| Candidate | Footprints | Track + via objects | Vias | Zones | DRC violations | Unconnected | Shorts |
|---|---:|---:|---:|---:|---:|---:|---:|
| Trial 6 clean-layout recovery (selected) | 597 | 5,766 | 409 | 192 | 2,379 | 499 | **0** |
| Rev A routed candidate | 516 | 21,583 | 2,426 | 192 | 2,505 | 78 | 45 |
| DDR power-complete trial | 597 | 5,766 | 409 | 308 | 2,643 | 499 | 0 |
| GitHub peripheral recovery Trial 3 | — | — | — | — | 2,626 | 214 | 74 |
| GitHub Trial 7 | — | — | — | — | 2,600 | 499 | 199 |
| GitHub Trial 8 | — | — | — | — | 2,225 | 128 | 40 |

The selected Trial 6 source has the same verified DDR signal routing as the more heavily routed Rev A candidate, but it has no shorting-item DRC findings and more placed footprints. It also has fewer zones and fewer DRC violations than the DDR power-complete duplicate.

GitHub revisions were inspected. The main, reconciliation and USB-C PD Rev B branches did not provide a superior complete PCB. Trial 7 and Trial 8 contain shorting-item violations; Trial 9 removes copper zones and is not an acceptable 8-layer power-integrity source.

## Structural inspection

- 597 footprints
- 5,357 track segments
- 409 vias
- 192 copper zones
- 8 copper layers: F.Cu, In1.Cu, In2.Cu, In3.Cu, In4.Cu, In5.Cu, In6.Cu and B.Cu
- 80 × 120 mm nominal outline
- RK3588 U1000, two Samsung LPDDR4X packages U3800/U3801, and RK806 U2200 are present

## Identity and DDR connectivity mapping

| PCB reference | Rev B schematic reference | Component | Pad mapping |
|---|---|---|---:|
| U1000 | U28 | RK3588 | 1,088/1,088 |
| U3800 | U29 | Samsung K4UBE3D4AA-MGCL LPDDR4X | 200/200 |
| U3801 | U30 | Samsung K4UBE3D4AA-MGCL LPDDR4X | 200/200 |
| U2200 | U27 | RK806-1 | 69/69 |

**DDR signal topology:** 129/129 signal-net endpoint groups match exactly. The source contains 4,739 DDR-related track/via objects, including 186 DDR vias. The two LPDDR package pad numbers, centers and pad sizes match the Rev B footprint geometry.

Across the four mapped core devices, 148 of 161 multi-endpoint net groups match. There remain 19 board-only and 13 schematic-only core endpoint groups, mainly involving PMIC and power-rail connectivity. These are documented in `REV_D_CORE_NET_TOPOLOGY_AUDIT.json`.

## Fresh validation on the Rev D copy

- Schematic ERC: **0 errors, 0 warnings**
- PCB DRC: **2,379 violations**
- Unconnected items: **499**
- Shorting-item violations: **0**
- Schematic-to-PCB parity: **569 issues**
  - 199 missing footprints
  - 199 extra footprints
  - 100 footprint-symbol mismatches
  - 60 net conflicts
  - 11 footprint-symbol field mismatches

The previous 1,078 pad/net mismatch count came from a rejected layout-transfer candidate. It does not describe this selected Trial 6 source. The selected source's current KiCad parity run reports 60 explicit net conflicts; these are listed in `REV_D_NET_CONFLICTS.csv`.

## Important geometry and integration gates

- RK3588 pad centers match 1,088/1,088, but the board pads are 0.29997 mm square while the Rev B master footprint pads are 0.34 mm square. The master footprint specifies a 0.102 mm solder-mask margin; the board pads have no local mask-margin override.
- The Samsung LPDDR4X footprints match pad centers, pad sizes and mask settings.
- The RK806 pad numbers match 69/69, but the PCB footprint geometry does not match the current schematic footprint library. Only 1/69 pad centers and 0/69 pad sizes match the library definition. The library also has one additional unnumbered pad. A correct RK806 footprint definition must be established before changing that footprint or its copper.
- The RK3588 package body is 23 × 23 mm at (28, 63) mm. The nominal 80 × 120 mm board outline leaves 16.5 mm on the left side, short of the previously specified 20 mm protected margin by 3.5 mm. Only the left outline needs a 3.5 mm extension; this has not been applied.
- The Rev B USB-C PD stage is not on the selected PCB. U51, U54, U52, U53, U55, Q5401/Q5402 and the associated C54xx/R54xx parts are absent by reference from the board.

## Project created

`E:\PCB_DESIGN\FlexPassport_RK3588_Master_RevD_8L_SYNC_TRIAL`

The project contains the Rev B master schematic and its sheets/libraries, the selected Trial 6 PCB copy, the Trial 6 project settings, and the validation evidence under `_evidence`.

**No PCB synchronization update, footprint replacement, copper edit, zone refill, routing change or board-outline edit has been performed.** The source is selected, copied and validated as the best safe starting point; the blockers must be resolved before copper is changed.

### PD IC identity check

The five critical USB-C PD ICs were checked by part number against every PCB footprint value, not just by reference. No PCB footprint matches U51 TPS26744EAAQRHBRQ1, U52/U53 TPS2553QDBVRQ1, U54 TPS55288QWRPMRQ1 or U55 TPS259470ARPWR. They are genuinely absent from this PCB candidate.
