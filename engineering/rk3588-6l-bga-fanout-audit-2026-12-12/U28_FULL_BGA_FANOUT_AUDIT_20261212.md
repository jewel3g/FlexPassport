# RK3588 U28 full BGA fanout audit — 12 December 2026

## Status
Pad audit complete. No new copper was added. The working PCB, SoC/RAM placement and existing DDR geometry were not modified by this audit. Full fanout is not complete.

## 1,088-pad classification
| Class | Pads |
|---|---:|
| Routed from U28 pad | 0 |
| Net has copper elsewhere, but no escape from U28 pad | 129 |
| Unrouted signal pad | 202 |
| Power pad without copper connection | 165 |
| Ground pad without copper connection | 424 |
| Intentional NC/reserved | 168 |

Schematic mapping mismatches: 0. Pads with same-net copper touching the U28 land: 0 of 1,088. The 129 partially routed nets are the existing DDR nets with copper elsewhere; their U28 pad ends are not escaped.

## Interface progress
| Interface | Routed from U28 | Partial net, no SoC escape | Unrouted signal | Power pads | GND pads | Intentional NC |
| DDR | 0 | 129 | 12 | 44 | 2 | 23 |
| Ethernet | 0 | 0 | 30 | 0 | 0 | 10 |
| GPIO/PWM | 0 | 0 | 15 | 0 | 0 | 2 |
| GROUND | 0 | 0 | 0 | 0 | 420 | 0 |
| HDMI/DP | 0 | 0 | 39 | 11 | 0 | 46 |
| I2C | 0 | 0 | 12 | 0 | 0 | 2 |
| MIPI | 0 | 0 | 14 | 10 | 0 | 19 |
| NC/RESERVED | 0 | 0 | 0 | 0 | 0 | 19 |
| OTHER | 0 | 0 | 16 | 0 | 0 | 0 |
| PCIe/SATA | 0 | 0 | 16 | 5 | 2 | 29 |
| POWER | 0 | 0 | 0 | 89 | 0 | 2 |
| SPI | 0 | 0 | 14 | 0 | 0 | 1 |
| UART | 0 | 0 | 1 | 0 | 0 | 0 |
| USB/Type-C | 0 | 0 | 28 | 6 | 0 | 11 |
| eMMC/SD | 0 | 0 | 5 | 0 | 0 | 4 |

## Fresh baseline DRC / parity
- KiCad 10.0 CLI DRC, schematic parity enabled: 1443 violations; 499 unconnected items; 0 parity issues.
- Violation types: annular_width 170, clearance 499, hole_clearance 199, copper_edge_clearance 17, drill_out_of_range 170, track_width 199, via_diameter 170, track_dangling 13, hole_to_hole 3, lib_footprint_mismatch 3.
- No routing batch was applied, so this is a fresh baseline rather than a post-route result.

## Existing DDR routing comparison
- Original Rev1: 5,130 segments, 70 arcs, 170 vias.
- Working board: 5,135 segments, 65 arcs, 170 vias.
- All 5,130 original segments, 65 original arcs and all 170 vias match. Five extremely short arcs were serialized as straight segments with the same endpoints, width, net and layer. No other source route geometry differences were found.
- Original Rev1 file remains unchanged.

## Why production fanout is held
- U28 is 0.65mm pitch with 0.30mm lands. Existing project rules require 0.30mm minimum via diameter and 0.10mm annular width.
- A 0.20mm land / 0.10mm laser-drill via-in-pad candidate violates both current project rules. The isolated T31 probe produced annular-width, via-diameter and dangling-via findings.
- L2/In1.Cu is intended as a continuous GND reference plane; it cannot be casually used as a signal layer.
- PCBWay written approval for the complete six-layer HDI stackup, via spans, filled/capped/planarized via-in-pad, registration, trace/space, antipads and impedance data has not been received.
- Do not replicate the test via or route signal traces across the L2 ground plane until the stackup and return path are approved.

## Next routing batches after fabricator approval
1. Freeze the approved stackup and via-span table; update project-specific DRC rules.
2. Validate one representative U28 signal escape coupon with the full via stack, antipads, signal route and adjacent GND return transitions.
3. Route SoC power and GND connectivity using verified via/plane distribution; validate every rail separately.
4. Escape DDR signals at U28 while preserving the existing U29/U30 routing and placement; then interface batches: clocks/reset, eMMC, USB, PCIe, HDMI/DP, Ethernet, MIPI, GPIO/I2C/SPI/UART.
5. Run DRC/connectivity after each batch; retain checkpoints and rollback on any new short or DRC regression.

## Files
- U28_FULL_BGA_PAD_AUDIT_1088.csv — all pads, nets, pin functions, locations, classification and nearest same-net copper distance.
- U28_FULL_BGA_PAD_AUDIT_1088.json — pad classification summary.
- U28_FULL_BGA_FANOUT_PROGRESS.json — interface and class progress.
- U28_FULL_FANOUT_BASELINE_DRC_20261212.json — fresh DRC and schematic-parity report.
- Rev1_vs_Working_Route_Geometry_Comparison.json — source/working route comparison.

## Per-power-rail U28 pad status

| Power net | U28 pads | Escaped | Status |
|---|---:|---:|---|
| RK_1V8_DDR_PLL_S0 | 13 | 0 | Not connected |
| RK_1V8_PMU_DDR_S3 | 3 | 0 | Not connected |
| RK_DDA_DDR_PLL_S0 | 2 | 0 | Not connected |
| RK_DD_CPU_BIG0_S0 | 12 | 0 | Not connected |
| RK_DD_CPU_BIG1_S0 | 10 | 0 | Not connected |
| RK_HDMI_TX_VDDA0V75_S0 | 4 | 0 | Not connected |
| RK_NETC244_2 | 1 | 0 | Not connected |
| RK_PU_BIG1_MEM_S0 | 2 | 0 | Not connected |
| RK_VCCA_3V3_S0 | 3 | 0 | Not connected |
| RK_VCCIO_SD_S0 | 1 | 0 | Not connected |
| RK_VCC_1V8_S0 | 14 | 0 | Not connected |
| RK_VCC_3V3_S0 | 3 | 0 | Not connected |
| RK_VCC_3V3_S3 | 1 | 0 | Not connected |
| RK_VDDA_0V85_S0 | 7 | 0 | Not connected |
| RK_VDDA_1V2_S0 | 2 | 0 | Not connected |
| RK_VDDQ_DDR | 10 | 0 | Not connected |
| RK_VDDQ_DDR_CKE_S3 | 2 | 0 | Not connected |
| RK_VDDQ_DDR_CK_S0 | 2 | 0 | Not connected |
| RK_VDD_0V75_S0 | 9 | 0 | Not connected |
| RK_VDD_0V75_S3 | 1 | 0 | Not connected |
| RK_VDD_CPU_LIT_S0 | 10 | 0 | Not connected |
| RK_VDD_DDR_S0 | 12 | 0 | Not connected |
| RK_VDD_GPU_S0 | 14 | 0 | Not connected |
| RK_VDD_LOGIC_S0 | 10 | 0 | Not connected |
| RK_VDD_NPU_S0 | 9 | 0 | Not connected |
| RK_VDD_VDENC_S0 | 8 | 0 | Not connected |

GND: 424 U28 pads, 0 connected to copper. Full pad membership is in U28_FULL_BGA_PAD_AUDIT_1088.csv; per-rail pad list is in U28_POWER_RAIL_FANOUT_STATUS.csv.
