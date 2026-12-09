# FlexPassport peripheral placement recovery

**Status: WIP, NOT ACCEPTED, NOT COMPLETE**  
**Date:** 2026-12-08  
**Authority PCB:** `FlexPassport_RK3588_RevA.kicad_pcb`  
**Trial PCB:** `FlexPassport_RK3588_RevB_PERIPHERAL_RECOVERY_TRIAL3.kicad_pcb`

## Scope and preservation

- The authority PCB was used as the source and was not edited.
- The trial keeps the existing 121.08 mm × 131.75 mm board outline and 8 copper layers. No dimension or layer-count increase was made.
- Existing RK3588, DDR and RK806 placements, routing, vias and copper zones were retained. The trial adds peripheral footprints only.
- No existing external connector footprint was moved. The authority PCB contains no populated external connector references; new M.2/SIM footprints were placed at edge locations. RJ45 connector positions remain unassigned.

## Inventory reconciliation

The peripheral inventory contains 80 rows: 14 active and 66 DNP.

| Decision | Count |
|---|---:|
| Active footprints placed | 14 |
| DNP design-reserve footprints placed | 59 |
| DNP footprints held out | 7 |
| Total inventory rows reconciled | 80 |

The DNP flag was retained. The 59 DNP reserves are associated with the requested USB hub, Ethernet-controller and modem/SIM feature blocks. The seven held DNP references are:

- `D2001`: optional indicator LED
- `J2002`: optional NVMe socket
- `T2001`, `T2002`: Ethernet magnetics held until the RJ45 connector land patterns are selected
- `U2004`, `U2005`: optional audio block
- `U2006`: optional RS-485 block

The inventory lists `R2004`, but the integrated trial manifest uses `R2099`; the authority already contains `R2004`. The inventory row is therefore mapped to `R2099` to avoid duplicating the existing authority reference.

`NT2001` is a placed active net-tie footprint. KiCad's position-file export omits net-tie footprints, so its coordinates are not present in the pick-and-place CSV.

Two additional RJ45 mechanical references, `J2004` and `J2005`, are not assigned manufacturer parts or footprints. They remain explicit blockers.

## Placement and maps

The trial adds 73 footprints: 72 appear in the KiCad position export and one is the net-tie footprint `NT2001`. Large components were placed before support passives. M.2 Key-E, M.2 Key-B and Nano-SIM connectors remain on the front side; other components use both sides where the trial placement allowed.

Generated occupancy maps include copper, fabrication, courtyard and board-edge layers:

- `FREE_SPACE_MAP_FRONT_TRIAL3.svg`
- `FREE_SPACE_MAP_BACK_TRIAL3.svg`

The position and reconciliation data are:

- `PERIPHERAL_RECOVERY_TRIAL3_ALL_POSITIONS.csv`
- `PERIPHERAL_RECOVERY_TRIAL3_MANIFEST.csv`

These maps show the existing copper and footprint occupancy; blank regions are the remaining candidate space. They are not a routing-clearance signoff.

## Verification results

### DRC comparison

| Check | Authority baseline | Trial 3 | Change |
|---|---:|---:|---:|
| Total DRC violations | 2,505 | 2,626 | +121 |
| Unconnected items | 78 | 214 | +136 |
| Shorting items | 45 | 74 | +29 |
| Hole-to-hole violations | 0 | 6 | +6 |

The trial is **not accepted**. The new shorts are concentrated around the modem power block and the Ethernet-controller footprints. Key affected references include `L2002`, `NT2001`, `U2001`, `U2002`, `L2001`, `U2009` and `R2020`. The six new hole-to-hole violations involve the thermal-via footprint used by `U2001`. The added components are not routed, which explains the increase in unconnected items; electrical connectivity is not signed off.

The four missing custom footprint-library files used by the trial were restored to the working library. The trial DRC reports no new missing-library-footprint issues.

DRC files:

- `PERIPHERAL_RECOVERY_BASELINE_DRC.json`
- `PERIPHERAL_RECOVERY_TRIAL3_DRC.json`

### Footprint/package audit

The project-wide footprint audit reports 1,082 assigned footprints, zero missing footprints, 239 unique footprint-symbol pairs loaded and zero missing symbol pads. It also reports eight existing NTC references (`NT1`–`NT8`) without front courtyards.

Manufacturer package cross-checks completed for the principal parts:

- USB5744: 56-pin VQFN, 7 mm × 7 mm, 0.4 mm pitch, 4.6 mm exposed pad.
- RTL8125BG: 48-pin QFN, 6 mm × 6 mm, 0.4 mm pitch, approximately 4.3 mm exposed pad.
- TPS56637: 10-pin 3 mm × 3 mm VQFN-HR/RPA package.
- Amphenol MDT275E02001 and MDT420B01411: 67-contact M.2 connectors, 0.5 mm pitch, 0.8 mm PCB thickness.
- GCT SIM8060: six-contact hinged Nano-SIM, approximately 12.4 mm × 14 mm.
- Coilcraft XAL7070-332: 3.3 µH XAL7070 series.
- KEMET A700: 220 µF, 6.3 V, 7343/2817 package.

References:
- Microchip USB5744 datasheet: https://ww1.microchip.com/downloads/en/DeviceDoc/USB5744-Data-Sheet-DS00001855F.pdf
- Realtek RTL8125BG product information: https://www.realtek.com/Product/Index?cate_id=786&id=3962&menu_id=1008
- Texas Instruments TPS56637: https://www.ti.com/product/TPS56637
- Amphenol MDT275E02001: https://www.amphenol-cs.com/product/mdt275e02001.html
- Amphenol MDT420B01411: https://www.amphenol-cs.com/product/mdt420b01411.html
- GCT SIM8060 mechanical drawing: https://www.tme.eu/Document/cb0a1a43149419081a289087b1ef4c50/SIM8060-6-0-14-00A.pdf
- Coilcraft XAL7070-332: https://www.coilcraft.com/en-us/products/power/shielded-inductors/molded-inductor/xal/xal7070/xal7070-332/
- KEMET A700 datasheet: https://search.kemet.com/component-documentation/download/specsheet/A700V227M006PTE015

This is a principal-package cross-check, not certification of every footprint in the 80-entry inventory. The RJ45 connector footprints and Ethernet magnetics placement remain unverified.

## Remaining blockers before acceptance

1. Reposition the modem power and net-tie components away from existing protected copper without changing the validated core routing.
2. Resolve the `U2001`/`U2002` exposed-pad thermal-via and hole-clearance conflicts. Any footprint change must be mirrored in the trial schematic before parity signoff.
3. Select exact RJ45 connector manufacturer parts and footprints, then place `T2001`/`T2002` to match their mechanical positions.
4. Route the new peripheral nets and reduce the 214 unconnected items.
5. Run block-level DRC and connectivity checks, then full schematic-to-PCB parity.
6. Validate the remaining footprints against their exact manufacturer land patterns and resolve the eight existing NTC courtyard gaps.

**Do not promote this trial to the authority PCB or merge it as a completed design.** The current result is a reviewable placement WIP only.