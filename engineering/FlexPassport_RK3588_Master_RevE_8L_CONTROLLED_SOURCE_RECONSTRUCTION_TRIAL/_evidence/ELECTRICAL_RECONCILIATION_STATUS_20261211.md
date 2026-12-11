# Electrical reconciliation status ? 2026-12-11

## Completed
- Resolved 35 reference collisions by moving the distinct custom schematic components to unused extension references: C5001?C5026 and R5007?R5015.
- Preserved component UUIDs, values, footprints and pin connectivity for all 35 renumbered symbols.
- Split the erroneous shared 1.8 V schematic net: U1000.V26 (EMMCIO_1V8) and U2200.25 (VOUT10) now form `RK_VCC_1V8_S3`, while U1000.N28/R27 and LPDDR VDD1 remain on `RK_1V8_PMU_DDR_S3`.
- Added PWR_FLAG `#FLG9003` to the new PMIC-fed rail.
- KiCad ERC after the rail split: exit code 0, no violations.

## Remaining / HOLD
- The board-to-schematic audit still identifies U1000, U2200, U3800 and U3801 as four device-level pin-map mismatches. Some differences are net-name aliases, DNU pads, series-resistor reference mapping, or intentional Kelvin net-tie separation; these must be classified endpoint-by-endpoint before further edits.
- Nine schematic net-tie footprints are confirmed absent from the live PCB: NT1?NT8 and NT5401. All are `on_board=yes` and have `NetTie:NetTie-2_SMD_Pad0.5mm` footprints. NT1?NT8 are not in BOM and are not DNP. Their placement and routing are not yet performed.
- The full component identity reconciliation remains partial: 513/597 PCB footprints are verified against the Rockchip reference by reference/value/pad geometry; 84 are unresolved or product extensions.
- 566 PCB footprints still have no exact reference match in the latest schematic. Do not interpret this as 566 missing components; identity mapping is incomplete.

## PCB preservation
- Live PCB SHA-256: `7ae8ecc628f995db7e7e11fdc045936b881f02ed0ba3a7950fcfef77622f925d`.
- No PCB footprints, positions, rotations, tracks, vias, zones or copper were modified in this pass.
- No PCB synchronization, placement, routing, DRC sign-off, commit or push was performed.

## Evidence
- `SCHEMATIC_IDENTITY_COLLISION_RENUMBER_20261211.json`
- `SCHEMATIC_1V8_RAIL_SPLIT_20261211.json`
- `CROSSREF_POST_1V8_RAIL_SPLIT_BOARD_TO_SCHEMATIC_20261211.csv`
- `CROSSREF_POST_1V8_RAIL_SPLIT_RETRY_NETLIST_20261211.xml`
- `CROSSREF_POST_1V8_RAIL_SPLIT_RETRY_ERC_20261211.json`
