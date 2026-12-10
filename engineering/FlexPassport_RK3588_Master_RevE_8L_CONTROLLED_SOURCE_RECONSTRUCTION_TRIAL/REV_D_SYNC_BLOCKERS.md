# Rev D synchronization blockers

**Status: HOLD — do not run Update PCB from Schematic or modify copper yet.**

The separate Rev D working project exists. Its PCB is an unchanged, hash-verified copy of the selected Trial 6 source. ERC is clean, and the baseline DRC has zero shorts, but the PCB is not synchronized to the Rev B master schematic.

## Blocking issues

1. **Core net topology is only partially compatible.**
   - 129/129 DDR signal endpoint groups match exactly.
   - 148/161 mapped core multi-endpoint groups match.
   - 19 board-only and 13 schematic-only endpoint groups remain.
   - The unmatched groups include PMIC SPI connections and DDR/power rails such as VDDQ_DDR, VDD2_DDR_S3, VCC1V8_PMU_DDR_S3, VDD_CPU_LIT_S0, VDD_GPU_S0, VDD_VDENC_S0 and 1.8 V / 0.75 V rails.
   - Do not resolve these by net-name substitution alone; compare actual endpoints and power-stage intent.

2. **KiCad schematic-to-PCB parity is not clean.**
   - 569 parity issues: 199 missing footprints, 199 extra footprints, 100 footprint-symbol mismatches, 60 net conflicts and 11 footprint-symbol field mismatches.
   - The 60 net conflicts are in `REV_D_NET_CONFLICTS.csv`. Example: board C1003 pad 1 is on VDD_GPU_S0 while the schematic assigns RK_VCC4V0_SYS. This is a real connectivity discrepancy unless a different component identity is proven.
   - The earlier 1,078 mismatch result belonged to a rejected layout-transfer PCB and must not be used as the current Trial 6 count.

3. **RK3588 footprint copper geometry differs from the Rev B master.**
   - All 1,088 pad numbers and pad centers map.
   - Board pads: 0.29997 × 0.29997 mm.
   - Rev B library pads: 0.34 × 0.34 mm.
   - Board local mask margin: unset; master library: 0.102 mm.
   - Do not enlarge pads or alter BGA fanout until clearances, solder-mask behavior and the original escape geometry are qualified.

4. **RK806 footprint definition is incompatible.**
   - U2200 → U27 pad-number mapping is 69/69.
   - Board footprint and current schematic library footprint are geometrically different: 69 board pads versus 70 library pads (one unnumbered library pad), only 1/69 pad centers match and 0/69 pad sizes match.
   - Find/approve the correct RK806 footprint from its package drawing before changing U2200 or its fanout.

5. **USB-C PD power stage has not been placed or routed.**
   - U51 TPS26744EAAQRHBRQ1, U54 TPS55288QWRPMRQ1, U52/U53 TPS2553, U55 TPS259470ARPWR, Q5401/Q5402, C5401–C5416 and R5401–R5417 are absent from the PCB by reference.
   - R5415 is absent; therefore the verified PA_SYNC route through R5415 to U54 cannot yet exist on this PCB.
   - The schematic's ERC-clean control connections do not prove PCB connectivity.

6. **Board DRC remains open.**
   - 2,379 violations.
   - 499 unconnected items.
   - 0 shorting-item violations.
   - Existing footprint keepouts and copper-zone issues must be reviewed before any route/zone edits. The Trial 6 audit attributes many “items not allowed” findings to footprint keepouts; do not delete those keepouts or isolated power-zone islands blindly.

7. **Protected margin is not yet met on the left edge.**
   - RK3588 package body: 23 × 23 mm, centered at (28, 63) mm.
   - Current nominal outline: 80 × 120 mm.
   - Left package-to-outline margin: 16.5 mm.
   - Required margin: 20.0 mm.
   - Left outline extension needed: 3.5 mm. No outline change has been made.

## Safe next sequence

1. Resolve the 60 net conflicts with validated component identity mapping and endpoint-level net mapping.
2. Approve the RK3588 and RK806 footprint geometry against their package drawings and fabrication constraints.
3. Preserve the 129 verified DDR signal routes, original BGA fanout and eight-layer stackup.
4. Extend only the left board edge by 3.5 mm to meet the protected margin, after checking edge-clearance rules.
5. Place and route the missing USB-C PD and remaining peripheral components in the Rev D copy.
6. Refill zones only after the copper/keepout plan is approved, then rerun ERC, DRC, short checks and full schematic-to-PCB parity.

Until these gates pass, the Rev D folder is a validated working copy and audit baseline—not a completed synchronized PCB.

8. **PD ICs are absent by component identity, not merely by reference.**
   - A part-number search across all 597 PCB footprints found no match for U51 TPS26744EAAQRHBRQ1, U52/U53 TPS2553QDBVRQ1, U54 TPS55288QWRPMRQ1 or U55 TPS259470ARPWR.
   - These devices must be placed and routed; their presence in the ERC-clean schematic does not imply they exist on the PCB.
