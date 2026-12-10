# Rev E — Core GND repair batch 1

- Baseline commit: `7fdcad0`
- Branch: `reve-controlled-source-reconstruction-2026-12-10`
- Active project retained; no new project or revision created.

## Physical change

- Added one GND copper zone on `In1.Cu` (`L2-GND1`) using the existing board outline.
- Added 539 GND microvias, each 0.30 mm capture pad / 0.10 mm laser drill, blind from `F.Cu` to `In1.Cu`.
- Connected every GND pad on the four core devices to the L2 GND component:
  - U1000 RK3588: 422/422
  - U3800 LPDDR4X: 58/58
  - U3801 LPDDR4X: 58/58
  - U2200 RK806: 1/1
- No existing signal track or via was moved, deleted, or re-netted. Existing track/via UUIDs and footprint UUIDs were preserved byte-for-byte; only the new zone and via records were appended.

## Validation

| Check | Baseline | After batch | Result |
|---|---:|---:|---|
| Copper layers | 8 | 8 | Preserved |
| Existing track segments | 5,357 | 5,357 | Preserved |
| Existing vias | 409 | 409 retained + 539 new GND microvias | Preserved |
| Custom schematic ERC | 0 | 0 | Pass |
| PCB DRC violations | 2,379 | 2,379 | No increase; no reduction yet |
| DRC unconnected items | 499 | 499 | No reduction yet |
| Distinct pad objects in unconnected-item graph | 628 | 537 | Reduced by 91 |
| Short-circuit violations | 0 | 0 | No new shorts |

Protected DDR components `C1201`, `C1202`, `R1201`–`R1205` were verified unchanged. All pre-existing track and via UUIDs were preserved, so the previously verified 129/129 DDR signal endpoint groups, 1/1 DDR power endpoint group, and 4,739 existing DDR track/via objects remain unchanged.

## Manufacturing note

JLCPCB's published 8-layer HDI capability supports laser blind microvias in the 0.075–0.125 mm range and capture pads from 0.25 mm; the implemented 0.10 mm drill / 0.30 mm pad geometry is within those published dimensional capabilities. The published 8-layer HDI stackup identifier `JLCH081611Y2-1078A` was located. A matching **impedance-controlled 8-layer stackup** could not be verified in the public stackup list, so no impedance, clearance, or manufacturing design rules were changed. JLCPCB must confirm the actual 8-layer impedance stackup and L1–L2 dielectric before manufacturing release.

## Remaining work

This is a successful core-GND connectivity batch, not final PCB acceptance. The DRC total remains 2,379 and the DRC unconnected-item count remains 499; the 91-pad-object reduction is measurable but insufficient. Continue with the remaining GND components, PMIC/DDR power connections, and small validated DRC repair batches. Do not mark the board manufacturing-ready until all required checks pass.
