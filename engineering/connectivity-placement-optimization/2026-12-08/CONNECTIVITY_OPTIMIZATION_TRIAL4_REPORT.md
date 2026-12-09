# FlexPassport connectivity-driven placement review

**Status: REVIEW BLOCKED / NO PLACEMENT MOVES ACCEPTED**  
**Date:** 2026-12-08  
**Input:** `FlexPassport_RK3588_RevB_PERIPHERAL_RECOVERY_TRIAL3.kicad_pcb`  
**Review candidate:** `FlexPassport_RK3588_CONNECTIVITY_OPTIMIZATION_TRIAL4.kicad_pcb`

## Preservation and extracted geometry

Trial 4 is a byte-identical isolated copy of Trial 3 (SHA-256 `835E8AE2F09DC4B090240AD3C8666C77667A2505AB66F00EAE4E9179DB2D7A40`). No footprint, track, via, zone, or outline was changed.

The extracted board contains:

- 587 footprints and 3,330 pads
- 21,583 routed track segments
- 2,426 vias
- 192 copper zones
- 832 named nets; 570 have at least one routed segment
- 288 nets have multiple pads and existing routed copper

The protected-core check passed for U1000 (RK3588), U2200 (PMIC), U3800 and U3801 (DDR): positions, rotations and pad-to-net maps match the authority board. A separate routing signature comparison also passed: the complete track/via signature and copper-zone bounding-box signature are identical between the authority PCB and Trial 3.

Evidence:
- `CONNECTIVITY_PLACEMENT_INPUT_TRIAL3.json`
- `CONNECTIVITY_PAD_ENDPOINTS_TRIAL3.csv`
- `PROTECTED_ROUTING_SIGNATURE_COMPARISON.json`

## Actual connectivity findings

The pad/net/track extraction found that the new peripheral functional nets are not yet routed to the core. The MODEM_* nets, BE200 PCIe differential pairs, BE200 REFCLK pair and BE200 USB2 nets have zero existing track segments. Existing track anchors on the newly placed connector and modem block are effectively GND-only.

Therefore, the current PCB does not provide routed signal endpoints to use as physical placement anchors for the new peripheral signal pads. Moving these components as though those endpoints existed would invent routing destinations and violate the connectivity-driven requirement.

The extracted pad data still identifies the actual local electrical groups:
- Modem regulator: U2009, L2002, C2028-C2033, R2017/R2018/R2021 and NT2001
- BE200 Key-E: J2001 and its USB2, PCIe TX/RX, REFCLK and control nets
- USB5744 clock group: Y2001 and U2007 (U2007 is marked DNP)

## Candidate evaluation

Seven parametric candidate positions were evaluated for the modem power group. Candidate translations were derived from the actual group centroid and the J2006 MODEM_FULL_CARD_POWER_OFF_N connectivity anchor, not from an arbitrary board grid.

| Translation toward J2006 | Estimated MODEM-net pad MST | Footprint conflicts | Edge conflicts | Result |
|---:|---:|---:|---:|---|
| 0% (current) | 236.854 mm | 0 | 0 | Feasible |
| 15% | 238.197 mm | 4 | 0 | Rejected |
| 30% | 236.647 mm | 6 | 1 | Rejected |
| 45% | 235.685 mm | 5 | 1 | Rejected |
| 60% | 237.428 mm | 2 | 1 | Rejected |
| 75% | 245.054 mm | 1 | 2 | Rejected |
| 100% | 259.931 mm | 2 | 5 | Rejected |

The metric is an estimated minimum-spanning-tree length of pad-to-pad ratsnest connections for the MODEM functional nets. It is not routed copper length or a signal-integrity simulation. The current placement is the only conflict-free candidate in this tested family. The 30% and 45% candidates reduce the estimate slightly but introduce hard footprint/edge conflicts, so they were rejected.

## Mechanical constraint mismatch

The current Edge.Cuts bounding box measures approximately **121.081 mm × 131.749 mm**. The previously specified mechanical target is **120 mm × 80 mm**, with R5 mm corners, four 2.7 mm mounting holes and 6 mm hole-center offsets. The current board therefore does not meet the stated 120 × 80 mm outline. A connectivity optimization cannot claim to preserve that mechanical constraint while using this outline. No dimensions, corners or mounting holes were altered in this pass.

## DRC and before/after comparison

The isolated Trial 4 was checked with the same KiCad project rules as Trial 3. DRC reproduced the Trial 3 result exactly:

| Metric | Trial 3 | Trial 4 | Change |
|---|---:|---:|---:|
| DRC violations | 2,626 | 2,626 | 0 |
| Unconnected items | 214 | 214 | 0 |
| Shorting items | 74 | 74 | 0 |
| Hole-to-hole violations | 6 | 6 | 0 |
| Track segments | 21,583 | 21,583 | 0 |
| Vias | 2,426 | 2,426 | 0 |

No placement batch was accepted, so the absolute ratsnest crossing count and routed-length delta are unchanged/not applicable. No reduction in via count or routing congestion is claimed. The DRC run confirms that the byte-identical trial has no new DRC regressions.

DRC evidence: `CONNECTIVITY_OPTIMIZATION_TRIAL4_DRC.json`.

## Decision and next blockers

**No component was moved, rotated or flipped.** This is deliberate, not a completion claim.

Before a valid connectivity-driven move can be accepted:
1. Resolve the 120 × 80 mm Edge.Cuts mismatch against the current 121.081 × 131.749 mm board, while retaining the protected core and the specified mounting-hole pattern.
2. Complete/confirm peripheral schematic parity and route or otherwise define the actual destinations for the MODEM, BE200 and USB-hub nets.
3. Re-run candidate optimization using those real routed endpoints, copper/keepout geometry and the final mechanical outline.
4. Run incremental DRC after each accepted functional block and verify signal-integrity constraints, differential-pair topology and return paths.

Trial 4 is an isolated evidence snapshot only. Do not promote it to the PCB authority or call the placement optimization complete.
