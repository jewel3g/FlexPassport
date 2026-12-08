# FlexPassport RK3588 PCB-authority parity reconciliation
Date: 2026-12-08
KiCad: 10.0.8
Status: **PRE-FLIGHT COMPLETE / ELECTRICAL CHANGES BLOCKED**
Trial folder: `E:\PCB_DESIGN\RK3588_FLEX_SOC\FlexPassport_Schematic_RevA_Audit\FlexPassport_RK3588_PCB_AUTHORITY_REV_B_INTEGRATION_TRIAL_20261208`
Authority source folder: `FlexPassport_RK3588_PCB_AUTHORITY_REV_B_WORKING`

## 1. Isolation and preservation
A separate integration-trial directory was created by copying the authority working folder. The source project was not edited.

Verified SHA-256:
- Authority PCB and trial PCB: `A01C44276B64522FB7BB9A50A277F92268F8B747F4AE5B03B782FF79C6368D8D`
- Authority schematic and trial schematic: `38503C78D3D6BBC9BC8FDBDBDECDE708968D1B26F598EF6B4C1363D503250A3B`

Trial PCB baseline:
- 516 footprint records, 513 unique nonblank references and 3 blank-reference footprints.
- 21,583 routed track segments, 2,426 vias, 192 zones, 8 copper layers.
- 2,790 physical PCB pad records exported.
- 0 footprints have a schematic path/UUID association in the current PCB.
- The board geometry/routing was not changed during this audit.

## 2. Fresh KiCad baseline
| Check | Result |
|---|---:|
| Schematic components | 1,082 |
| Schematic pin/net rows exported | 4,489 |
| PCB footprint records | 516 |
| PCB pad/net rows exported | 2,790 |
| ERC errors | 0 |
| ERC warnings | 9 |
| Board DRC violations | 2,505 |
| Board unconnected items | 78 |
| Schematic-parity issue objects | 571 |
| Flattened parity evidence rows | 573 |

The 9 ERC warnings are isolated global-label warnings in the existing schematic. They are retained for engineering review, not suppressed.

## 3. Complete parity classification
| KiCad parity type | Count | Root cause / disposition |
|---|---:|---|
| Missing footprint | 199 | Active schematic symbols do not have a corresponding linked PCB footprint in this board revision. Must be reconciled against the product assembly and placement intent. |
| Extra footprint | 199 | Legacy PCB footprints are not represented by the current schematic identity. UUID/reference ownership must be traced before removal or remapping. |
| Footprint/symbol mismatch | 100 | 38 value mismatches, 40 footprint-library-ID mismatches, 22 DNP population-flag mismatches. |
| Net conflict | 60 | Real pad-to-net conflicts affecting 40 references. No net renaming or bulk update is safe without circuit/pin-function review. |
| Symbol-field mismatch | 11 | Missing `Source` field in the PCB footprint metadata. Non-electrical, but still requires component identity to be established. |
| Duplicate footprints | 2 | Two duplicate-footprint DRC issue objects, with four item records. The board inventory contains three blank-reference footprints; each must be identified by UUID and physical purpose. |
| **Total** | **571** | |

The 60 net conflicts affect these 40 references:
`C1003, C1010, C1014, C1019, C1046, C1047, C1048, C1049, C1050, C1051, C1052, C1070, C1071, C1082, C1201, C1202, C1301, C1302, C1601, C1602, C1603, C1605, C1608, C1609, C1801, C1802, R1201, R1202, R1203, R1204, R1205, R1301, R1302, R1303, R1304, R1314, R1315, R1316, R1317, R1318`.

Examples include power-rail conflicts, SD/MMC and eMMC signal conflicts, USB transmitter/receiver capacitor net conflicts, and resistor strap/series-net conflicts. The full 60 findings, pad numbers, PCB net, schematic net, UUID and coordinates are in `INTEGRATION_PARITY_ISSUE_CLASSIFICATION.csv`.

## 4. Component identity and population mismatch
The literal-reference comparison finds only 40 references shared by schematic and PCB. The schematic has 1,042 schematic-only references. The PCB has 473 nonblank PCB-only references plus 3 blank-reference footprints.

This is a board-template versus schematic-revision mismatch, not a normal Update PCB operation. The parity checker reports 199 missing and 199 extra footprints, but that does not prove a one-to-one pairing. Reference, UUID, footprint geometry, pin numbers and net endpoints must all agree before a mapping can be accepted.

All PCB footprints currently have an empty schematic path. The full component cross-reference and separate per-pin inventories were exported so that a future batch can be reviewed without guessing.

## 5. Protected core review
Candidate reference map, for review only:
- Schematic U28 RK3588 -> PCB U1000
- Schematic U29 LPDDR4X -> PCB U3800
- Schematic U30 LPDDR4X -> PCB U3801
- Schematic U27 RK806-1 -> PCB U2200

Pad-number counts and net-name comparison:
| Schematic / PCB | Pin/pad rows | Exact net-name matches |
|---|---:|---:|
| U28 / U1000 | 1,088 | 422 |
| U29 / U3800 | 200 | 58 |
| U30 / U3801 | 200 | 58 |
| U27 / U2200 | 69 | 1 |

A separate pinmux review classifies the differences as follows:
- U28: 422 exact, 199 possible name/alias candidates, 271 functional conflicts, 181 schematic-NC-but-PCB-netted, 15 anonymous PCB nets.
- U29: 58 exact, 105 possible alias candidates, 16 functional conflicts, 17 schematic-NC-but-PCB-netted, 4 anonymous PCB nets.
- U30: same classification as U29.
- U27: 1 exact, 29 possible alias candidates, 34 functional conflicts, 2 schematic-NC-but-PCB-netted, 3 anonymous PCB nets.

The alias category is only a candidate, not proven net equivalence. Functional conflicts include RK3588 pinmux alternatives and power/PMIC rail differences. In particular, RK3588 pads A24/A25, C27 and D28 have different peripheral functions between the schematic and the routed PCB. RK806 U27/U2200 has only one exact net-name match. Therefore, no core reference renaming, pad reassignment or net update was applied.

The selected reference-layout audit confirms that the current board already matches the reference placement/routing signatures for RK3588 and both LPDDR4X devices. Preserve those footprints, tracks, vias and copper zones.

## 6. J2004 / J2005 RJ45 architecture decision
J2004 and J2005 are **not present** in the active authority schematic/netlist. They belong to a separate Rev C peripheral trial, not this PCB-authority project.

The current 8GB design baseline says dual 2.5GbE is not met. The requirements matrix identifies only a Gigabit PHY reference (U73 RTL8211F) and does not establish a dual RTL8125BG plus magnetics/RJ45 architecture. The current native Gigabit Ethernet sheet has J112 described as an Ethernet adapter connector on HOLD, not J2004/J2005 RJ45 receptacles.

Decision: do not add or assign J2004/J2005 footprints to this authority project. There is no approved dual-2.5GbE RJ45 architecture or selected manufacturer part number to validate here. If dual 2.5GbE becomes an approved product requirement, it needs a separate architecture change, PHY/interface allocation, magnetics selection, exact RJ45 manufacturer part numbers and official mechanical drawing validation.

## 7. Changes applied and before/after
No electrical changes were applied in this pre-flight batch:
- No schematic references, UUIDs, symbols or nets changed.
- No PCB references, footprints, pad nets, tracks, vias or zones changed.
- No DRC/ERC findings were suppressed.
- No arbitrary footprints or net aliases were assigned.

Before and after are therefore intentionally identical:
- Parity: 571 -> 571
- ERC: 0 errors / 9 warnings -> 0 errors / 9 warnings
- DRC: 2,505 violations / 78 unconnected -> 2,505 / 78
- Protected routing: unchanged

This is not a claim that the parity issues are resolved. It records why a safe batch could not yet be applied.

## 8. Required blockers before the next correction batch
1. Establish the approved schematic revision and assembly population. Resolve the 1,042 schematic-only versus 473 PCB-only references; identify DNP/HOLD and obsolete circuits.
2. Build an evidence-backed one-to-one component UUID/reference map. Do not pair parts solely by reference prefix or value.
3. Reconcile all 60 explicit pad-net conflicts and the wider protected-core pinmux conflicts from official Rockchip and RK806 package/pin documentation plus the routed reference board.
4. Verify footprint geometry and pad numbers for each common component before assigning footprint library IDs.
5. Resolve the 22 DNP population mismatches from approved assembly intent.
6. Identify the three blank-reference PCB footprints by UUID and physical purpose.
7. Only after a batch is approved, apply it to a new trial copy and rerun ERC, DRC, parity and protected-core non-regression checks.

## 9. Evidence files
- `INTEGRATION_BASELINE_PARITY_DRC.json`: fresh KiCad parity/DRC output.
- `INTEGRATION_BASELINE_ERC.json`: fresh KiCad ERC output.
- `INTEGRATION_BASELINE_NETLIST.xml`: fresh hierarchical schematic netlist.
- `INTEGRATION_COMPONENT_CROSSREF.csv`: reference, UUID, sheet path, value, footprint and placement comparison.
- `INTEGRATION_SCHEMATIC_PIN_NETS.csv`: all schematic component pin/net rows.
- `INTEGRATION_PCB_FOOTPRINT_INVENTORY.csv`: all PCB footprint records including blank references.
- `INTEGRATION_PCB_PAD_NETS.csv`: all PCB pad/net assignments.
- `INTEGRATION_CORE_MAPPED_PAD_NET_COMPARISON.csv`: protected-core candidate mapping pad-by-pad.
- `INTEGRATION_SHARED_REF_PAD_NET_COMPARISON.csv`: shared literal-reference pad/net comparison.
- `INTEGRATION_PARITY_ISSUE_CLASSIFICATION.csv`: all 571 parity issue objects with 573 evidence rows, root-cause category, item UUID and coordinates.
- `INTEGRATION_CORE_REFERENCE_MAP_REVIEW.csv`: candidate core mapping; not applied.