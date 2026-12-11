# Product-extension 84-component audit — 2026-12-11

## Scope and preservation
Read-only audit of the published PCB pad inventory and latest published schematic netlist.
- Preserve all 84 product-extension references; do not map them to Rockchip references.
- No renumbering, duplication, deletion, movement, footprint replacement, pad-net edits, or copper edits.
- This audit adds evidence only; no PCB or schematic source was modified.

## Inventory results
- 84/84 registered product-extension references found in the PCB pad inventory.
- 743/743 expected pad rows match the register's per-component pad counts.
- Actual footprint IDs, pad numbers, geometry, net codes, net names and connectivity counts are captured in companion CSVs.
- Exact-reference overlap between the 84 references and the latest published schematic netlist: 0.
- No authoritative product-extension schematic/BOM source establishing intended pin functions is available in this project snapshot.

## Electrical evidence boundary
Pad-net data is PCB-derived evidence, not independent proof of electrical correctness. A blank net may be intentional NC, mechanical, DNP, or a missing connection; classify only against manufacturer pin functions and the authoritative product source.

Of the 80 non-mounting-hole components, 66 have a net on every inventoried pad; 14 have unassigned pad rows (441 pad rows total).

Components with unassigned pad rows:
- `J2002`: 71/71 pads unassigned; Amphenol MDT420M01001 M.2 Key-M socket
- `U2001`: 58/58 pads unassigned; RTL8125BG 2.5GbE Controller A - DATASHEET PIN MAP
- `U2002`: 58/58 pads unassigned; RTL8125BG 2.5GbE Controller B - DATASHEET PIN MAP
- `U2004`: 47/79 pads unassigned; TLV320AIC3106 Audio Codec - RGZ VQFN-48
- `J2001`: 43/71 pads unassigned; Amphenol MDT275E02001 M.2 Key-E socket
- `J2006`: 41/71 pads unassigned; Amphenol MDT420B01411 M.2 Key-B 1A socket - RM520N-GL
- `U2007`: 31/73 pads unassigned; USB5744-I/2GX01 4-port USB 3.2 Gen1 hub - circuit integration
- `T2001`: 24/24 pads unassigned; Taoglas TMU24C01Q 2.5GBASE-T magnetics
- `T2002`: 24/24 pads unassigned; Taoglas TMU24C01Q 2.5GBASE-T magnetics
- `U2005`: 21/25 pads unassigned; TPA2012D2 Class-D Amplifier - RTJ WQFN-20
- `U2009`: 8/19 pads unassigned; TPS56637RPAR
- `U2006`: 7/8 pads unassigned; THVD1450 Half-Duplex RS-485 - PAD MAP HOLD
- `J2007`: 5/10 pads unassigned; 6-pin nano-SIM socket, no hot-plug detect
- `U2008`: 3/14 pads unassigned; TPS62160-Q1 adjustable 1A buck, VOUT=1.2V

H1–H4 are mechanical mounting holes and are reported separately.

## What remains blocked
The full 84/84 electrical identity gate is not closed. Recover the authoritative product-extension schematic/BOM and required manufacturer pin maps to verify exact part variants, pin functions, intended NC/DNP states, pad-to-net design intent, and schematic/footprint/PCB parity.
Do not mark any component electrically verified from PCB-derived net names alone. The PCB remains unchanged and is not certified for fabrication by this audit.
