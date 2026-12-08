# FlexPassport RK3588 120 x 80 mm repack, Trial 6

**Date:** 2026-12-08  
**Status:** Incomplete engineering trial. Not electrically complete and not for fabrication.  
**Authority PCB:** `FlexPassport_RK3588_RevA.kicad_pcb`  
**Review trial:** `FlexPassport_RK3588_120x80_REPACK_TRIAL6.kicad_pcb`

## Authorized scope

The user authorized a separate redesign trial that may reroute RK3588, LPDDR4X and RK806-connected copper as needed to achieve the 120 x 80 mm outline. The validated core component placements are to remain protected. The authority PCB is not to be modified.

## Current placement and mechanical result

Trial 6 has 590 footprints, including four mounting-hole footprints. The mechanical outline is 80 mm x 120 mm in portrait orientation, equivalent to 120 mm long x 80 mm wide.

- Eight Edge.Cuts elements: four straight segments and four 90-degree arcs
- Corner radius: 5.0 mm
- Four NPTH mounting holes: 2.7 mm drill, centres at (6,6), (74,6), (6,114), (74,114) mm in this portrait coordinate system
- Board thickness: 1.6 mm
- Copper layers: 8
- Trial 6 footprint-envelope audit reports no footprints outside the outline
- Core ICs U1000 (RK3588), U3800/U3801 (LPDDR4X) and U2200 (RK806) retain their relative positions and rotations as one translated group. Translation from the source trial is +28 mm X and +63 mm Y.

The authority PCB SHA-256 measured after this work:
`A01C44276B64522FB7BB9A50A277F92268F8B747F4AE5B03B782FF79C6368D8D`

## Copper preservation and routing coverage

The inherited repack stage preserves 153 DDR-related nets as an exact translation of the selected reference track/via geometry: 5,766 track/via items, including 409 vias. This is a preserved subset, not a fully rerouted core.

Trial 6 contains:
- 5,766 track/via items total
- 409 vias
- 192 copper zones

The source authority/reference board contained 21,583 track/via items and 2,426 vias. Most non-DDR routes have not yet been rebuilt on the compact board.

Pad/net coverage audit:
- 338 multi-pad nets in Trial 6
- 185 multi-pad nets have no track segments
- 167 multi-pad nets have neither track segments nor a copper zone
- 18 multi-pad nets are represented by zones but no track segments

Examples of nets with no track segments or zones include VDD_GPU_S0, VDD_NPU_S0, VDD_LOG_S0, VDD_CPU_LIT_S0, VDD_VDENC_S0, MODEM_3V7, USB5744_1V2, RESET_L and multiple PMIC/control signals. See `TRIAL6_NET_COVERAGE_AUDIT.json` for the complete list.

## Fresh KiCad DRC

A new DRC run was performed against Trial 6 using KiCad 10.0.8 and the project settings.

**Result:**
- 2,379 violations
- 499 unconnected items

Violation categories include clearance (499), multiple repeated footprint/silkscreen and drill/width constraints (199 each), isolated copper (26), starved thermal connections (24), copper-to-edge clearance (23), dangling tracks (8), dangling vias (7), and one zone intersection.

Some existing DDR/power segments also violate the current clearance and width constraints. These must be evaluated against the actual stack-up, impedance and timing requirements; do not blindly widen or delete them.

Full report: `REPACK_TRIAL6_DRC.json`.

## Autorouter compatibility tests

The installed LayoutEditor bundle reports FreeRouting 2.0.1. A minimal two-resistor DSN test opened successfully (exit code 0).

Trial 6 DSN input still crashed with Windows access-violation exit code `3221225477` (0xC0000005) after all tracks and all 192 zones were removed from the temporary in-memory test board. A core-footprint isolation test gave:
- U1000-only DSN: opens successfully
- U3800-only DSN: crashes
- U3801-only DSN: crashes
- U2200-only DSN: crashes

Removing the LPDDR4X U3800 footprint's non-electrical graphical items did not resolve the crash. No router-generated SES routes were imported into Trial 6.

The official FreeRouting changelog identifies 2.0.2 (November 2026) as fixing a DSN wire-corner crash. The installed LayoutEditor Windows bundle is the 20261022 package; its local FreeRouting binary reports 2.0.1. The published Windows download page still lists the 20261022 package. Router upgrade/build/compatibility work remains open.

## Acceptance state

Trial 6 is a component-placement and mechanical-fit review trial only. It is not a completed routing result. Do not release Gerbers, drill files, pick-and-place data or fabrication outputs from this file.

Remaining engineering work:
1. Establish a compatible, reproducible routing engine for the problematic LPDDR4X/RK806 DSN geometry.
2. Rebuild the omitted PMIC, SoC power, control, USB, modem and peripheral routes without damaging the protected DDR topology.
3. Re-establish return planes and power copper, then inspect the relevant layer stack, clearances, impedance and timing constraints.
4. Refill zones and resolve the unconnected items, clearance/width/hole/edge violations, isolated copper, starved thermals and dangling segments/vias.
5. Re-run DRC, net coverage and protected-core placement/routing parity checks before acceptance.

**No claim is made that the 120 x 80 mm circuit is electrically complete.** The original authority PCB remains separate and unchanged.
