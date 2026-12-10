# GitHub revision audit — Flex Passport RK3588

Repository inspected: `E:\PCB_DESIGN\FlexPassport_GitHub`

| Remote branch | PCB files | Relevant result |
|---|---:|---|
| `origin/main` | 0 | No PCB candidate |
| `origin/reconcile/pcb-parity-2026-12-08` | 0 | No PCB candidate |
| `origin/usb-c-pd-60w-trial-rev-b` | 0 | Schematic/PD delta only; no PCB candidate |
| `origin/peripheral-placement-recovery-wip-2026-12-08` | 4 | Trial 6 baseline report: 2,379 violations, 499 unconnected, 0 shorts; Peripheral Recovery Trial 3: 2,626 violations, 214 unconnected, 74 shorts |
| `origin/trial7-core-power-routing-recovery-2026-12-08` | 7 | Trial 7 DRC: 2,600 violations, 499 unconnected, 199 shorts |
| `origin/trial8-core-ddr-power-outline-2026-12-09` | 8 | Trial 8 DRC: 2,225 violations, 128 unconnected, 40 shorts |
| `origin/trial9-remove-all-copper-zones-2026-12-09` | 9 | Copper zones removed; rejected as a power-integrity source |

The GitHub Trial 6 recovery board is a comparable reference, but it is not byte-identical to the selected local source file. The selected local source has its own recovery audit and SHA-256 verification. GitHub Trial 7/8 candidates were not selected because their DRC reports contain shorting-item violations. Trial 9 was rejected because removing all copper zones is not acceptable for the required 8-layer power design.

The selected source remains:
`E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING\FlexPassport_RK3588_120x80_TRIAL6_CLEAN_LAYOUT_RECOVERY.kicad_pcb`
