# Trial 6 Clean Layout Recovery Audit

Date: 2026-12-09
KiCad: 10.0.8
Authority PCB: not modified

## Recovery copy

- Accepted inspection copy: `FlexPassport_RK3588_120x80_TRIAL6_CLEAN_LAYOUT_RECOVERY.kicad_pcb`
- Matching project settings: `FlexPassport_RK3588_120x80_TRIAL6_CLEAN_LAYOUT_RECOVERY.kicad_pro`
- Source recovery PCB: `FlexPassport_RK3588_120x80_TRIAL6_RECOVERY_NET_FOCUS.kicad_pcb`
- The accepted inspection copy is byte-identical to its recovery source (SHA-256: `FC33E8A100ECF04F8EDA362E7494B9465BB34A5B53D53803EB87450E5302E966`).
- Board has 597 footprints, 5,357 track segments, 409 vias, 192 zones, 116 rule areas and 8 copper layers.
- Edge.Cuts bounding box is -0.025 to 80.025 mm and -0.025 to 120.025 mm including the 0.05 mm drawing stroke. Nominal outline is 80 x 120 mm.
- No routing, refill, footprint movement or copper edits were made to this accepted inspection copy.

## Zone #78 and board-level rule areas

- Zone #78 UUID: `694059de-b6b3-428d-8fc0-dbafc92175da`.
- It spans F.Cu, B.Cu and In1.Cu through In6.Cu.
- All five restrictions are disabled: tracks, vias, pads, zone fills and footprints are allowed.
- 52 other board rule areas are restrictive, all on In1.Cu. They disallow tracks and zone fills, while vias, pads and footprints are allowed.
- The 199 `items_not_allowed` DRC entries are not caused by Zone #78 or the 52 In1.Cu board rule areas. The affected DRC objects are top- and bottom-layer tracks, not In1.Cu tracks.

## Actual source of the 199 Items not allowed findings

A geometry-based audit matched all 199 baseline DRC entries (197 unique track UUIDs) to 15 footprint-level copper keepouts with track prohibition enabled. The affected footprints are:

- U1000 (RK3588)
- U3800 and U3801 (LPDDR4X)
- U2200
- C3812, C3813 and C3858

These are embedded footprint keepouts, not Zone #78. All 199 baseline entries were matched to these 15 keepouts. No board-level rule area was needed to explain the baseline findings.

### Keepout experiments

A minimal raw-edit test changed only the track permission on those 15 matched footprint keepouts. Pad, via, zone-fill and footprint restrictions were preserved. No track, via, pad, footprint, zone outline or copper geometry was intentionally edited.

- The 197 unique baseline track items were no longer reported as `items_not_allowed`.
- Two new `items_not_allowed` findings appeared on tracks near U2200/C2264, which were not in the original baseline list. This minimal test is rejected.
- An expanded raw-edit test also allowed tracks in two additional footprint keepouts, removing those two new findings. Those extra restrictions were not demonstrated to cause the original baseline violations, so this expanded test is also not accepted.

On the expanded test:
- Total violations: 2,180 (baseline 2,379)
- Items not allowed: 0 (baseline 199)
- Shorts: 0 (baseline 0)
- Unconnected items: 499 (baseline 499)
- Clearance count: 499 (baseline 499)
- Hole-clearance count: 199 (baseline 199)
- Dangling tracks: 8 (baseline 8)
- Dangling vias: 7 (baseline 7)
- Isolated copper: 26 (baseline 26)

However, 24 clearance and 5 hole-clearance violation signatures changed even though their category counts did not. The experiment is retained separately and is not promoted as the accepted recovery PCB. No routing was started.

## No-net copper and isolated copper

- 27 no-net copper zones were identified on F.Cu and B.Cu. A separate raw-removal test deleted only these 27 zone blocks.
- That test retained 2,379 total DRC violations, 499 unconnected items and zero shorts. Category totals stayed the same, but 36 clearance and 11 hole-clearance signatures changed. The removal test is therefore not promoted without further review.
- The 26 isolated-copper findings are separate from the 27 no-net zones. They are islands inside named power-net zones, including VDD_0V75_S0/S3, VDDA_0V75_S0/0V85_S0, VCC4V0_SYS, VCC_1V8 and VCC_3V3 rails. Entire named-net zones were not deleted. These islands need a zone-fill island-removal trial that preserves the connected power-plane copper.

## Fresh baseline DRC

Fresh KiCad CLI DRC was run on the accepted inspection copy with the same no-refill settings as the recorded baseline.

| Check | Baseline | Fresh |
|---|---:|---:|
| Total violations | 2,379 | 2,379 |
| Unconnected items | 499 | 499 |
| Shorts | 0 | 0 |
| Clearance | 499 | 499 |
| Items not allowed | 199 | 199 |
| Dangling tracks | 8 | 8 |
| Dangling vias | 7 | 7 |
| Isolated copper | 26 | 26 |

Fresh report: `TRIAL6_CLEAN_LAYOUT_BASELINE_DRC.json`

## Decision

The authority PCB remains untouched. The accepted recovery copy remains unchanged and is the safe baseline for further work. Keepout and no-net removal experiments remain separate and unaccepted because their detailed DRC signatures changed or new violations appeared. Do not route further until the footprint keepout behavior, changed clearance signatures and isolated power-zone islands have been reviewed.