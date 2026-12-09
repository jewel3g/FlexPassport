# Trial 7 before/after connectivity report

Date: 2026-12-08  
Baseline: Trial 6 commit 7b933e8  
Target: FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb

| Metric | Trial 6 | Trial 7 after recovery cleanup |
|---|---:|---:|
| Footprints | 590 | 590 |
| Track/via objects | 5,766 | 6,702 |
| Via objects | 409 | 564 |
| Track segments | 5,357 | 6,138 |
| Copper zones | 192 | 192 |
| DRC violations, matched flags + zone refill | 2,389 | 2,600 |
| Unconnected items | 499 | 499 |
| Shorting items | 0 | 199 |
| Dangling tracks | 8 | 21 |
| Dangling vias | 7 | 14 |

Net copper delta after cleanup: +936 track/via objects (+781 track segments, +155 vias). This is a geometric item-count delta, not a claim that 936 items are electrically accepted.

The original Trial 6 track/via objects were not intentionally rerouted or deleted. Four core footprints (U1000, U3800, U3801, U2200) are locked. Tracks/vias on 183 net names connected to U3800/U3801 pads are locked (5,334 items). The separate 153-net exact reference-signature comparison is still pending and must not be treated as passed.

DRC reporting was not truncated: KiCad CLI printed 2,600 violations and the JSON contains 2,600 violation records. The JSON includes error, warning and exclusion severities. Its ignored_checks array lists five checks: missing_courtyard, track_not_centered_on_via, tuning_profile_track_geometries, footprint_filters_mismatch and footprint_type_mismatch.

Conclusion: Trial 7 is an engineering WIP, not accepted. The +211 DRC delta versus matched Trial 6 includes 199 shorting items, 13 additional dangling tracks and 7 additional dangling vias, partly offset by 9 fewer isolated-copper and 1 fewer starved-thermal violations. Resolve all new shorts and connectivity regressions before promotion.
