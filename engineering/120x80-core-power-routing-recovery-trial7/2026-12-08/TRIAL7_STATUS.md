# FlexPassport RK3588 - Trial 7 status

**Status: WIP / NOT FOR FABRICATION / DO NOT MERGE**

## Scope and mechanical baseline
- Starting point: Trial 6, commit 7b933e8 on peripheral-placement-recovery-wip-2026-12-08
- Board: 120 x 80 mm, R5 corners, 8 copper layers, 1.6 mm
- Four 2.7 mm NPTH mounting holes and existing connector orientations inherited from Trial 6
- Original authority PCB was not edited. Its recorded SHA-256 before work: A01C44276B64522FB7BB9A50A277F92268F8B747F4AE5B03B782FF79C6368D8D

## Actual PCB changes
- Created a separate Trial 7 PCB and Git branch: trial7-core-power-routing-recovery-2026-12-08
- Transferred 1,090 reference track/via items initially on pad-aligned RK806/power nets; 154 imported items were subsequently removed during DRC regression cleanup
- Final board contains 6,702 track/via objects, including 564 vias, and 192 zones
- Locked U1000, U3800, U3801 and U2200
- Locked 5,334 track/via items on 183 net names connected to U3800/U3801 pads
- No pad geometry was changed. No original authority PCB changes were made.

## Power rail status
| Net | Trial 7 result |
|---|---|
| VDD_NPU_S0 | Reference copper transferred; partial, not accepted |
| VDD_LOG_S0 | Reference copper transferred; needs final connectivity/DRC sign-off |
| VDD_CPU_LIT_S0 | Reference copper was removed during short cleanup; incomplete |
| VDD_GPU_S0 | Not transferred: three authority-to-trial pad positions are misaligned |
| VDD_VDENC_S0 | Not transferred: three translated reference endpoints fall outside the board envelope |
| RK806 PMIC_SW/FB/VDC and supplies | Selected pad-aligned reference routes transferred; several nets remain incomplete or were removed for DRC conflicts |
| PMIC SPI / RESET_L | Not restored: reference geometry failed board-envelope checks |
| PWRON_L | Reference route transferred |
| Oscillator / boot | Not yet restored or validated |

## DRC and routing status
- Fresh KiCad 10.0.8 DRC with zone refill, all severities and all track errors: 2,600 violations, 499 unconnected items
- Matched Trial 6 run with the same flags and zone refill: 2,389 violations, 499 unconnected items
- Trial 7 currently has 199 shorting items, 21 dangling tracks and 14 dangling vias. Several reported shorts involve DDR signal nets and power pads. This is a blocking regression.
- DRC JSON count matches the CLI count; no count truncation observed. Five checks appear in the report's ignored_checks list; see TRIAL7_DRC_FINAL.json.
- Trial 6 FreeRouting 2.0.1 isolation tests crashed for U3800, U3801 and U2200. FreeRouting 2.0.2 has not yet been installed or verified. Controlled reference-based routing was used instead.

## Deliverables
- FlexPassport_RK3588_120x80_CORE_POWER_TRIAL7.kicad_pcb
- TRIAL7_BEFORE_AFTER_CONNECTIVITY.md
- TRIAL7_DRC_FINAL.json
- TRIAL6_DRC_MATCHED_REFILL.json
- TRIAL7_POWER_RECOVERY_IMPORT.json
- TRIAL7_POWER_PAD_ALIGNMENT.json
- TRIAL7_PROTECTED_CORE_LOCK_AUDIT.json
- TRIAL7_FRONT_PLACEMENT.svg
- TRIAL7_BACK_PLACEMENT.svg

## Acceptance gate
Do not merge into main, release manufacturing outputs or mark issues #14/#15 complete. First remove every new short, restore omitted rails/control nets, complete the exact 153-net reference comparison, finish placement recovery, and rerun full DRC/connectivity validation.
