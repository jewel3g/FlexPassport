# FlexPassport Rev E — Before/After Controlled Reconstruction Report

**Project:** FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL  
**Date:** 2026-12-10  
**Toolchain:** KiCad 10.0.8  
**Disposition:** Independent reconstruction trial created; core identity and DDR evidence gates pass; full schematic/PCB synchronization remains HOLD.  
**Authority policy:** Rev D Trial 6 remains immutable. Rockchip reference design is the electrical design authority. No blanket Update PCB from Schematic was run.

## 1. Independent project and authority preservation

Created the new Rev E project directory as a separate copy. The root Rev E PCB, schematic and project settings are byte-identical to Rev D Trial 6 at creation. The original Rev D project was not edited.

| File | Rev D SHA-256 | Rev E root SHA-256 | Result |
|---|---|---|---|
| Authority PCB | FC33E8A100EC04F8EDA362E7494B9465BB34A5B53D53803EB87450E5302E966 | FC33E8A100EC04F8EDA362E7494B9465BB34A5B53D53803EB87450E5302E966 | Identical |
| Schematic | Copied byte-for-byte | Copied byte-for-byte | Identical |
| Project settings | Copied byte-for-byte | Copied byte-for-byte | Identical |

The root Rev E project is the untouched authority snapshot. A separate Rockchip-reference candidate project lives under:
`candidates/rockchip_reference_core_uuid_link_trial/`.

## 2. Complete Trial 6 PCB inventory

Read-only extraction produced:
- 597 footprints.
- 3,533 pads.
- 5,357 track segments.
- 409 vias.
- 192 copper zones.
- Eight enabled copper layers.
- Per-footprint reference, value, location, rotation, footprint graphics/pad geometry and schematic path.
- Per-pad number, net assignment, local/global position, size, drill, shape, attribute and connected-item evidence.
- Full track/via net and layer inventory; zone net/layer inventory.
- Exported hierarchical schematic netlist with symbol timestamps and sheet-instance paths.

Primary evidence:
- `_evidence/REVE_COMPLETE_PCB_ELECTRICAL_INVENTORY.json.gz`
- `_evidence/REVE_PCB_PAD_INVENTORY.csv`
- `_evidence/REVE_COMPONENT_RECONCILIATION.csv`
- `_evidence/REVE_RECONSTRUCTION_BASELINE_NETLIST.xml`

## 3. Rockchip source reconstruction and component identity

The original Rockchip H1R0 2133 MHz reference schematic, all 17 hierarchical child sheets, reference PCB and reference netlist were staged under `reference_design/rockchip_rk3588_template/`. Rockchip RK3588 hardware guide, datasheet and pin-out workbook were staged alongside RK806 and Samsung LPDDR4X package datasheets.

### 33 previously conflicting references

**33 / 33 identities are verified against the Rockchip reference design.**

Evidence per reference:
- Same reference designator and component value.
- Same pad-number set.
- Exact local pad-centre, pad-size, shape and attribute match to the Rockchip reference PCB.
- All 66 pads have matching core-IC endpoint sets (RK3588/RK806/LPDDR).
- Nine resistor references have exact full endpoint sets on both pads.
- Capacitor full-net endpoint differences are limited to shared GND / VCC1V8 population differences outside the core IC endpoint set; these are retained as separate footprint-population reconciliation items, not used to invent a different component identity.

The per-reference and per-pad evidence is in:
- `_evidence/REVE_33_CONFLICTS_FULL_ROCKCHIP_IDENTITY_EVIDENCE.json`
- `_evidence/REVE_33_CONFLICTS_FULL_ROCKCHIP_IDENTITY_EVIDENCE.csv`
- `_evidence/REVE_COMPONENT_IDENTITY_RESOLUTION.csv`

### Four core IC identities

U1000 RK3588, U2200 RK806-1, U3800 and U3801 LPDDR4X match the Rockchip reference schematic and reference PCB. Their pad numbers, local centres and pad geometries match exactly:
- U1000: 1,088 / 1,088 BGA pads.
- U2200: 69 / 69 pads (68 perimeter plus exposed pad).
- U3800: 200 / 200 pads.
- U3801: 200 / 200 pads.

### Schematic-instance UUID restoration

A separate candidate board was created and UUID paths restored only for the 33 verified references and four verified core ICs: **37 / 37 paths verified**.

The seven protected references C1201, C1202, R1201, R1202, R1203, R1204 and R1205 were excluded from path edits. Their values, positions, rotations, pad geometry, pad nets and existing paths remain unchanged.

The UUID-link audit confirms:
- Pad net assignments and pad geometry unchanged.
- All component positions and rotations unchanged.
- Tracks and vias unchanged.
- Zones unchanged.
- Enabled copper layers unchanged.
- All seven protected references unchanged.

Evidence: `candidates/rockchip_reference_core_uuid_link_trial/REVE_UUID_LINK_INTEGRITY_SUMMARY.json` and `REVE_VERIFIED_UUID_LINKAGE_AUDIT.json`.

## 4. DDR endpoint and routing preservation

The independent comparison against the Rockchip reference reports:
- **129 / 129 DDR signal endpoint groups exact.**
- **1 / 1 additional DDR power endpoint group exact.**
- No board-only or reference-only DDR signal endpoint groups.
- Eight enabled copper layers preserved.
- Existing BGA escape tracks, vias and copper zones unchanged in the UUID-link candidate.

The 130-group reference comparison consists of 129 signal groups plus one DDR power group; it does not redefine the previously verified 129 DDR signal groups.

Evidence: `_evidence/REVE_UUID_LINKED_DDR_ENDPOINT_VALIDATION.json`.

## 5. Missing/extra footprint reconciliation

No component was added or deleted.

| Comparison | Missing from PCB | Extra on PCB | Disposition |
|---|---:|---:|---|
| Rev D / Rev A.02 baseline schematic | 199 | 199 | All individually listed; HOLD |
| Rockchip reference candidate | 75 | 62 | All individually listed; HOLD |

The Rockchip candidate reduces the unmatched-footprint list but does not pass parity. Every missing item remains HOLD pending BOM, placement and assembly evidence. Every extra board footprint remains HOLD pending proof it is not part of custom circuitry. No blanket footprint addition/deletion was attempted.

Evidence: `_evidence/REVE_MISSING_EXTRA_FOOTPRINT_RECONCILIATION.csv` and `_evidence/REVE_MISSING_EXTRA_FOOTPRINT_RECONCILIATION_SUMMARY.json`.

## 6. Package geometry and fabrication review

U1000, U2200, U3800 and U3801 pad geometry matches the Rockchip reference PCB and the published package envelopes/pitches. See `reports/REVE_PACKAGE_GEOMETRY_AND_FABRICATION_REVIEW.md`.

Fabrication HOLD items:
- KiCad project has eight enabled copper layers but no explicit stackup descriptor (`m_HasStackup=false`); material, dielectric thickness and copper weights are not defined.
- Global mask expansion, minimum mask width, mask-to-copper clearance and paste margin are zero; local pad overrides are unset.
- DRC contains 199 solder-mask-bridge violations.
- RK806 exposed-pad copper land is 5.60 mm, matching the Rockchip reference land pattern; stencil segmentation/reduction and voiding need assembly-house approval.

No footprint geometry was altered.

## 7. Before/after verification

| Gate | Rev D / Rev A.02 baseline | Rockchip-reference UUID-linked candidate |
|---|---:|---:|
| ERC violations | 0 | 1,909 |
| PCB DRC violations | 2,379 | 2,379 |
| Unconnected items | 499 | 499 |
| Shorting violations | 0 | 0 |
| Schematic parity issues | 569 | 734 |
| Missing footprints | 199 | 75 |
| Extra footprints | 199 | 62 |
| Verified conflict references | 0 | 33 |
| Verified core IC identities | 0 in the prior identity map | 4 |
| UUID paths restored in candidate | 0 | 37 |
| DDR signal endpoint groups | 129 preserved | 129 / 129 exact |
| Protected DDR references | 7 protected | 7 unchanged |

The candidate DRC count and violation categories match the baseline exactly; no short was introduced and no DDR connectivity regression was found. No DRC errors were suppressed.

The reference-template candidate's ERC count is high because the original Rockchip template references a missing custom `Protoflow` symbol library and also contains dangling labels/wires, unconnected pins and power-pin issues. A recovery attempt found conflicting embedded definitions for several of its 23 custom symbols; no ambiguous library was generated or used. The missing library and connectivity issues remain visible rather than suppressed.

The candidate schematic parity is worse than the baseline (734 vs 569). Its parity categories include 199 footprint-symbol mismatches, 199 field mismatches, 199 net conflicts, 75 missing footprints and 62 extra footprints. This is why the Rockchip template is retained as a verified electrical reference/donor, not promoted as the final Rev E schematic.

## 8. Peripheral integration and gate decision

The current USB-C PD and custom peripheral circuits were **not integrated**. Integration remains HOLD until the core schematic can pass ERC, full PCB DRC and full schematic parity after the missing reference library and the 75/62 footprint reconciliation are resolved.

### Final disposition

- Independent Rev E project created.
- Rev D Trial 6 authority preserved.
- 33 conflicting component identities verified individually against Rockchip reference evidence.
- Four core IC identities verified.
- 37 schematic-instance UUID paths restored in a separate candidate.
- Seven protected DDR references unchanged.
- 129 DDR signal endpoint groups and one DDR power group verified.
- No component additions/deletions, no copper edits, no blanket schematic update.
- Full PCB–schematic synchronization: **HOLD — NOT PASS**.
- Fabrication release: **HOLD**.

The independent trial is safe to retain and review, but it is not approved for manufacturing or for replacing Rev D.
