# Batch A — connected-pad parity review (2026-12-11)

Status: **No board correction required; 37 false-positive parity reports remain in KiCad 10.0.8.**

- Findings examined: 37 pads across 17 distinct nets.
- Full net membership comparison: True (PCB pad set equals schematic XML node set for every affected net).
- All 109 parity descriptions differ only by display escaping: DRC expected uses `{slash}`; PCB and exported schematic netlist use literal `/`.
- KiCad net-name escaping is a display/serialization context, not a reason to write `{slash}` into PCB net identity.
- No net rename, pad reassignment, track/via edit, zone refill, footprint movement, or copper edit was made.
- Fresh DRC: 540 violations, 499 unconnected items, 109 schematic parity findings.
- Fresh ERC: 0 violations (CLI ERC JSON contains zero violation entries across all sheets).

All affected nets and complete membership sets are in `PARITY_BATCH_A_COMPLETE_MEMBERSHIP_20261211.json`.

Acceptance target 109 → 72: **not met**. The 37 are confirmed net-membership matches; forcing a different PCB name would be an unsafe semantic rename and would not be a valid canonical fix.
