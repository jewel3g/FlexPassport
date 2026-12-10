# FlexPassport RK3588 Rev E — Controlled Source Reconstruction Trial

This is an independent reconstruction workspace. It does not overwrite Rev D Trial 6.

## Openable projects

- Main authority snapshot: `FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_pro`
  - The root PCB, schematic and project settings are copied byte-for-byte from Rev D Trial 6.
  - Treat the root board as immutable baseline evidence.
- Rockchip reference UUID-link candidate: `candidates/rockchip_reference_core_uuid_link_trial/FlexPassport_RK3588_Master_RevE_RK3588_REFERENCE_CORE_PARITY_TRIAL.kicad_pro`
  - Contains the Rockchip reference schematic hierarchy and a separate board copy.
  - UUID paths are restored only for 33 verified references and four verified core ICs.
  - This candidate is NOT a full synchronization PASS and must not be used for manufacturing.

## Evidence layout

- `reference_design/`: Rockchip RK3588 guide, datasheet, pin-out workbook, RK806 datasheet, Samsung LPDDR4X datasheet and the original Rockchip H1R0 reference schematic/PCB.
- `_evidence/`: complete PCB inventory, pad inventory, netlist, 33-reference identity evidence, protected DDR audit, DDR endpoint comparison, package geometry, ERC/DRC/parity reports and missing/extra footprint reconciliation.
- `candidates/`: unlinked reference candidate and UUID-linked reference candidate.
- `reports/`: detailed before/after and package/fabrication review.

## Current gates

- 33/33 conflicting identities verified against Rockchip reference.
- 4/4 core IC identities verified.
- 37 UUID paths restored in candidate only.
- 7 protected DDR references unchanged.
- 129/129 DDR signal endpoint groups exact; one additional DDR power group exact.
- DRC: 2,379; unconnected: 499; shorts: 0.
- Full parity: HOLD (734 issues in the Rockchip candidate).
- ERC: HOLD (1,909 violations in the Rockchip candidate).
- 75 missing and 62 extra footprints remain in the reference candidate; no add/delete performed.
- Custom USB-C PD and peripheral integration: HOLD.
- Fabrication stackup/mask/stencil approval: HOLD.

Do not run blanket Update PCB from Schematic. Do not suppress legitimate DRC/ERC issues. Keep uncertain identities on HOLD.
