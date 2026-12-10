# Rev D priority execution audit — 2026-12-09

## Current execution decision
The priority order is accepted. This pass completed additional read-only endpoint and mechanical-clearance audits. The PCB file itself remains unchanged. No pad nets, footprints, positions, copper, zones, board outline, or routes were modified.

## Priority 1 — 60 net conflicts / identity map
- 60 mismatching pad records across 40 references.
- New endpoint topology files:
  - `_evidence/REV_D_NET_CONFLICT_ENDPOINT_TOPOLOGY.csv`
  - `_evidence/REV_D_NET_CONFLICT_PAD_NEIGHBOURHOOD.json`
  - scripts: `audit_conflict_endpoint_topology.py`, `audit_conflict_pad_neighbourhood.py`
- The pad-neighbourhood scan finds nearby track geometry at 9 of 60 conflicting pads; 51 have no track segment within the conservative pad/track proximity envelope.
- Five pads have an existing board-net track passing through the pad centre:
  - C1201.1 — VDDQ_DDR_S0, schematic wants SLIM_SD_3V3.
  - C1202.1 — VDDQ_DDR_S0, schematic wants SLIM_SD_3V3.
  - R1201.2 — VDDQ_DDR_S0, schematic wants SLIM_SD_D0.
  - R1202.2 — VDDQ_DDR_S0, schematic wants SLIM_SD_D1.
  - R1203.2 — VDDQ_DDR_S0, schematic wants SLIM_SD_D2.
These are not safe net-label changes. Their existing VDDQ_DDR_S0 copper is attached at the pad centre. They must be handled as component/route topology changes, with DDR connectivity preserved and rerouted around the replacement topology where necessary. Several other pads are near DDR tracks and require exact DRC/zone connectivity analysis before any changes.

## Priority 2 — RK3588 / RK806 geometry
- RK3588: 1,088/1,088 pad numbers and 1,088/1,088 centres match. Board land size is about 0.30mm; solder-mask and paste process remains unapproved pending fabricator/assembler confirmation. Preserve the current BGA land geometry meanwhile.
- RK806: 69-pad board pattern does not match the currently assigned library footprint. It remains NOT APPROVED. Rebuild the correct 68-lead plus exposed-pad land pattern from the package drawing, including stencil and mask, before migrating the fanout.

## Priority 3 — DDR preservation
- Existing selected Trial6 board copy remains byte-identical to the source.
- 129/129 DDR signal endpoint groups previously verified remain unchanged.
- No DDR tracks, vias, zones, or BGA fanout have been modified.
- The VDDQ_DDR_S0 pad conflicts above must not be "fixed" by simply assigning SDMMC nets; that would alter existing power/DDR connectivity.

## Priority 4 — USB-C PD power stage
The stage is still absent from the PCB. The Rev B schematic includes U51–U55, Q5401/Q5402, L5401, C5401–C5416 and R5401–R5417. Do not scatter/place these components until the power-stage block is mechanically planned and the component footprints are manufacturer-qualified. The MOSFET footprint remains a trial candidate. High-current input/output loops, Kelvin sense, SW1/SW2 loops, ground return, thermal path and connector keepouts require a coordinated block placement. No footprints were added and no schematic-to-PCB update was run.

## Priority 5 — left board-edge clearance
Fresh Edge.Cuts measurement confirms the 80×120mm nominal board outline with rounded 5mm corners. RK3588 centre is (28.000, 63.000)mm; package body is 23×23mm. Straight-edge body margins are:
- left: 16.5mm (fails 20mm requirement by 3.5mm)
- right: 40.5mm
- top: 51.5mm
- bottom: 45.5mm

The required left edge position is x = -3.5mm relative to the present x = 0 edge, with the left-side corner geometry extended consistently. Not applied in this audit.

## Priority 6 — sync, routing, DRC
Blocked pending the above safety gates. No Update PCB from Schematic was run; no net names or component identities were changed; no copper routing, zone refill, or DRC cleanup was performed. Baseline remains ERC 0 errors/0 warnings; PCB DRC 2,379 violations, 499 unconnected, 0 shorts; schematic/PCB parity 569 issues including 60 net conflicts. Do not describe the project as synchronized or DRC-clean.

## Next controlled sequence
1. Freeze a 40-reference identity disposition with source component identity, actual physical footprint, pad endpoints, current net, target net, and attached copper/zone connections. Resolve obsolete/reused references without relabeling live DDR/power copper.
2. Approve RK3588 mask/paste with fabricator; author a dedicated correct RK806 footprint and stencil, then verify every pad centre/size/orientation.
3. Preserve all 129 matched DDR signal routes and verify full DDR topology after every later operation.
4. Reserve a contiguous PD power-stage placement region, validate connector/mechanical constraints and manufacturer land patterns, then place the entire stage as a block.
5. Extend left outline by 3.5mm and verify package-body clearance, corner radii, board-edge clearances, and mechanical enclosure fit.
6. Only then perform controlled sync/routing changes and run fresh ERC, parity, DRC, short, unconnected, zone-fill and DDR endpoint checks.
