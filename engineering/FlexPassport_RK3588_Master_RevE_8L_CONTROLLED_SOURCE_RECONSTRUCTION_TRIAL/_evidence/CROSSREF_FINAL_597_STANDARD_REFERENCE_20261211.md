# RevE standard-reference cross-reference — 2026-12-11

Live PCB SHA-256: `7ae8ecc628f995db7e7e11fdc045936b881f02ed0ba3a7950fcfef77622f925d`
Rockchip reference PCB SHA-256: `207f20222f50dddc2e6ebf76b75033c1b1343ba9acc542b1f03a9adb1a931ed4`

## Verified reference identities

- Existing PCB footprints: **597**
- Verified against Rockchip reference by exact reference, value, and pad geometry: **513**
- Of those, exact pad-to-net agreement with the reference PCB: **508**
- Remaining reference-net label differences: **8**, all on the RK_NETR45_2–RK_NETR48_2 group and confirmed in the latest schematic.
- PCB footprints not matched to the Rockchip reference PCB by reference/value/geometry: **84**

## Standard references applied to the schematic

- **19** confirmed schematic reference corrections applied.
- **66** symbol instances updated across 8 sheets.
- No duplicate references; all mapped values, footprints, UUIDs, and pin connectivity preserved.
- ERC completed with zero violations.

## Remaining synchronization blockers

- Exact PCB/schematic reference overlap after renumbering: **66**.
- Same-reference electrical matches: **27**.
- Same-reference electrical mismatches: **39** — 35 reference collisions plus 4 major IC pin-map discrepancies.
- PCB footprints still without an exact latest-schematic reference match: **531**.
- Value differences among same-reference overlaps: **31**.

The four UUID-confirmed core devices are correctly identified, but their latest schematic pin-to-net maps still disagree with the PCB. The remaining 35 reference collisions and 531 unmatched PCB footprints must be reconciled before a PCB update or any missing-footprint placement.

## Preservation

No PCB footprint, position, rotation, track, via, zone, or copper connectivity was changed. No PCB synchronization or component placement was performed.
