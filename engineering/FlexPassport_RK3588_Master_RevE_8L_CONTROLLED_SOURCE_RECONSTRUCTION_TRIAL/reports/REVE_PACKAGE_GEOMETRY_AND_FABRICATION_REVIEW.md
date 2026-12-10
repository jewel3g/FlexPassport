# Rev E Package Geometry and Fabrication Review

**Scope:** Rev D Trial 6 authority PCB, read-only geometry inspection; independent Rev E reconstruction trial.  
**KiCad:** 10.0.8.  
**No footprint geometry was modified.**

## RK3588 — U1000

| Measurement | Trial 6 | Reference / package evidence | Result |
|---|---:|---:|---|
| Numbered BGA pads | 1,088 | FCBGA1088L | Match |
| Pad-centre grid pitch | 0.65 mm | 0.65 mm | Match |
| Pad land size | 0.299974 × 0.299974 mm | Rockchip reference PCB uses same land geometry | Exact reference match |
| Pad local centres | 1,088 / 1,088 | Rockchip reference PCB | Exact |
| Pad numbers | 1,088 / 1,088 | Rockchip reference PCB | Exact |
| Package body | 23 × 23 mm | Rockchip RK3588 package documentation | Match |

The board and Rockchip reference PCB have identical U1000 pad numbers, local pad centres, sizes, shapes and attributes. The 34 × 34 ball coordinate grid contains 1,088 populated positions. No BGA escape or copper geometry was changed.

**Fabrication HOLD:** The project has no explicit stackup descriptor ('m_HasStackup=false'). Global mask expansion, minimum mask width, mask-to-copper clearance and paste margin are all 0; local pad overrides are unset. F.Mask and F.Paste are enabled on the sampled BGA pads. The board DRC reports 199 solder-mask-bridge violations overall. The fabricator must approve mask registration, mask dam, paste/stencil and BGA assembly rules before release.

## RK806 — U2200

| Measurement | Trial 6 | RK806 Datasheet V1.2 | Result |
|---|---:|---:|---|
| Pads | 69 | 68 perimeter leads + exposed pad | Match |
| Package body | 7 × 7 mm | 7 × 7 mm QFN68 | Match |
| Perimeter pitch | 0.35 mm | 0.35 mm | Match |
| Perimeter land size | 0.8 × 0.2 mm (34 each orientation) | Lead width 0.10–0.20 mm; lead length 0.30–0.50 mm | Land-pattern review |
| Exposed-pad land | 5.599938 × 5.599938 mm | Package EP nominal 5.49 mm; 5.39–5.59 mm range | Assembly sign-off required |

All 69 pad numbers and all local pad centres/sizes/shapes match the Rockchip reference PCB exactly. This supersedes the earlier comparison against an unrelated Rev D library footprint; that earlier library item was not the Rockchip reference land pattern.

The 5.60 mm EP is the PCB copper land, not a claim that the package's exposed metal is 5.60 mm. It matches the Rockchip reference PCB land pattern, but is approximately 0.01 mm above the datasheet's 5.59 mm maximum package EP dimension. Do not change it without a land-pattern/stencil review. The paste aperture is currently full-pad by default (zero local paste reduction); the assembly house must approve EP stencil segmentation/reduction and voiding requirements.

**Geometry status:** Reference-design match. **Fabrication status:** HOLD pending stencil, mask and assembly sign-off.

## Samsung LPDDR4X — U3800 and U3801

| Measurement | Trial 6 | Samsung K4UBE3D4AA-MGCL Datasheet Rev 1.1 | Result |
|---|---:|---:|---|
| Balls per package | 200 | 200-ball FBGA | Match |
| Package body | 10 × 15 mm footprint envelope | 10 × 15 mm | Match |
| Column pitch | 0.80 mm | 0.80 mm | Match |
| Row pitch | 0.65 mm | 0.65 mm | Match |
| Land size | 0.299974 × 0.299974 mm | 0.30 mm nominal solder ball; Rockchip reference land | Match |

Both packages match the Rockchip reference PCB in all 200 pad numbers, local centres, pad sizes, shapes and attributes. U3801's existing 270-degree orientation is preserved.

## Stackup and fabrication gate

- Enabled copper layers: F.Cu, In1.Cu, In2.Cu, In3.Cu, In4.Cu, In5.Cu, In6.Cu, B.Cu — eight total.
- Copper layer count and all routing/via geometry are unchanged by the UUID-link candidate.
- KiCad project setting 'm_HasStackup' is false: the project does not define a material/thickness/copper-weight stackup descriptor.
- Global solder-mask expansion, mask minimum width, mask-to-copper clearance and paste margin are zero; local pad margins are unset.
- DRC includes 199 solder-mask-bridge violations. No errors were suppressed.

**Conclusion:** Package pad geometry for U1000, U2200, U3800 and U3801 matches the Rockchip reference PCB and the published package envelopes/pitches. This is not a fabrication approval. The missing explicit stackup, mask rules, solder-mask violations and RK806 EP stencil treatment remain release blockers.

## Package-document sources

- Rockchip RK3588 Hardware Design Guide V1.0: local PDF staged in reference_design; downloaded from a third-party document mirror: https://dl.xkwy2018.com/downloads/RK3588/01_Official%20Release/01_Common%20Document/RK3588%20Hardware%20Design%20Guide-V1.0.pdf
- Rockchip RK3588 Datasheet V1.9, 2024-12-12: local PDF staged from the source project.
- Rockchip RK806 Datasheet V1.2: https://cdn.semikey.com/upload/pdfs/7b/f7/7bf72bbccb4d9b75c4109fd2181ce4cf.pdf
- Samsung K4UBE3D4AA-MGCL LPDDR4X Datasheet Rev 1.1: https://datasheet.lcsc.com/datasheet/pdf/da896db89de0743f02279d75d326f161.pdf?productCode=C2920257

The local copies and their SHA-256 values are retained in the reference-design directory. The hardware-guide URL is a mirror, not a Rockchip-hosted URL.
- Official Rockchip RK3588 Brief Datasheet V1.0 package summary: https://www.rock-chips.com/uploads/pdf/2022.8.26/191/Rockchip%20RK3588%20Brief%20Datasheet%20V1.0_20250828.pdf
